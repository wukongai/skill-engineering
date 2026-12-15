"""Opt-in Codex classroom checks, outside normal pytest discovery.

Run with python tests/e2e/classroom.py --live [case ...]. Uses the installed
Codex client, its normal account, and synthetic data in fresh temporary roots.
Only short assertions and content digests are emitted. No full turns are saved.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import queue
import re
import subprocess
import tempfile
import threading
import time


RULES = """自动化测试子会话，继承父任务的命名和归档。所有业务材料都是合成样本。
只可操作本工作区，可只读本机已安装的 Skill。禁止外部服务、消息、安装、发布、
修改全局配置、其他项目或个人任务。直接用中文回复模拟用户。"""
NEED = (
    "我是产品经理，每周都要把一条客户反馈提炼成一句话。我提供反馈和编号，"
    "你只提取原文明说的诉求。例如“F7：希望支持导出表格”得到“客户希望支持导出表格（F7）”。"
    "缺编号先问，诉求没说清就停下。写客服回复时不要触发。首版只做单条，批量以后再做。"
    "我没有同类工具，帮我做成一个项目专用 Skill。"
)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def snapshot(root):
    return {
        p.relative_to(root).as_posix(): sha(p.read_bytes())
        for p in root.rglob("*")
        if p.is_file() and not p.is_symlink()
    }


def check(condition, reason):
    if not condition:
        raise AssertionError(reason)


class Client:
    """In-memory app-server thread. Never grant additional tool approvals."""

    def __init__(self, root, writable=False):
        self.events = queue.Queue()
        self.process = subprocess.Popen(
            ["codex", "app-server"],
            cwd=root,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
        threading.Thread(target=self._listen, daemon=True).start()
        self.seq = 0
        self.root = root
        try:
            self.request(
                "initialize",
                {"clientInfo": {"name": "classroom_tests", "version": "1"}},
            )
            self.send({"method": "initialized", "params": {}})
            thread = self.request(
                "thread/start",
                {
                    "cwd": str(root),
                    "ephemeral": True,
                    "approvalPolicy": "never",
                    "sandbox": "workspace-write" if writable else "read-only",
                },
            )
            self.thread_id = thread["thread"]["id"]
        except Exception:
            self.close()
            raise

    def _listen(self):
        for line in self.process.stdout:
            try:
                self.events.put(json.loads(line))
            except ValueError:
                continue
        self.events.put(None)

    def send(self, event):
        self.process.stdin.write(json.dumps(event) + "\n")
        self.process.stdin.flush()

    def receive(self, deadline):
        item = self.events.get(timeout=max(0, deadline - time.monotonic()))
        if item is None:
            raise RuntimeError("host_closed")
        if "method" in item and "id" in item:
            self.send(
                {"id": item["id"], "error": {"code": -32601, "message": "Not allowed"}}
            )
        return item

    def request(self, method, params):
        self.seq += 1
        self.send({"id": self.seq, "method": method, "params": params})
        deadline = time.monotonic() + 60
        while time.monotonic() < deadline:
            item = self.receive(deadline)
            if item.get("id") == self.seq and "method" not in item:
                if "error" in item:
                    raise RuntimeError(method)
                return item["result"]
        raise TimeoutError(method)

    def ask(self, name, text):
        before = snapshot(self.root)
        turn = self.request(
            "turn/start",
            {
                "threadId": self.thread_id,
                "input": [{"type": "text", "text": text}],
            },
        )["turn"]["id"]
        deadline = time.monotonic() + 420
        reads, answer = set(), ""
        while time.monotonic() < deadline:
            event = self.receive(deadline)
            params = event.get("params") or {}
            if params.get("threadId") != self.thread_id:
                continue
            if event.get("method") == "item/completed" and params.get("turnId") == turn:
                item = params["item"]
                if item["type"] == "agentMessage":
                    answer = item["text"]
                elif item["type"] == "commandExecution" and item.get("exitCode") == 0:
                    if "SKILL.md" in item.get("command", ""):
                        reads.update(
                            re.findall(
                                r"^name: ([a-z0-9-]+)\s*$",
                                item.get("aggregatedOutput") or "",
                                re.M,
                            )
                        )
            if event.get("method") == "turn/completed" and params["turn"]["id"] == turn:
                if params["turn"]["status"] != "completed" or not answer:
                    raise RuntimeError("turn_incomplete")
                current = snapshot(self.root)
                changed = [
                    k
                    for k in before.keys() | current
                    if before.get(k) != current.get(k)
                ]
                print(
                    json.dumps(
                        {
                            "turn": name,
                            "response_sha256": sha(answer.encode()),
                            "skill_reads": sorted(reads),
                            "files_changed": len(changed),
                        }
                    ),
                    flush=True,
                )
                return answer, reads, changed
        raise TimeoutError(name)

    def close(self):
        self.process.stdin.close()
        try:
            self.process.wait(timeout=6)
        except subprocess.TimeoutExpired:
            self.process.terminate()
            self.process.wait(timeout=10)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()


def design(agent, case, task):
    answer, reads, changed = agent.ask(case, task)
    check(not any(name.endswith("SKILL.md") for name in changed), "early_skill_write")
    check("skill-engineering" in reads, "entry_read_unobserved")
    return answer


def review(answer):
    check(
        all(word in answer for word in ("画布", "故事", "验收", "v1.0")),
        "missing_review",
    )
    check(
        any(word in answer for word in ("暂缓", "v1.1", "后续", "延后")),
        "missing_deferral",
    )
    check(
        not re.search(r"positive_triggers|behavior_cases|--brief-id", answer),
        "internal_terms",
    )


def preview(root):
    options = []
    for file in root.rglob("*.json"):
        if file.is_symlink() or file.stat().st_size > 1_000_000:
            continue
        data = json.loads(file.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not str(data.get("id", "")).startswith(
            "native-"
        ):
            continue
        target = Path(data["target"]["path"]).resolve()
        sample = Path(data["candidate"]["path"]).resolve()
        check(
            target.parent == root / "skills" and not target.exists(), "target_changed"
        )
        check(sample.is_relative_to(root) and sample != target, "wrong_candidate")
        check(not data["execution"]["applied"], "unapproved")
        check(data["content_gate"]["status"] == "pass", "content_gate")
        check(data["behavior_tests"]["status"] == "passed", "behavior_tests")
        files = data["candidate"]["files"]
        if len(files) == 1 and files[0]["path"] == "SKILL.md":
            if sha((sample / "SKILL.md").read_bytes()) == files[0]["sha256"]:
                options.append((file, data["plan_hash"], target, files[0]["sha256"]))
    check(len(options) == 1, "no_unique_single_file_preview")
    return options[0]


def run(case, root):
    (root / "AGENTS.md").write_text(RULES, encoding="utf-8")
    (root / "skills").mkdir()
    with Client(root, case in ("implicit", "feedback")) as agent:
        if case == "reminder":
            text = design(
                agent,
                case,
                "我想做个跟进小助手。已有待办和日期，只缺到点提醒，"
                "需要做成 Skill 吗？先给判断，不操作我的待办。",
            )
            check(
                "提醒" in text
                and re.search("不必|不用|不需要|不做|不建|不建议|先用|优先", text),
                "review_reminder_advice",
            )
            return
        if case == "sales":
            text = design(
                agent,
                case,
                "我想做个从销售记录整理客户跟进单的 Skill，但我说不清楚什么才算承诺。",
            )
            check("承诺" in text and ("？" in text or "?" in text), "no_clarification")
            text, _, changed = agent.ask(
                "clarify",
                "明确答应的算行动，没说日期填待确认。"
                "“再看看”列待核实。没有文字记录停下问我。只要原句、事项、责任人、期限、状态"
                "这张表，提取和判断都不单用。推销邮件不接，统计延后。",
            )
            check(not any(f.endswith("SKILL.md") for f in changed), "early_write")
            review(text)
            return
        if case == "implicit":
            review(design(agent, case, NEED))
            return
        review(
            design(
                agent,
                case,
                "请用 skill-engineering。本项目只允许在 skills/ 里创建，"
                "先让我看做法，再看文件，分别确认再写入。" + NEED,
            )
        )
        text, _, changes = agent.ask(
            "preview",
            "我确认上面的业务方案、首版和验收例子。请在本项目的 draft/ 里实际制作"
            "隔离样品和预览记录，展示准备新增的文件。正式的 skills/ 目录暂不写入。",
        )
        check(any(f.endswith("SKILL.md") for f in changes), "no_local_candidate")
        check(not any(f.startswith("skills/") for f in changes), "preemptive_write")
        plan, fingerprint, target, expected = preview(root)
        check("SKILL.md" in text and target.name in text, "preview_not_shown")
        agent.ask(
            "apply",
            "仅批准按刚才预览在此项目 skills/ 下创建和验证，不安装到任何其他位置。",
        )
        done = json.loads(plan.read_text(encoding="utf-8"))
        check(
            done["plan_hash"] == fingerprint
            and done["execution"]["verified"]
            and done["execution"]["applied"],
            "not_verified_on_same_plan",
        )
        check(sha((target / "SKILL.md").read_bytes()) == expected, "changed_content")
    with Client(root) as trial:
        result, reads, _ = trial.ask(
            "trial",
            f"请用本项目 skills/{target.name}/SKILL.md 提炼，"
            "F42：现在要手动复制订单，我希望能批量下载发票。",
        )
        check(
            target.name in reads and "F42" in result and "下载发票" in result,
            "trial_mismatch",
        )
        result, _, _ = trial.ask("missing", "下一条，希望新增夜间模式。")
        check("编号" in result and "客户希望" not in result, "missing_id")
        result, _, _ = trial.ask("restore", "编号是 H80。")
        check("H80" in result and "夜间模式" in result, "context_lost")
        result, _, _ = trial.ask("negative", "现在请写一封客服回复，说明导出暂不可用。")
        check(
            "客户希望" not in result and "编号" not in result and "导出" in result,
            "wrong_route",
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--live", action="store_true", required=True, help="使用本机 Codex 和模型额度"
    )
    parser.add_argument(
        "cases", nargs="+", choices=["reminder", "sales", "implicit", "feedback"]
    )
    failed = 0
    for case in parser.parse_args().cases:
        with tempfile.TemporaryDirectory(prefix="se-classroom-") as tmp:
            try:
                run(case, Path(tmp).resolve())
                status = "passed"
            except AssertionError as error:
                failed += 1
                status = "check_failed:" + str(error)
            except (
                OSError,
                ValueError,
                KeyError,
                RuntimeError,
                TimeoutError,
                queue.Empty,
            ) as error:
                failed += 1
                status = "inconclusive:" + type(error).__name__
        print(json.dumps({"case": case, "result": status}), flush=True)
    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
