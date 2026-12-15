# 当前任务

当前版本：`1.1.0` Native Authoring Stable，已获准并于 2026-08-01 正式发布；
正式 Tag 的完整新手用户回归已在独立 Codex 项目完成。`1.1.1` 维护分级与版本管理
已获准启动；`2.0.0` Architecture Guardian Phase 1 暂停，保持开发预览。

## 业务产品定义与工程交付

- [x] 对照第 04、09、11 关完成需求核对，制定[规格](specs/2026-12-15-product-design-spec.md)、[计划](plans/2026-12-15-product-design-plan.md)与[专项迭代](sprints/2026-12-15-product-design.md)。
- [x] 建立先失败再实现的回归，完成对话引导、八格与版本摘要、只读审阅和分环节交接。隔离候选通过独立审查。
- [x] 曾按要求保留预览。用户随后批准写入，已按同一计划应用并通过正式复验。见[维护记录及回退范围](testing/2026-12-15-product-design.md#项目写入与复验)。
- [x] 从本机安装入口模拟不同学员，核对实际成品、停止条件和恢复行为。详见[课堂端到端测试](testing/2026-12-15-classroom-e2e.md)。
- [ ] 跟踪[自然语言入口和目录权限](BACKLOG.md#课堂试跑后的入口与目录问题)。本次只同步源码，版本发布另行决定。

## Done：自然语言与模糊语义自动激活

- [x] IA-0：350项基线、隔离副本、[需求合同](specs/2026-10-29-implicit-skill-activation-spec.md)、[实施计划](plans/2026-10-29-implicit-skill-activation-plan.md)、[专项迭代](sprints/2026-10-29-implicit-skill-activation.md)已落地。
- [x] IA-1：意图前置元数据、上下文澄清、反例与测试。
- [x] IA-2：原生宿主实际激活与独立holdout验证。
- [x] IA-3：独立评审、同一维护计划应用及既有安装合并验证。
- [x] IA-4：工程门禁及[证据状态](testing/2026-10-29-implicit-skill-activation.md)回填。

- [x] IA-5：按2026-10-29追加授权完成本轮提交推送及远端核验，见[源码提交与推送收尾](testing/2026-10-29-implicit-skill-activation.md#源码提交与推送收尾)。

名称优化继续暂缓，不扩展其他Sprint；本次提交推送依据本轮新授权。

## Done：CLI 强制维护架构审查（2026-10-29，后续授权）

- [x] MR-0：404 项基线、独立候选与[需求合同](specs/2026-10-29-mandatory-architecture-review-spec.md)、[实施计划](plans/2026-10-29-mandatory-architecture-review-plan.md)、[架构决定](adr/0011-mandatory-maintenance-architecture-review.md)、[专项迭代](sprints/2026-10-29-mandatory-architecture-review.md)已落地。
- [x] MR-1：缺声明预览阻断、旧计划 Apply 防绕过、历史恢复兼容。
- [x] MR-2：CLI/Active 同一审查输入与 Skill 规范同步。
- [x] MR-3：独立评审、精确应用、同一计划验证与完整门禁。
- [x] MR-4：既有安装入口同步核对、仓库外实测及[验证记录](testing/2026-10-29-mandatory-architecture-review.md)回填。
- [x] MR-5：按后续授权提交独立范围并推送，实际状态见[源码交付记录](testing/2026-10-29-mandatory-architecture-review.md#提交范围复验与远程交付)。

本轮收紧未发布维护写入策略，正式版本保持 1.1.0，不扩展其他 Sprint 或公开发布。

## Done：维护架构审查阶段（2026-10-29，前轮授权）

- [x] AR-0：完成现有能力盘点、316 项原测试基线、隔离候选与受保护改动指纹。
- [x] AR-1：先落地 [需求合同](specs/2026-10-29-maintenance-architecture-review-spec.md)、[实施计划](plans/2026-10-29-maintenance-architecture-review-plan.md)、[架构决策](adr/0010-internal-maintenance-architecture-review.md)和[专项 Sprint](sprints/2026-10-29-maintenance-architecture-review.md)。
- [x] AR-2：内部阶段、四类需求裁决、整体审查、累计预算/债务与原维护引擎接入。
- [x] AR-3：TDD、旧计划兼容、同一候选维护应用、独立评审与全量门禁。
- [x] AR-4：更新使用说明、事实源状态和[本轮测试记录](testing/2026-10-29-maintenance-architecture-review.md)。
- [x] AR-5：按用户后续授权核对既有安装入口，并完成[仓库外架构流程实测](testing/2026-10-29-installed-architecture-review-smoke.md)。原实现已完成，此项为新增安装跟进验证。

本轮为用户明确授权的未发布增量；正式版本保持 1.1.0，不关闭其他 Sprint。完整 Guardian、自动行为 runner 和维护轮次上限修复保留后续范围。

## In Progress：Universal Mini Governance（跨版本治理原则）

- [x] MG-0：确认所有 Skill 先经过 mini Product、mini Spec、mini Plan，复杂或商业 Skill 再升级完整治理。
- [x] MG-1：建立 Universal Mini Governance Spec/Plan 与 `mini-governance.md` 入口。
- [x] MG-2：更新创建路由、Authoring Brief、契约、产品/架构文档和回归测试。
- [ ] MG-3：完成全量工程门禁与独立评审；本任务不包含 commit、push、tag 或公开发布。

## In Progress：Boundary Contract、Skill TDD 与维护收敛

- [x] BT-0：建立 Boundary Contract、行为测试和维护收敛 Spec/Plan。
- [x] BT-1：接入 Authoring Brief、Native Plan、Skill contract 和创建入口。
- [x] BT-2：接入维护目标、baseline、最大修复轮数、完成门和延后债务记录。
- [x] BT-3a：完成真实私董会/业务 Agent 偏题与收敛 fixture、全量行为回归、portable self-test 和 Doctor。
- [x] BT-3b：完成独立评审；行为 Runner、维护轮次状态机和 acceptance_cases 契约已复核通过。

## Released：v1.1 Native Authoring

- [x] 完成 1.1 Spec（含创建评审与评分、Case F 自动化测试）与 Plan。
- [x] NA-0：Sprint、ADR 0008、TASK/ROADMAP 登记，Hermes 骨架失败 RED 基线。
- [x] NA-1：Authoring Brief 契约与 journey 持久化。
- [x] NA-2：原生完整候选生成，移除 official skill-creator delegate。
- [x] NA-3：Content Completion Gate 与 `scaffold_only` 降级语义。
- [x] NA-4：创建评审与评分、用户可见状态机、创建后简易自动化测试入口。
- [x] NA-5：宿主适配契约与 Case E 跨宿主 fixture。
- [x] NA-6：1.0 兼容与迁移回归。
- [x] NA-7a：Codex review remediation、211 pytest、Ruff、portable self-test、
  production Doctor 100/A、credential lint、release consistency 与 diff check。
- [x] NA-7b：Codex 无 Creator 隔离 E2E（含 runtime failure →
  `needs_improvement`、修复、同一 Native Plan Apply/Verify、真实样本 `validated`）。
- [x] NA-7c：K3 remediation 终审 approved；按 ADR-0009 固定 Codex 为默认唯一
  真实宿主发布门禁，Hermes 真实 E2E 调整为非阻断兼容性证据。
- [x] NA-7d：同步发布策略；212 pytest、Ruff、Skill lint、portable self-test、
  production Doctor 100/A、credential lint、release consistency 与 diff check
  通过；Alibaba Skill Up + 真实 Codex 四个核心场景 4/4 通过，Microsoft
  Waza/Copilot 的未完成项与兼容性问题已按非阻断证据记录。
- [x] NA-7e：发布策略与三方评估收口提交为 `2227e2a`，已推送到
  `origin/codex/version-roadmap`。
- [x] NA-7f：Owner 明确授权并完成 merge、GitHub/Gitee `main` push、
  annotated tag `v1.1.0` 和正式 GitHub Release；发布前构建与干净环境 smoke、
  发布后远程 Tag 与附件复核均通过。
- [x] NA-7g：从远程正式 Tag 安装，在全新隔离项目完成普通用户的完整创建、
  17 条合成反馈真实使用、未授权 Slack 维护阻断、只读草稿修复、维护记录与
  真实 undo；结论为 `passed_with_limitations`，无阻断问题。证据见
  [`发布后完整用户回归`](testing/2026-08-01-v1.1-post-release-user-regression.md)。

## In Progress：v1.1.1 Maintenance Tiers & Versioning（非计划 P2）

- [x] MT-0a：2026-08-01 非计划任务登记为 P2，建立
  [`当前 Sprint`](sprints/2026-08-v1.1.1-maintenance-versioning.md) 与 OB Task。
- [ ] MT-0b：从
  [`v1.1.1 Handoff`](handoffs/2026-08-01-v1.1.1-maintenance-versioning-next.md)
  恢复上下文，完成现状盘点、Spec、Plan；跨版本契约取舍需要 ADR。
- [ ] MT-1：把 `hotfix / feature / refactor` 维护分级、当前阻断与结构债务分离、
  分级回归范围落入稳定契约。
- [ ] MT-2：为普通 `improve` 增加当前/目标版本、SemVer 建议、维护记录与
  Changelog/发布边界，同时保持 1.x 兼容读取。
- [ ] MT-3：完成 TDD、迁移/回滚、真实老 Skill 用例、全量门禁与独立评审。

## Paused：v2.0 Architecture Guardian Phase 1（1.1 期间暂停）

- [x] 定义 Blueprint/IR schema version、三轴字段、unknown/legacy 和 fingerprint。
- [ ] 为 atomic/router/orchestrator/adapter 建立最小 Blueprint fixture 与负例。
- [ ] 实现只读 Blueprint inventory，不接入 apply。
- [x] 完成 Blueprint schema、migration、rollback 和敏感信息基础门禁回归。
- [ ] 补齐真实 Skill inventory 的 schema/迁移/rollback evidence，并保持不接入 apply。

## v1.0 Stable Contract Released

- [x] 统一用户可见 Agent Skill 身份为 `skill-engineering`，移除 `skill-guide` 顶层暴露并增加隔离安装/创建/Doctor 回归。
- [x] 将普通用户安装入口统一为标准 `npx skills add` / `npm exec`，并把 clone/fork 限定为源码学习与二次开发路径。
- [x] 冻结 CLI/API/JSON/contract schema 与兼容策略。
- [x] 完成 wheel 门禁、Python 支持矩阵、迁移/回滚文档和远程默认分支安装 smoke。
- [x] 固定 release evidence、独立评审入口、回滚和废弃周期。
- [x] 在同一 1.0.0 候选上完成四个 Use Case 和全量质量门禁（133 pytest、Ruff、Skill validation、Doctor 100/A、credential lint、diff、wheel 和干净环境 smoke）。
- [x] 推送默认分支并通过远程标准安装 smoke；只发现并安装 `skill-engineering`，安装副本 Skill validation 与 production Doctor 通过。
- [x] 补齐 Agent Skill-only 干净环境的 Python runtime 依赖检测，并从远程同一候选完成 create preview → apply → doctor 复验。
- [x] 获得 `v1.0.0` tag 与 GitHub Release 的单独授权；发布提交作为正式 tag 目标。
- [x] `v1.0.0` annotated tag 已指向发布提交 `c841c59`，GitHub Release 已正式发布并设为 Latest：<https://github.com/wukongai/skill-engineering/releases/tag/v1.0.0>。
- [x] 在 v1.0 tag 前迁移到 Apache-2.0，版权人为“艾笑”；补齐 NOTICE、citation、品牌边界，并在 README 提供 CLI/Agent Skill 双轨安装矩阵。

## Apache-2.0 与安装策略收口（2026-07-18）

- [x] 通过 Spec、Plan 和 ADR 0006 固定 Apache-2.0、署名追溯、用户内容与品牌边界。
- [x] 对齐 `LICENSE`、`NOTICE`、`CITATION.cff`、`TRADEMARKS.md` 与 Python 包元数据。
- [x] 对齐 README、PRODUCT、CONTRIBUTING、版权安装指南、VERSIONING、CHANGELOG、Sprint 和发布证据。
- [x] 全量门禁、PM 独立复核和 OB task 同步完成；本 Apache-2.0 与安装策略窗口已关闭。

- [x] 对比 NVIDIA SkillSpector，并固定可复核的上游 commit 与采用矩阵。
- [x] Doctor 增加 Python AST 动态执行、不安全 shell 和外部输入到执行 sink 检查。
- [x] Doctor/audit 增加 SARIF 2.1.0 输出，同时保持默认文本和 `--json` 兼容。
- [x] 通过独立候选和同一 maintenance plan 更新 Skill Engineering Doctor 规则参考。
- [x] 完成 v0.1.1 pytest、Ruff、Skill validation、credential lint 和 diff check。

## SkillSpector Review / v0.1.1 收口

- [x] 核对用户所称 “Skill Spectre” 实际对应的 NVIDIA/SkillSpector，并固定公开仓库 commit `8f534e2951e0b7d0b8fb8e84832cd3605f95c032`。
- [x] 吸收 AST 行为规则、局部 source-to-sink 风险关联和 SARIF 2.1.0 输出；保留原有文本与 `--json` 兼容。
- [x] 完成对比证据、README、Roadmap、功能矩阵、发布日志和测试记录的同步。
- [x] 完成全量验证：pytest 116 passed、Ruff、官方 Skill validation、production Doctor 100/A、credential lint、diff check 和文档/schema 检查。
- [x] 变更已提交为 `c58d389`，推送到 `codex/version-roadmap`，并建立 Draft PR #2。
- [x] `0.1.1` 不单独 tag/release；相关能力已并入并随 `v1.0.0` 正式发布。历史 Draft PR 不作为 1.0 发布入口。

## OB Task 对齐：SkillSpector Review 与 2.0 启动

> 本节是可直接同步到 Obsidian/OB 的任务摘要；项目仓库的正式事实源仍是本文件、当前 Sprint 和 Handoff。

- **任务名称**：Skill Engineering：对比 NVIDIA SkillSpector，吸收安全能力并启动 2.0 Architecture Guardian。
- **任务状态**：SkillSpector review 与 `v1.0.0` 正式发布均已完成；2.0 Phase 1 开发中。
- **版本范围**：`0.1.1` Security Doctor 收口、`1.0.0` 稳定化规划、`2.0.0` Architecture Guardian Phase 1。
- **任务目标**：在不破坏现有 CLI、JSON、contract 和发布边界的前提下，引入 AST 行为检查、局部 source-to-sink 风险关联、SARIF 输出，并建立可继续开发的 Blueprint/IR 架构事实层。
- **已完成交付**：
  - 固定 NVIDIA/SkillSpector 上游 commit `8f534e2951e0b7d0b8fb8e84832cd3605f95c032` 与采用矩阵；
  - 完成 AST 动态执行、不安全 shell、外部输入到执行 sink 的 Doctor 规则；
  - 完成 SARIF 2.1.0 输出，并保留默认文本与 `--json` 兼容；
  - 完成 Blueprint schema/model、canonical JSON、SHA-256 fingerprint、unknown/legacy、敏感扩展字段门禁和基础 migration/rollback 回归；
  - 完成 pytest 116、Ruff、官方 Skill validation、production Doctor、credential lint、diff check 和文档/schema 检查；
  - 变更已提交为 `c12f6b0`；前序实现提交为 `c58d389`。
- **当前待办**：
  - 为 atomic/router/orchestrator/adapter 建立最小 Blueprint fixture 与负例；
  - 实现真实 1.x Skill/contract 的只读 Blueprint inventory；
  - 补齐真实 inventory 的 schema、migration、rollback、敏感信息和 0.1.x 回归 evidence；
  - 不接入 apply，不创建 tag，不进行公开发布或 Global enable。
- **验收依据**：[`SkillSpector 测试证据`](testing/2026-07-15-skillspector-security-doctor.md)、[`v2 Phase 1 Handoff`](handoffs/2026-07-16-v2-phase1-next.md)、[`当前 Sprint`](sprints/2026-07-v2.0-architecture-guardian.md)。
- **OB 后续动作**：1.0 发布任务关闭；下一次只从 2.0 fixture 开始，完成后同步更新本 Task、Sprint、Daily Log、测试 evidence 和 Handoff。

## v0.1.x Done / Baseline

- [x] 新需求先自查和逐步澄清,信息不足保持 `needs_discovery`。
- [x] 产物判断先于 Skill 架构和 Product/版本治理。
- [x] 完成 v0.1 Public Beta Spec 与 Plan。
- [x] 建立 Product、Constitution、Roadmap、Backlog、Sprint、ADR、Daily Log 和版本体系。
- [x] 创建必须使用同一预览计划 Apply。
- [x] 创建后结构验证，失败自动清理。
- [x] production 创建区分结构完成与发布证据完成。
- [x] 对齐“快速生成 + 从第一版工程化 + 全生命周期保持”的产品承诺并增加回归门禁。
- [x] Skill Engineering 增加复杂/商业 Skill 工程治理路由。
- [x] 更新 README、贡献、安全和 CI。
- [x] 完整门禁与隔离 E2E。

## v0.1.0 Release Gate（历史）

- [x] pytest 全通过。
- [x] Ruff 全通过。
- [x] Skill Engineering production Doctor 零 FAIL/WARN。
- [x] 凭证 lint 通过。
- [x] `git diff --check` 通过。
- [x] README、版本、Changelog、Roadmap、Task 和 Sprint 一致。
- [x] 用户确认真实仓库变更。
- [x] commit、push、tag 和公开发布已获得明确授权。

## v0.1.1 Security Doctor Gate

- [x] SkillSpector 对比证据固定到公开仓库 commit。
- [x] AST 安全规则、SARIF 输出和旧 CLI 兼容回归通过。
- [x] Skill Engineering 同一 maintenance plan Apply、postflight、verify 通过。
- [x] pytest 116 passed。
- [x] Ruff、官方 Skill validation、production Doctor 100/A、凭证 lint、diff check 通过。
- [x] commit、push 已完成：`c58d389` / `codex/version-roadmap` / Draft PR #2。
- [x] `0.1.1` 不单独发布；能力已随用户单独授权的 `v1.0.0` tag 和 GitHub Release 正式交付。

## Done

- [x] 完成 Yao Meta Skill、Superpowers 和本地能力审计，并建立可复核研究与采用矩阵：[`Yao/Superpowers 研究`](research/2026-07-16-yao-meta-superpowers-architecture-adoption.md)。
- [x] 明确 V1 核心是创建 + 防架构腐化维护 + 检查 + 自进化 + 友好交互。
- [x] 完成 Microsoft Waza 竞品调研：固定上游 commit，核对 Skill CI、A/B、grader、trial、gate、snapshot/replay 和 dashboard 的真实实现边界；确认本项目已有 baseline/candidate/holdout/negative-transfer 结果比较器，但缺少自动 behavior runner。研究结论见 [`Waza 对比研究`](research/2026-07-20-microsoft-waza-comparison.md)。
- [x] 将 Behavior Evaluation Lab 拆为独立 Backlog Epic，并创建新任务 handoff；本轮没有修改实现，也没有把该能力加入当前 Architecture Guardian Phase 1。
- [x] 完成 `1va7/skill2loop` 固定 commit 调研、源码与测试核验、冲突/采用矩阵和 Observation Boundary 目标架构；实现工作留在 Backlog，不进入当前 v2 Phase 1：[`调研报告`](research/2026-07-20-skill2loop-observation-boundary.md)。

## Skill 边界确认与防跑偏

- [x] 保存用户明确要求、拟议方案、未确认范围和审查证据；不把规划保存写成功能完成。
- [x] [维护架构审查专项](sprints/2026-10-29-maintenance-architecture-review.md)及其强制门禁/意图激活后续已完成；新基线全量 449 passed，原确认与断言缺口已只读复验。
- [x] 2026-10-29 用户明确授权继续并修改任务状态，本轮现已完成本地应用与验证。
- [x] 用户已明确选择本轮范围；[需求与验收](specs/2026-10-29-skill-boundary-confirmation-spec.md)、[实施计划](plans/2026-10-29-skill-boundary-confirmation-plan.md)、[确认边界与类型检查决定（ADR0013）](adr/0013-confirmed-boundaries-and-behavior-policy.md)与独立[专项迭代](sprints/2026-10-29-skill-boundary-confirmation.md)已落地。
- [x] 隔离候选实现确认规则、Native和维护接入、类型检查及引导，定向TDD已运行。
- [x] 独立评审通过，同一预览应用及Verify无漂移；写后601项与全部工程门禁通过，见[验证记录](testing/2026-10-29-skill-boundary-confirmation.md)。
- [x] 项目与OB原卡按本轮交付收尾；单次及五轮宿主合成样例已记录，真实业务长期效用未验证。本地交付阶段未提交或推送；用户已追加授权本轮源码交付，见[提交与远端核验](testing/2026-10-29-skill-boundary-confirmation.md#源码提交与推送收尾)。未新增安装或正式发布。

[已确认需求](specs/2026-10-29-skill-boundary-confirmation-spec.md) · [阶段规划](plans/2026-10-29-skill-boundary-confirmation-plan.md) · [恢复交接](handoffs/2026-10-29-skill-boundary-confirmation-next.md) · [候选登记](BACKLOG.md#skill-边界确认与防跑偏)

- [x] 边界确认源码已合入远程 `main`，53个本轮文件、干净目录508项通过；目标功能分支已从本地和远程删除；[最终分支回执](testing/2026-10-29-skill-boundary-confirmation.md#最终分支与本地状态)。原项目本地 `main` 的独立 Skill Dissect 提交保留，未推送。
