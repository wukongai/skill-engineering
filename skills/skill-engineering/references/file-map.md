# Skill Engineering 文件地图

这份文件是给人审核用的总览。你可以从这里快速看懂整个 skill 的结构、每个文件的职责,以及 agent 在不同任务里会读哪些文件。

更完整的执行架构和全生命周期说明见[执行架构指南](../../../docs/guides/skill-engineering-execution-architecture.md)。边界提案、确认与候选文本类型验收的唯一细则见[边界确认](boundary-confirmation.md)。

说明:`stages/` 是本 skill 的内部 workflow step 拆分,不是 Anthropic Agent Skills 官方必需目录。简单 skill 不需要拆 workflow;只有复杂流程会让根 `SKILL.md` 变厚时,才把步骤拆成 `INSTRUCTIONS.md`。

```mermaid
flowchart TD
  U["用户请求"] --> R["SKILL.md 路由入口"]
  R --> D1["discover 阶段"]
  R --> D2["design 阶段"]
  R --> D3["scaffold 阶段"]
  R --> D4["doctor 阶段"]
  R --> D5["install-audit 阶段"]
  R --> D6["review 阶段"]
  R --> D7["evaluate 阶段"]
  R --> D8["evolve 阶段"]
  D2 --> D9["architecture-review 阶段：已有 Skill 维护"]
  D6 --> D9

  D1 --> S["references/selection-matrix.md"]
  D1 --> PD["references/product-design.md"]
  D2 --> PD
  PD --> WF["references/workflow-design.md"]
  PD --> DR["scripts/design_review.py"]
  D1 --> AB["references/authoring-brief.md"]
  D2 --> AB
  D2 --> A["references/authoring-standard.md"]
  D2 --> BC["references/boundary-confirmation.md"]
  D6 --> BC
  D7 --> BC
  D3 --> C["skill.contract.yaml"]
  D4 --> DS["references/doctor-standard.md"]
  D4 --> QS["references/quality-score-standard.md"]
  D5 --> IG["references/install-governance.md"]
  D6 --> MP["references/maintenance-protocol.md"]
  D6 --> RA["references/rule-authoring.md"]
  D7 --> ES["references/evaluation-standard.md"]
  D8 --> EV["references/evolution-standard.md"]
  D9 --> AR["references/architecture-review.md"]

  D4 --> CLI1["skill-engineering doctor"]
  D5 --> CLI2["Agent Skill Hub install audit"]
  CLI1 --> PY["src/skill_engineering/skill_doctor.py"]
  CLI2 --> HUB["外部 registry/profile/adapter"]
```

## 文件说明

