# Skill Engineering Product Roadmap

本文件是版本规划的单一入口，独立回答：当前发布了什么、1.0 要稳定什么、2.0 正在开发什么、什么条件满足才算发布。

## 版本总览

| 版本 | 状态 | 核心定位 | 发布结论 |
|---|---|---|---|
| `0.1.0` | 已发布基线 | Public Beta 本地生命周期闭环 | 已发布 |
| `0.1.1` | 已并入 1.0 | Security Doctor：AST、source-to-sink、SARIF | 不单独发布 |
| `1.0.0` | Stable | Stable Lifecycle Contract | 本地与远程安装门禁通过，正式发布 |
| `1.1.0` | Stable | Native Authoring：单安装完整创建、内容门禁、创建评审与自动化测试 | 2026-08-01 正式发布；正式 Tag 用户回归已完成，`passed_with_limitations`、无阻断 |
| `1.1.1` | Next / P2 | 维护分级与版本管理：小修、功能升级、重构分流与 SemVer 闭环 | 2026-08-01 非计划任务已登记；Handoff 已准备，Spec/Plan 待完成 |
| 下一兼容功能版（建议 `1.2.0`） | 工作树已验证，未发布 | [业务对话、工作流拆分与测试先行](sprints/2026-12-15-product-design.md) | 待决定合入基线、候选版本及发布范围 |
| `2.0.0` | 暂停 | Architecture Guardian | 待 `1.1.1` 维护分级与版本管理收口后重新排期 |

当前代码包和最新正式发布版本均为 `1.1.0` Stable（Native Authoring）。发布前 Codex 真实 E2E 与工程门禁已经通过；正式 Tag 的远程安装、新手创建、真实使用、失败修复、维护记录与 undo 已在独立 Codex 项目完成。`1.1.1/2.0` 开发中不表示已发布或可以替代当前 1.x 稳定契约。

跨版本治理原则：所有 Skill 创建或扩展先形成 mini Product、mini Spec、mini Plan；复杂、生产、商业或多版本 Skill 再升级完整治理。该原则的 Spec/Plan 见 [`Universal Mini Governance`](specs/2026-10-20-universal-mini-governance-spec.md)。

创建与维护增强：所有 Skill 的 mini Spec 增加 Boundary Contract 和行为测试矩阵；维护计划增加有限修复轮数与收敛门，避免结构债务造成无限体检循环。当前实现与验证记录见 [`Boundary Contract、Skill TDD 与维护收敛`](specs/2026-10-20-boundary-tdd-convergence-spec.md)。

本轮授权的未发布增量：[内部维护架构审查](specs/2026-10-29-maintenance-architecture-review-spec.md)已完成本地实现、独立评审与工程验证，状态见[专项 Sprint](sprints/2026-10-29-maintenance-architecture-review.md)。只增加原维护链路的声明/累计事实门禁，不改变正式版本，不替代 1.1.1 或完整 2.0 排期。

后续[CLI 默认强制审查](specs/2026-10-29-mandatory-architecture-review-spec.md)已本地完成并验证，覆盖新预览、旧计划 Apply 和 Active 复用入口；既有安装同步核对与仓库外实测通过。仍为未发布增量，不改变上述版本排期。

[自然语言自动激活](specs/2026-10-29-implicit-skill-activation-spec.md)已完成本地实现、原生宿主与既有安装验证；仍为未发布增量，不改变1.1.1/2.0排期，名称优化继续暂缓。

[用户边界确认](specs/2026-10-29-skill-boundary-confirmation-spec.md)已按确认范围完成独立本地增量并验证；正式版本和其他Sprint不变。[专项迭代](sprints/2026-10-29-skill-boundary-confirmation.md)跟踪确认门禁、类型验收和真实证据限制，不扩展运行时平台或自动评测产品。

## `0.1.x`：本地生命周期基线

### 已交付能力

- 判断一个需求应该成为 Skill、Script、Plugin/runtime、项目规则或不新增产物；
- 从第一版开始按最小架构和安全边界生成完整候选；
- 创建 Preview → 同一 immutable plan Apply → postflight/失败清理；
- lint、Doctor、确定性 baseline/holdout/high-risk/negative-transfer 评测；
- 隔离候选、复杂度 diff、维护记录、verify 和 undo；
- evolution proposal、Pareto、immutable version、Shadow/Canary/Active；
- Product、Architecture、Spec、Plan、ADR、Sprint、Daily Log 和发布证据。

### `0.1.1` Unreleased 增量

- `SEC108-SEC111`：动态执行、动态导入、不安全 shell、外部输入到执行 sink；
- `doctor/audit --format sarif`；
- SkillSpector 对比、规则 fixture 和安全回归。

### 已由 1.0 收口的限制

- CLI/JSON/contract/record 已冻结为 1.x 兼容接口；
- wheel、干净环境安装和升级/回滚说明已进入 1.0 发布门禁；
- 静态结构健康不等于真实任务效用；
- 不自动 Global 安装或公开发布。

## `1.0.0`：Stable Lifecycle Contract

### 目标

