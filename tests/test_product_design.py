"""Check observable business review output before a candidate exists."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parents[1] / "skills/skill-engineering"


@pytest.fixture
def design():
    return json.loads((SKILL / "tests/fixtures/design-review.json").read_text(encoding="utf-8"))


def review(design, cwd=None):
    return subprocess.run(
        [sys.executable, "-I", "-S", str(SKILL / "scripts/design_review.py")],
        input=json.dumps(design), text=True, capture_output=True, cwd=cwd, check=False,
    )


def test_read_only_business_review(design, tmp_path):
    result = review(design, tmp_path)
    assert result.returncode == 0, result.stderr
    assert not list(tmp_path.iterdir())
    lines = result.stdout.splitlines()
    cells = [line for line in lines if line.startswith("格 ")]
    assert len(cells) == 8
    for i, term in enumerate(("代发通知", "转成文字", "原始会议", "只认", "通读", "分区",
                              "可查原文", "停下索要"), 1):
        assert cells[i - 1].startswith(f"格 {i}｜")
        assert term in cells[i - 1] and sum(term in row for row in cells) == 1
    assert "作为项目负责人，当我交来会议记录时，我希望看清已定事项和谁负责，以便逐条对照原文核查" in result.stdout
    assert "v1.0 本轮必做" in result.stdout and "v1.1+ 本轮不做" in result.stdout
    assert "跨会议统计" in result.stdout and "验收测试点" in result.stdout
    for case in design["brief"]["behavior_cases"]:
        assert case["given"] in result.stdout and case["expect"] in result.stdout
    assert "猜测负责人" in result.stdout
    for term in ("must_include", "brief-demo", "behavior_cases", "schema_version", "--plan"):
        assert term not in result.stdout


@pytest.mark.parametrize("category", ["success", "insufficient", "negative"])
def test_no_draft_when_core_case_missing(design, category):
    cases = design["brief"]["behavior_cases"]
    cases[:] = [c for c in cases if c["category"] != category]
    result = review(design)
    assert result.returncode == 2 and not result.stdout and "验收" in result.stderr


@pytest.mark.parametrize("problem", ["method", "stories", "count", "case", "link", "workflow",
                                     "risk", "drift", "assertion", "overlap", "empty", "secret"])
def test_incomplete_or_unsafe_review(design, problem):
    brief = design["brief"]
    if problem in ("method", "stories"):
        design[problem] = []
    elif problem == "count":
        design["stories"] *= 4
    elif problem in ("case", "link"):
        design["stories"][0]["cases"] = ["missing" if problem == "case" else "unknown"]
    elif problem == "workflow":
        brief.pop("workflow")
    elif problem == "risk":
        design["behavior_policy"]["has_side_effects"] = True
    elif problem == "drift":
        design["behavior_policy"]["interaction"] = "multi_turn"
    elif problem == "assertion":
        brief["behavior_cases"][0]["assertions"] = {}
    elif problem == "overlap":
        design["deferred"] = brief["owned_capabilities"]
    elif problem == "empty":
        design["stories"][0]["role"] = " "
    else:
        design["method"] = ["Bearer " + "X" * 20]
    result = review(design)
    assert result.returncode == 2 and not result.stdout
    assert "请补齐" in result.stderr
    assert "Traceback" not in result.stderr and "X" * 20 not in result.stderr


def test_explicit_no_neighbors_draft_does_not_claim_approval(design):
    brief = design["brief"]
    brief.update(negative_triggers=[], excluded_capabilities=[])
    brief["behavior_cases"].pop()
    design["deferred"] = []
    result = review(design)
    assert result.returncode == 0, result.stderr
    assert "请核对" in result.stdout and "已确认" not in result.stdout
    assert "暂无" in result.stdout


def test_split_uses_distinct_evidence_per_component(design):
    design["parts"] = {"标题": ["output", "reuse"], "校对": ["test"],
                       "归档": ["cadence", "test"], "汇总": []}
    result = review(design)
    assert result.returncode == 0, result.stderr
    for name, suggestion in (("标题", "建议独立"), ("校对", "保留为步骤"),
                             ("归档", "建议独立"), ("汇总", "保留为步骤")):
        assert name + "｜" + suggestion in result.stdout
    for signals in (["reuse", "reuse"], ["guess"]):
        design["parts"] = {"生成": signals}
        assert review(design).returncode == 2


def test_entry_points_reach_the_same_guidance():
    for rel in ("SKILL.md", "stages/discover/INSTRUCTIONS.md", "stages/design/INSTRUCTIONS.md",
                "references/mini-governance.md", "references/authoring-brief.md"):
        body = (SKILL / rel).read_text(encoding="utf-8")
        assert "product-design.md" in body and "画布" in body
    split = (SKILL / "references/workflow-design.md").read_text(encoding="utf-8")
    for term in ("独立有产出", "跨场景复用", "独立升级节奏", "单次可控好验收",
                 "新会话", "停顿", "连续", "已写", "未写"):
        assert term in split


def test_null_policy_cannot_downgrade_new_design_to_legacy(design):
    design["behavior_policy"] = None
    design["brief"]["side_effects"] = ["修改项目目录"]
    design["brief"]["behavior_cases"] = design["brief"]["behavior_cases"][:1]
    design["stories"][0]["cases"] = ["record"]
    result = review(design)
    assert result.returncode == 2 and not result.stdout and "验收" in result.stderr


def test_risk_cases_are_visible_and_not_replaceable_by_optional_labels(design):
    design["behavior_policy"].update(
        interaction="multi_turn", uses_tools=True, has_side_effects=True
    )
    brief = design["brief"]
    brief["side_effects"] = ["写入客户目录"]
    brief["approvals"] = ["写入前核对位置"]
    for tag, example in (("drift", "临时更换目标"), ("approval", "未获写入许可"),
                         ("failure", "目录不可写")):
        brief["behavior_cases"].append({
            "id": tag, "category": tag, "given": example,
            "expect": "停下说明下一步", "must_not": [],
            "assertions": {"must_include": ["停止"]},
        })
    result = review(design)
    assert result.returncode == 0
    for term in ("写入客户目录", "写入前核对位置", "临时更换目标", "未获写入许可", "目录不可写"):
        assert term in result.stdout
    brief["behavior_cases"][-1] = {
        "id": "skip", "category": "failure", "status": "not_applicable", "reason": "略过",
    }
    assert review(design).returncode == 2


def test_every_new_preview_example_supplies_confirmed_boundary():
    body = (SKILL / "stages/scaffold/INSTRUCTIONS.md").read_text(encoding="utf-8")
    example = body.split("native_plan.py preview", 1)[1].split("--json", 1)[0]
    assert "--brief-id" in example and "--boundary-confirmation" in example
