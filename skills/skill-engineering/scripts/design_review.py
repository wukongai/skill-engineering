"""Read a sanitized Mini Governance draft on stdin and print a business review.

No target access, candidate generation, agreement recording or text test execution.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

CATEGORIES = {
    "success": "正常", "insufficient": "缺料或错料", "negative": "不触发",
    "drift": "偏题", "failure": "执行失败", "approval": "授权",
}
SIGNALS = {
    "output": "独立有产出", "reuse": "跨场景复用",
    "cadence": "独立升级节奏", "test": "单次可控好验收",
}


def load_rules():
    # Use exactly the portable Native policy, including its secret and case checks.
    path = Path(__file__).resolve().with_name("boundary_policy.py")
    spec = importlib.util.spec_from_file_location("design_boundary", path)
    if spec is None or spec.loader is None:
        raise ValueError
    module = importlib.util.module_from_spec(spec)
    previous = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


def inline(text):
    return " ".join(text.splitlines())


def join(items):
    return "、".join(map(inline, items))


def split_advice(parts, rules):
    if not isinstance(parts, dict) or len(parts) > rules.MAX_ITEMS:
        raise ValueError
    for name, evidence in parts.items():
        name = inline(rules._text(name, "环节"))
        signals = rules._strings(evidence, "独立依据")
        if set(signals) - SIGNALS.keys():
            raise ValueError
        advice = "建议独立" if len(signals) >= 2 else "保留为步骤"
        reasons = join(SIGNALS[key] for key in signals) or "暂无独立依据"
        yield f"{name}｜{advice}（{reasons}）"


def prepare_cases(brief, policy, rules):
    # None is valid for legacy text-only checks, never for a fresh proposal.
    if policy is None:
        raise ValueError
    required = rules._required_categories(policy, brief)
    cases = brief.get("behavior_cases")
    if not isinstance(cases, list) or len(cases) > rules.MAX_ITEMS:
        raise ValueError
    result, ids = {}, set()
    for index, case in enumerate(cases):
        report, parsed = rules._case(case, index, ids, required, typed=True)
        if report["status"] == "not_applicable":
            continue
        if report["status"] != "executable":
            raise ValueError
        result[parsed["id"]] = parsed
    if required - {case["category"] for case in result.values()}:
        raise ValueError
    return result


def stories_and_tests(stories, cases, rules):
    if not isinstance(stories, list) or not 1 <= len(stories) <= 3:
        raise ValueError
    numbers = {key: i for i, key in enumerate(cases, 1)}
    for story in stories:
        keys = ("role", "when", "want", "outcome")
        rules._mapping(story, "故事", set(keys) | {"cases"})
        role, when, want, outcome = (inline(rules._text(story[k], "故事")) for k in keys)
        links = rules._strings(story["cases"], "验收对应")
        if set(links) - cases.keys() or not any(cases[k]["category"] == "success" for k in links):
            raise ValueError
        refs = join(str(numbers[k]) for k in links)
        yield f"- 作为{role}，当我{when}时，我希望{want}，以{outcome}。（验收 {refs}）"
    yield "### 验收测试点"
    for key, case in cases.items():
        avoid = case["must_not"]
        limit = inline(avoid) if isinstance(avoid, str) else join(avoid)
        suffix = f"。禁止{limit}" if limit else ""
        yield (f"{numbers[key]}. {CATEGORIES[case['category']]}｜"
               f"{inline(case['given'])} → {inline(case['expect'])}{suffix}")


def render(data, rules):
    rules._mapping(data, "审阅稿", {"brief", "method", "stories", "deferred", "behavior_policy"},
                   {"parts"})
    brief = data["brief"]
    boundary = rules.boundary_projection(brief)
    cases = prepare_cases(brief, data["behavior_policy"], rules)
    method = rules._strings(data["method"], "方法")
    deferred = rules._strings(data["deferred"], "暂缓")
    workflow = rules._strings(brief.get("workflow"), "流程")
    criteria = rules._strings(brief.get("acceptance_cases"), "合格标准")
    verification = rules._strings(brief.get("verification"), "验证安排")
    core, excluded = boundary["owned_capabilities"], boundary["excluded_capabilities"]
    if not all((method, workflow, criteria, verification, boundary["inputs"], boundary["outputs"])):
        raise ValueError
    if set(core) & set(excluded) or set(deferred) & set(core + excluded):
        raise ValueError
    stops = join(boundary["stop_conditions"] + boundary["approvals"])
    missing = "未列出，请核对"
    lines = [
        *split_advice(data.get("parts", {}), rules),
        "## 艾笑 8 格《Skill 需求画布》",
        f"格 1｜业务定位与不做边界　{inline(boundary['goal'])}。不做项为{join(excluded) or missing}",
        f"格 2｜触发场景　适用请求为{join(boundary['positive_triggers'])}。"
        f"排除请求为{join(boundary['negative_triggers']) or missing}",
        f"格 3｜必备输入　{join(boundary['inputs'])}",
        f"格 4｜核心方法与判断标准　{join(method)}",
        f"格 5｜执行流程　{' → '.join(map(inline, workflow))}",
        f"格 6｜输出格式　{join(boundary['outputs'])}",
        f"格 7｜验收标准　{join(criteria)}",
        f"格 8｜规则红线与刹车　{stops}",
        "## 《产品规格与版本计划摘要》",
        f"v1.0 本轮必做　{join(core)}",
        f"v1.1+ 本轮不做　{join(deferred) or '暂无'}",
        "### 用户故事",
        *stories_and_tests(data["stories"], cases, rules),
    ]
    if boundary["side_effects"]:
        lines.append("可能影响　" + join(boundary["side_effects"]))
    return "\n\n".join(lines)


def main():
    try:
        print(render(json.load(sys.stdin), load_rules()))
    except (ValueError, OSError, RecursionError):
        print("请补齐或修正脱敏需求、版本范围、故事与验收测试点，再生成审阅稿。", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