1.0 不继续扩张主架构，而是把 0.1.x 已验证能力变成用户可长期依赖的稳定产品。

### 必须交付

- 稳定 CLI、错误码、JSON、contract、plan、record 和 schema version；
- 0.1.x 输入的兼容读取、明确迁移错误和废弃周期；
- wheel 构建、干净环境安装、Python 支持矩阵和 smoke；
- baseline、holdout、high-risk、negative-transfer 和独立评审组成的 release evidence；
- maintenance/release verify、rollback 和历史记录可复现；
- README、版本源、Changelog、Roadmap、发布日志和测试证据一致。

### 实施阶段

1. **Contract inventory**：列出所有公开/preview/internal 接口；
2. **Compatibility**：冻结 schema，补旧格式读取和迁移；
3. **Packaging**：wheel、安装 smoke 和支持矩阵；
4. **Evidence**：固定发布证据、独立评审和回滚；
5. **Release Candidate**：完整门禁通过后生成 RC，用户批准后才 tag/publish。

### 1.0 发布门禁

- 所有公开接口有 schema/version 和回归；
- 干净环境安装与升级/回滚 smoke 通过；
- production evidence 不只是声明，而是可重算的行为报告；
- pytest、Ruff、Skill validation、production Doctor、credential lint、diff check 全通过；
- commit、push、tag 和公开发布分别获得授权。