| 文件 | 职责 | 什么时候读 |
|---|---|---|
| `SKILL.md` | 根入口。只放触发、路由、输出、停止点和验证命令。 | skill 被选中后一定读。 |
| `skill.contract.yaml` | 机器可读契约。描述输入、输出、停止点、委托、禁止行为、状态和 provider 凭证边界。 | 设计、review 或 contract audit 时读。 |
| `agents/openai.yaml` | UI 元数据和默认 prompt。 | agent UI 展示 skill 时使用。 |
| [自然语言激活与承接](activation-routing.md)（`references/activation-routing.md`） | 创建、维护、检查的对象判断、上下文省略与反触发边界。 | 用户未说产品名、表达模糊或任务对象需要确认时读。 |
| `references/selection-matrix.md` | 判断该做 skill、plugin、script、doc、profile 还是 no-op。 | 任何创建动作之前读。 |
| `references/product-design.md` | 八格、故事、版本与验收的业务稿。 | 探索与设计共用。 |
| `references/workflow-design.md` | 拆分依据、交接与恢复。 | 多环节按需加载。 |
| `scripts/design_review.py` | 只读检查业务稿并输出可读摘要。 | 第一次确认前由宿主运行。 |
| `references/authoring-brief.md` | Authoring Brief 业务字段、就绪判定、脱敏和保存格式。 | 推荐创建或扩展时读取。 |
| [边界确认细则](boundary-confirmation.md)（`references/boundary-confirmation.md`） | 做/不做/完成条件的提案与确认、意图变化处理、严格输入、按能力文本案例及旧计划兼容的唯一细则源。 | 创建、维护边界判定或审核文本案例时读。 |
| `references/content-completion-gate.md` | 内容完整性阻断规则、Agent-native 等价清单和语义检查。 | 候选预览/Apply 前必读。 |
| `references/creation-review.md` | 写后流程、创建评审反馈模板、六态状态机和创建后自动化测试。 | 新建 Skill 写入后必读。 |
| `references/host-adapters/` | 宿主共同能力契约与 Hermes/Codex/Claude Code/Pi/Kimi CLI 适配。 | 创建路径涉及宿主写入工具、审批或目录范围时读。 |
| `references/authoring-standard.md` | 高质量 skill 的撰写标准。 | 新建 skill 或大重构时读。 |
| `references/doctor-standard.md` | Doctor rule id、级别、profile、报告要求。 | 实现 doctor 或审核报告时读。 |
| `references/quality-score-standard.md` | 0-100 质量评分维度、等级和使用方式。 | 需要解释分数、低分建议或安装前评估时读。 |
| `references/install-governance.md` | global/project/profile/direct/plugin/archive 暴露模型。 | 审计安装范围和 profile 决策时读。 |
| `references/maintenance-protocol.md` | 修复流程和根因层级。 | 修复或 review 旧 skill 时读。 |
| `references/architecture-review.md` | 维护架构声明的单一字段规范、两层完成门、累计预算、历史债务与独立评审证据。 | 已有 Skill 扩展、重构或规划维护时按需读；普通小修保持轻量。 |
| `references/rule-authoring.md` | 如何新增规则而不制造规则堆。 | 添加或调整 lint/doctor 规则时读。 |
| `references/evaluation-standard.md` | 类型感知、证据 coverage、utility claim 和 case portfolio 标准。 | 评测或横向比较 skill 时读。 |
| `references/evolution-standard.md` | A3 证据、候选、评测、版本与发布边界。 | 用户要求 Skill 根据真实运行结果自进化时读。 |
| `stages/discover/INSTRUCTIONS.md` | 内部 workflow step:收集例子、反例和选择约束。 | 新能力还模糊时读。 |
| `stages/design/INSTRUCTIONS.md` | 内部 workflow step:把能力转成 contract 和资源计划。 | 设计复杂 skill 时读。 |
| `stages/scaffold/INSTRUCTIONS.md` | 内部 workflow step:按 Brief 生成完整候选,门禁通过后写入。 | 设计和 Brief 确认后读。 |
| `stages/doctor/INSTRUCTIONS.md` | 内部 workflow step:体检单个 skill。 | 检查已有 skill 健康度时读。 |
| `stages/install-audit/INSTRUCTIONS.md` | 内部 workflow step:审计安装暴露和路由成本。 | 检查 global/project/plugin/profile 时读。 |
| `stages/review/INSTRUCTIONS.md` | 内部 workflow step:审核一次 skill 变更。 | 接受修复或 PR 前读。 |
| `stages/architecture-review/INSTRUCTIONS.md` | 内部 workflow step:组织能力归属、旧结构处置及完整候选审查，交回原维护引擎。 | 已有 Skill 维护中读；全新创建不要求历史基线。 |
| `stages/evaluate/INSTRUCTIONS.md` | 内部 workflow step:区分静态 readiness 与真实 utility。 | 评测、打分或比较 skill 时读。 |
| `stages/evolve/INSTRUCTIONS.md` | 内部 workflow step:自动形成候选并推进到 Shadow/Release Plan。 | 自进化或周期性优化 Skill 时读。 |
| `scripts/content_gate.py` | 内容完整性门禁;只用标准库,宿主有 Python 即可运行。 | 候选预览/Apply 前检查占位、空资源、断链和凭证。 |
| `scripts/creation_review.py` | Doctor v2 的 portable creation profile;输出四维结构就绪度、等级、coverage 和修复项。 | 完整候选通过内容门禁后固定运行;不依赖独立 CLI。 |
| `scripts/native_plan.py` | 把已保存脱敏 Brief、边界确认、类型策略、候选 manifest/fingerprint、target preflight 和创建评审固定成不可变 preview/apply/verify plan。 | 用户确认写入前后固定运行;任一漂移拒绝 Apply。 |
| `scripts/boundary_policy.py` | 标准库边界确认与候选文本检查规则；由核心同名模块生成，做字节一致性回归，不是 CLI 依赖。 | Native 创建与维护链路验证冻结输入时导入。 |
| `scripts/skill_self_test.py` | 创建后声明式自动化测试(门禁、portable review、临时副本内真实运行 manifest 测试)。 | 创建完成后一键复跑;样例任务层由宿主 Agent 完成。 |
| `scripts/doctor_skill.py` | 对完整 Python CLI Doctor 的薄包装;缺少 CLI 时不影响 portable 创建评审。 | 维护者需要额外 contract/provider/evaluation 规则时可选使用。 |
| `tests/self-test.json` | portable runner 的脚本 allowlist、stdin、退出码、输出与 timeout 断言。 | 有确定性脚本的 Skill 创建评审和写后自测时读取。 |
| `tests/architecture-review-cases.json` | 架构声明读取器正反例；由仓库 pytest 对真实 loader 执行。 | 验证字段类型、安全和声明接入；不作为行为效果证据。 |
| [自然语言激活开发案例](../tests/activation-cases.json)（`tests/activation-cases.json`） | 合成正反例与预期路由合同。 | 静态检查案例覆盖和格式；真实宿主选择另行验证。 |
| `scripts/render_report.py` | 把 JSON doctor 报告渲染成 Markdown。 | 需要分享审计报告时用。 |
