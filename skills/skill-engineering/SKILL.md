---
name: skill-engineering
description: 创建、维护或检查 Agent Skill（技能包、可复用 AI 指令流程）时使用。包括反复用的小助手构想、补能力、重构、越改越乱、误触发与行为排查；承接口语、模糊需求和上文或文件已知对象的省略。也用于体检、评测、自进化、安装治理、继续任务及显式调用 skill-engineering / Skill Engineering。不适用于现成领域 Skill 的业务调用、普通代码/文案检查、概念解释或项目 harness/tmux/开工自检。
---

# Skill Engineering

快速生成并全生命周期维护 Agent Skill。把用户当作只需要描述目标的使用者。不要要求用户先理解 Skill Engineering、Profile、Contract 或 CLI。

## 引导方式

1. 先按[自然语言激活与承接](references/activation-routing.md)确认对象,再识别 create、improve、evolve、audit、evaluate、govern、install、inventory 或 resume 意图。
2. 自动完成只读检查:扫描已有 Skill、读取项目约束、判断产物类型和建议安装范围。
3. 已有材料直接复用。通常一次问 1 个关键问题，只有两个缺口紧密相连时才一起问，最多 2 个。
4. 每一步先说明“结果、对用户的影响、下一步”,不要复述工具过程,然后自动进入下一阶段。
5. 默认只生成“变更计划”;写入、安装、Global、Plugin/runtime 或外部副作用必须停在明确确认点。
6. 执行后自动验证,先用自然语言说明是否成功;维护或发布记录只作为可选技术详情和安全撤销依据。

开始或恢复任务时,使用 `skill-engineering journey start|show|update|list` 保存进度。恢复后先展示 handoff 摘要,不要让用户重述已经回答的信息。

## 能力路由

- 新需求或需求还模糊:先读取 `references/capability-brainstorming.md`、`references/selection-matrix.md` 与 `stages/discover/INSTRUCTIONS.md`;自查已有能力,一次问一个关键问题,比较 2-3 个产物方案。信息不足保持 `needs_discovery`,不得默认创建 Skill。
- 业务定义与拆分（创建或扩展必经）:由[探索](stages/discover/INSTRUCTIONS.md)接住痛点、目标或完整做法。需要 Skill 时自动整理[8 格需求画布、用户故事、v1.0 版本计划和验收测试点](references/product-design.md)，交[设计](stages/design/INSTRUCTIONS.md)一次确认。多环节按[工作流拆分](references/workflow-design.md)判断用户需要一个、一个内部分段或多个串联。Skill Engineering 自身保持一个入口。
- 创建 Skill:先读 `references/mini-governance.md`、`references/boundary-contract.md`、[边界确认细则](references/boundary-confirmation.md)、`references/authoring-brief.md`、`references/authoring-standard.md` 与 `stages/design/INSTRUCTIONS.md`;能力判断完成后保存脱敏 mini 治理，复用第一次确认的做/不做/完成条件与测试点，按能力登记文本案例，再由 Native Authoring Kernel 直接生成完整候选，不依赖官方 `skill-creator`、宿主专用作者 Skill 或独立 Python CLI，快速交付最小但完整的可用候选。候选先落隔离目录并运行 `scripts/native_plan.py preview`;确认记录随新预览冻结，第二次审阅写入预览，用户批准实际文件后只对同一 plan/candidate/target 执行 `apply`、`verify` 和 `scripts/skill_self_test.py`。宿主差异先读 `references/host-adapters/common-capabilities.md`。
- 体检或回归验证（包括“从远程安装后测试创建到检查闭环”）:运行 `skill-engineering audit`。比较 baseline/candidate 真实行为结果时,先用 `skill-engineering validate-eval-suite`,再运行 `skill-engineering evaluate`;同时读取 `references/evaluation-standard.md` 与 `stages/evaluate/INSTRUCTIONS.md`。
- 安装或治理:读取 `references/install-governance.md` 与 `stages/install-audit/INSTRUCTIONS.md`,先完成安全和范围判断;多项目/Profile/Global 分发交给 Agent Skill Hub。自进化 Canary 只通过 `skill-engineering release-plan --channel canary` 进入明确项目。
- 修改已有 Skill:扩展业务能力时先走上述业务定义，原边界内小修不重做画布。读取 `references/maintenance-protocol.md`、[边界确认细则](references/boundary-confirmation.md)、`references/rule-authoring.md` 与 `stages/review/INSTRUCTIONS.md`;先收集失败模式、预期行为和回归证据,确认根因层级与本轮边界是否变化，再把独立候选目录交给 `skill-engineering improve`。计划声明维护目标、baseline、验收集合、最大修复轮数和延后债务；展示 diff、复杂度、阻断与收敛门。批准后用同一 plan id 应用并运行 `verify-improvement`;趋势和撤销使用 `maintenance-history` / `undo-improvement`。
- 维护架构审查:维护已有 Skill 时读取 `stages/architecture-review/INSTRUCTIONS.md`，新预览必须提供 `--architecture-review PATH`；普通小修保持轻量，缺声明或未审查旧计划不能应用；全新创建继续 Native Authoring。
- 让 Skill 自进化:读取 `references/evolution-standard.md` 与 `stages/evolve/INSTRUCTIONS.md`;自动导入脱敏 SkillRun、按阈值生成 proposal、构建 development/holdout 数据集并准备四类 CandidateJob。宿主 Agent 只在各 job 的 `source/` 内生成候选,随后登记、提交真实 rollout 结果、自动评测和 Pareto 推荐。推荐候选自动保存不可变版本并进入 Shadow;Canary/Active 先展示 Release Plan,只有用户明确批准才发布。
- 已确认创建或正在维护的 Skill:先读取 `references/mini-governance.md`，确保 mini Product、mini Spec、mini Plan 已存在；复杂、生产、商业或多版本 Skill 再读取 `references/development-governance.md` 与 `stages/project-governance/INSTRUCTIONS.md`，盘点 Product、Architecture、Roadmap、Backlog、Task、Spec、Plan、ADR、Sprint、Daily Log、Version 和 Changelog 的等价事实源。简单 Skill 保持轻量，不强塞完整项目模板。
- 快速理解内部文件:读取 `references/file-map.md`。