当前 Stable 事实源：[`v1.0 Sprint`](sprints/2026-07-v1.0-stable-contract.md)、[`1.x 公开契约`](references/v1-public-contract.md)、[`兼容与回滚`](guides/v1-compatibility.md)、[`四个 Use Case`](testing/2026-07-18-v1-use-cases.md)和 [GitHub Release v1.0.0](https://github.com/wukongai/skill-engineering/releases/tag/v1.0.0)。

### 不进入 1.0

- Blueprint/IR 主架构；
- 云端协作、RBAC、托管评测；
- 自动 Global 发布；
- 用单一静态分数宣称真实效用。

## `1.1.0`：Native Authoring（Stable）

### 目标

普通用户只安装 `skill-engineering`、只描述目标，即可在交互引导下一步步得到任务专属、内容完整、工程架构优雅的 Skill；创建终点包含 Doctor 评审分数和简易自动化测试入口，不再依赖官方 `skill-creator`、宿主专用作者 Skill 或独立 Python CLI 完成核心创建。

### 必须交付

- Authoring Brief 契约与原生完整候选生成（Native Authoring Kernel）；
- Content Completion Gate：占位、空资源、通用 fallback、断链引用阻断 Apply；
- 创建评审与评分（复用 Doctor v2）、用户可见状态机、创建后简易自动化测试入口；
- Codex、Claude Code、Hermes、Pi、Kimi CLI 宿主适配契约；
- 1.0 CLI/JSON/contract 兼容与 `scaffold_only` 降级语义；
- Case A–F 验收证据、全量门禁与文档同步。

事实源：[`1.1 Spec`](specs/2026-07-29-v1.1-native-authoring-spec.md)、[`1.1 Plan`](plans/2026-07-29-v1.1-native-authoring-plan.md)、[`ADR 0008`](adr/0008-native-authoring-kernel.md)、[`1.1 Sprint`](sprints/2026-07-v1.1-native-authoring.md)。

发布边界：[`v1.1.0 正式发布决策`](testing/2026-08-01-v1.1-release-decision.md)
明确记录发布前已完成证据与发布后正式 Tag 用户回归。发布后回归现已完成，见
[`v1.1.0 发布后完整用户回归`](testing/2026-08-01-v1.1-post-release-user-regression.md)；结论不宣称覆盖
所有新手路径、宿主和生产环境。

### 不进入 1.1

- 创建后阅读、注释和 Skill Graph（`1.2.0`）；
- 云端服务、模型 Provider、托管平台；
- 自动 Global 安装；
- 2.0 Architecture Guardian 新能力。

## `1.1.1`：Maintenance Tiers & Versioning（Next）

任务属性：2026-08-01 非计划任务，优先级 P2。当前只完成任务登记与 Handoff，
尚未完成 Spec/Plan，也未进入 `1.1.0` 发布内容。

### 目标

让普通用户更新老 Skill 时，系统先区分紧急补丁、范围功能升级和计划性重构，
只让真正阻断本次变更的问题阻止交付；整体结构债务进入独立重构计划。普通
`improve` 同时建立当前版本、目标版本、SemVer 建议、维护记录、Changelog 和
发布审批的可追踪关系。

### 当前边界

- 保留 v1.1 已有独立 candidate、不可变 plan、preflight/postflight、自动回滚、
  history 和 undo。
- 不因体检发现全局历史债务而默认强迫紧急小修进入全量重构。
- production 修改仍必须有回归证据；测试范围按变更等级确定，但不能降低共享
  安全和兼容门禁。
- Git branch、commit、push、tag、Release 继续是独立边界；Skill Engineering
  不自动发布。
- 实现前先完成 Spec、Plan；跨版本公开契约变化需要 ADR 和 1.x 兼容策略。

恢复入口：
[`v1.1.1 Maintenance Tiers & Versioning Handoff`](handoffs/2026-08-01-v1.1.1-maintenance-versioning-next.md)。

## `2.0.0`：Architecture Guardian（暂停，待 `1.1.1` 收口后重新排期）

### 目标

2.0 让 Skill Engineering 从“检查单个 Skill 是否健康”升级为“持续守护整个 Skill 架构”：机器能够理解组件职责、执行拓扑、治理等级、依赖、路由冲突和 context budget，并对架构变化生成可审计计划。

### Blueprint 三轴

1. **Component role**：entry、atomic、router、orchestrator、adapter、reference、script、test；
2. **Execution topology**：entrypoint、stage、delegate、state、side effect、rollback；
3. **Governance level**：personal、team、production、commercial 及其证据要求。

### Phase 1：Blueprint/IR 契约（暂停，待 `1.1.1` 收口后重新排期）

- [x] Blueprint JSON schema `1.0.0`；
- [x] Python Blueprint/Topology/Governance/Dependency 数据模型；
- [x] canonical JSON、确定性 SHA-256 fingerprint；
- [x] unknown/legacy 和未知 extensions 保留；
- [x] Blueprint 敏感值门禁与基础回归；
- [ ] atomic/router/orchestrator/adapter fixtures；
- [ ] 从真实 1.x Skill/contract 生成只读 inventory；
- [ ] schema、negative、migration、rollback 和 high-risk 完整证据。

### Phase 2：Guardian checks

- 依赖图、未声明依赖和循环依赖；
- 重复职责、route collision 和 trigger overlap；
- context budget、入口厚度和 progressive disclosure；
- state/side-effect/rollback 与治理等级适配度；
- 每个 finding 包含证据路径、severity、remediation 和 regression contract。

### Phase 3：Semantic Diff 与维护计划

- baseline/candidate 的组件新增、删除和职责变化；
- 执行拓扑、依赖、安全边界和治理等级变化；
- 将 guardian finding 转为 create/improve preview plan；
- 继续使用 target/candidate/plan fingerprint、审批、postflight、verify 和 undo。

### Phase 4：迁移与 2.0 RC

- 生成拆分、迁移、压缩和废弃候选；
- 1.x contract/plan/record 的只读导入和迁移报告；
- behavior baseline/holdout/high-risk/negative-transfer 验证；
- 2.0 RC、升级/回滚指南和发布记录。

### 2.0 兼容承诺

- 读取 1.x Skill 和 contract，不要求用户一次性重写；
- 缺失架构事实使用 `unknown/legacy`，不让模型编造；
- 所有架构修改先生成 preview plan，不自动 Apply；
- Guardian 不替代 Doctor、evaluate 或 Agent Skill Hub；
- 2.0 schema 破坏性变化必须提供 migration 和 rollback。

### 2.0 发布门禁

- Blueprint inventory 对同一输入可重复且 fingerprint 稳定；
- semantic diff 能区分文本变化与架构变化；
- negative/high-risk case 证明不会自动修改生产 Skill；
- 1.x 兼容 fixture 和迁移/回滚 E2E 通过；
- 真实仓库验证不降低 0.1.x/1.x protected behavior；
- 完整工程门禁和独立发布授权通过。

## 2.0 之后

| 方向 | 归属 | 说明 |
|---|---|---|
| Skill Portfolio、owner、stale、多项目依赖图 | `2.1+` | 与 Agent Skill Hub 的 registry/profile 边界对齐 |
| Behavior Eval Lab、provider-neutral rollout runner | 2.0 后续实验轨道；Waza 研究已完成，尚未进入当前 Sprint | clean-room 重写 without/current/candidate、grader、trial、CI、replay、pressure、multi-turn 与跨模型矩阵；详见 Backlog Epic |
| 安装模拟、升级兼容、供应链证据 | `2.1+` | 依赖 1.0 稳定 contract 和 2.0 Blueprint |
| 云端协作、RBAC、托管评测、SLA | 未来商业版本 | 不进入当前开源核心 Sprint |

旧 Roadmap 中的 `v0.2 Architecture Guardian` 已升级为 `2.0`；`v0.3 Behavior Eval Lab` 和 `v0.4 Portfolio/Distribution` 保留为 2.0 后续方向，不再作为当前 0.x 发布承诺。

## 版本执行规则

- 当前承诺以 `docs/TASK.md` 和当前 Sprint 为准；
- 功能开发必须先有 Spec 和 Plan，跨版本结构取舍必须有 ADR；
- Unreleased、Preview、RC 和 Stable 必须明确区分；
- 结构分数、evidence-declared 和真实行为效用分别报告；
- commit、push、tag、公开发布和 Global 安装是独立授权点。

相关入口：[`VERSIONING.md`](VERSIONING.md)、[`FEATURE-MATRIX.md`](FEATURE-MATRIX.md)、[`releases/RELEASE-LOG.md`](releases/RELEASE-LOG.md)、[`sprints/2026-07-v2.0-architecture-guardian.md`](sprints/2026-07-v2.0-architecture-guardian.md)。