## 自动推进契约

- `decide`、`audit`、本机可见 Skill 扫描和生成计划属于只读/预览步骤,可自动执行。
- 普通创建固定走 Native Authoring:完整候选先通过 `scripts/content_gate.py` 与 `scripts/creation_review.py`,再由 `scripts/native_plan.py` 生成 preview;阻断项存在时保持 `candidate_incomplete`。
- `native_plan.py apply` 必须引用用户已经预览的同一份 plan、candidate 和 target;写后执行 `verify` 与 `scripts/skill_self_test.py`。production 结构通过但真实证据缺失时明确说明尚不能发布。
- legacy `skill-engineering create` 只在用户明确要求 1.0 兼容 scaffold 或 CI scaffold 时使用;它始终输出 `scaffold_only`,不得进入普通创建主链路或产生“完整创建成功”的反馈。
- `improve` 必须先记录失败模式、根因层级、预期行为和回归证据,再对比独立候选目录;展示文件 diff、复杂度增量和门禁结果。删除必须显式声明,不得从候选缺失推断。
- `evolve` 可以自动完成证据聚类、数据集、候选工作区、候选生成、确定性评测、压缩推荐、版本快照和 Shadow;不得把缺少 expected 的反馈伪装成测试,也不得让候选生成器看到 baseline 评分结果或 holdout assertions。
- Canary/Active 必须引用同一份未漂移 Release Plan 并停在确认点;不得自动 Global。发布后必须验证并返回 ReleaseRecord 与回滚入口。
- 应用修改必须引用已预览的同一 plan id;target/candidate/plan 漂移、preflight 阻断或用户未确认时不得写入。写后验证失败自动回滚,成功后返回维护记录和安全撤销入口。
- Canary 必须使用同一份 release plan id;Global/Profile 安装由 Agent Skill Hub 生成和执行计划。
- Plugin/runtime 只给安装建议,不伪装成普通 Skill 链接。

## 用户输出

优先使用这些自然语言名称:推荐方案、变更计划、复杂度变化、维护记录、操作记录、验证结果、撤销本次修改、撤销本次安装。内部可使用 DecisionReport、InstallPlan 等结构,但不要要求用户理解它们。

默认先给用户可读摘要,只回答三件事:结果是什么、对用户或真实项目有什么影响、下一步是否需要用户决定。不要默认展示命令、原始 JSON、内部 ID、哈希/指纹、状态枚举或实现层名称。只有用户要求排障、审计或技术细节时,才在“技术详情”中展开。

审批问题必须描述用户将授权的实际动作、作用范围和能否撤销,不要只要求用户“批准 Canary/Active、Plan ID 或 ReleaseRecord”。部分成功必须明确说“整体尚未完成”:例如文件已恢复但操作记录失败时,先说明已恢复的内容和仍失败的环节,不得包装成通过。

涉及发布、安装、失败恢复或跨任务 handoff 时,读取 `references/user-feedback-standard.md`。

## 用户可见创建状态

创建链路只向用户展示这六个状态;内部结构可以映射,但不得把低状态包装成高状态:

1. `needs_discovery`:还缺少会改变结果的信息。
2. `candidate_incomplete`:候选存在,但仍有内容缺口(门禁阻断、FAIL 或 SEC 命中)。
3. `candidate_ready`:完整候选和预览已准备,尚未写入。
4. `created_untried`:已按预览写入并通过创建检查,尚未验证真实任务效果。
5. `validated`:至少一个真实任务已完成,并有对应证据。
6. `needs_improvement`:真实失败已记录,等待候选修复。

写后流程、创建评审反馈模板和创建后简易自动化测试入口见 `references/creation-review.md`。

评测必须分开说明结构健康、证据覆盖与真实任务效用。没有 baseline/holdout/真实 rollout 时,明确写“尚未验证实际效果”,不能把静态分数冒充效果分。

本版本只执行确定性 status/字符串/regex/JSON 断言,不调用 LLM。结果 artifact 必须来自外部真实 rollout 或可信 harness;评测 suite 中不得包含或执行 command/script。

## 停止点

- 缺少会实质改变方案的输入,或没有足够独立 leakage group 构建 holdout。
- 用户尚未批准写入、安装、Global 或 Plugin/runtime 变更。
- Doctor hard gate、目标冲突、source/plan 漂移或操作记录不再安全可撤销。
- 修改没有失败模式/预期行为/回归证据契约,或维护 preflight/postflight 被阻断。
- 复杂生产 Skill 尚无 spec/plan、失败路径或 high-risk case。
- 商业/工业级或多版本 Skill 没有产品边界、架构事实源、版本计划或当前验收标准。
- 自进化候选未通过 lint/Doctor、holdout、high-risk 或 negative-transfer gate,或 Release Plan/channel/target 已漂移。

停止时保留 JourneySession,用普通用户能采取行动的语言给出阻断原因和唯一下一步;不要丢失上下文或把内部记录字段当作结论。
