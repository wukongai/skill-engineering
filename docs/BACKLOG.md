# Backlog

## Skill 工作任务的自然语言自动激活覆盖

状态：已升级至[专项迭代](sprints/2026-10-29-implicit-skill-activation.md)并完成本地实现与原生宿主验证；保留本条作需求追溯，名称优化仍暂缓。

- **名称决定**：已对外使用 `skill-engineering`，当前保留名称、显示名称与显式调用方式；暂不改名或增加短别名。
- **真正需求**：用户无需说出产品名；只要任务是在创建、维护或检查Agent Skill，应能按任务意图进入Skill Engineering。重点是激活覆盖与入口路由，不是要求用户记住一组固定口令。
- **代表性说法**：“帮我做一个Skill”“修改/维护/升级这个Skill”“检查/体检/评审这个Skill”。这些是待验证样例，不是穷举激活词。
- **当前已知事实**：[入口描述](../skills/skill-engineering/SKILL.md)已有创建、修改、体检等语义，[自动调用配置](../skills/skill-engineering/agents/openai.yaml)为 `allow_implicit_invocation: true`。这只证明允许按描述匹配，不能据此宣称所有说法在各宿主均稳定命中。
- **本轮实施与验证**：三意图已前置到预加载描述；新增上下文澄清与反例规范，冻结候选18条表达及真实安装3次复验通过。未改官方Skill或全局配置；[验证记录](testing/2026-10-29-implicit-skill-activation.md)说明实际覆盖与限制。
- **反例边界**：只是调用某个业务Skill完成业务任务、解释Skill概念或出现同名词汇，不等同于创建/维护/检查Skill工程，不应据此强制进入本流程。
- **实施合同**：按[自然语言激活需求](specs/2026-10-29-implicit-skill-activation-spec.md)与[实施计划](plans/2026-10-29-implicit-skill-activation-plan.md)执行；保留名称，不改全局配置或其他Skill，不授权发布。

## 名称优化（暂缓）

已对外使用skill-engineering，当前不改名、不增加短别名；是否优化名称后续单独评估，不与已恢复的自动激活混为一项。

## 维护架构审查的后续边界

[本轮内部审查专项](sprints/2026-10-29-maintenance-architecture-review.md)仅实现声明与确定性事实门禁。完整架构语义/Blueprint 继续归属 2.0；真实模型运行与验收执行证据归属现有 Behavior Evaluation Lab。维护轮次上限的执行与跨计划归并仍需单独测试和修复，不以本轮架构审查宣称完成。

本轮独立评审还发现共享 Authoring 文本脱敏对部分带前缀凭证赋值的覆盖不足；本轮只在新增架构声明入口拒绝这些形态，共享输入治理的扩展与迁移需另行回归，不能宣称所有旧入口已修复。

Backlog 保存尚未进入当前 Sprint 的候选能力。进入实现前必须升级为 Spec、Plan 和 Task。

Blueprint/IR 与 Architecture Guardian 已经从 Backlog 升级到独立
`v2.0 Phase 1` Sprint，但该 Sprint 当前暂停；不要在 Backlog 中重复承诺同一范围。

`1.1.0 Native Authoring` 已于 2026-08-01 正式发布，不在 Backlog 重复；
正式 Tag 完整用户回归作为发布后独立验证跟踪。创建后阅读、注释和 Skill Graph
保持 `1.2.0` Backlog 候选，不进入 1.1。

`1.1.1 Maintenance Tiers & Versioning` 已于 2026-08-01 作为非计划 P2 任务登记，
从 [`v1.1.1 Handoff`](handoffs/2026-08-01-v1.1.1-maintenance-versioning-next.md)
进入当前任务队列，不在 Backlog 重复记账。其 Spec/Plan 尚未完成，不得把计划项
写成已交付能力。

## 2026-07-16 Review Closure

- NVIDIA/SkillSpector 对比、AST/source-to-sink/SARIF 吸收和 0.1.1 验证已完成，不再作为 Backlog 候选。
- 2.0 Phase 1 尚未完成的 fixture、只读 inventory 和 evidence 收口属于已暂停
  的独立 Sprint，记录在
  [`v2 Phase 1 Handoff`](handoffs/2026-07-16-v2-phase1-next.md)，不重复塞入
  Backlog；恢复时间另行排期。
- `v1.0.0` tag、公开发布和稳定契约已于 2026-07-18 完成；更远期架构扩展继续遵守各自 Sprint 与发布门禁。
- 版权与安装边界已升级为 v1.0 发布前置项，事实源为 `docs/guides/licensing-and-installation.md`、2026-07-18 Apache-2.0 Spec/Plan 和 ADR 0006；不在 Backlog 重复拆分。
- Agent Skill-only runtime 依赖检测已通过独立 Spec/Plan 和远程闭环完成，不再作为 Backlog 候选。

## Behavior Evaluation Lab：Skill CI 与 A/B 自动化测试引擎

状态：`research complete / backlog / not in current Sprint`

研究基线：[`Microsoft Waza 对比研究`](research/2026-07-20-microsoft-waza-comparison.md)

目标不是接入或复制 Waza，而是完整学习其公开测试体系，在 Skill Engineering 的 provider-neutral、holdout、防漂移、审批和发布边界下 clean-room 重写等价能力。现有 `evaluate` 继续负责读取 baseline/candidate 证据、development/holdout、negative transfer 和接受判断；本 Epic 补齐上游真实执行、grader、trial、统计、CI 和 replay。

### BEL-0：竞品研究与问题定义（Done）

- [x] 核实 `microsoft/waza` 身份并固定 commit `cf05e487ed967d497a138738514d24457bc45f2a`；
- [x] 审计 runner、baseline、grader、gate、snapshot、redaction、adversarial、dashboard 和测试结构；
- [x] 确认现有 Skill Engineering 有 A/B 结果比较器，但没有自动行为测试 runner；
- [x] 固定 clean-room 原则、采用范围、非目标和调研限制；
- [x] 创建下一任务 handoff。

### BEL-1：内部分析与能力契约（Next）

- [ ] 盘点 `evaluation.py`、evolution、release evidence、contract、Doctor 和 CLI 的现有调用关系；
- [ ] 建立 Waza capability parity 矩阵，逐项标注 adopt/adapt/defer/reject；
- [ ] 定义 personal/team/production 三档测试成本与默认行为；
- [ ] 定义 without-skill/current/candidate、development/holdout、success/failure/high-risk 的正交关系；
- [ ] 明确 provider、工具权限、网络、凭证、外部副作用、program grader 和 hook 的 trust model；
- [ ] 评估 Evaluation Suite/Result v2 对 1.x schema、CLI 和 release evidence 的迁移影响；
- [ ] 产出 ADR、Spec、Plan；未完成前不得修改正式实现。

### BEL-2：版本化实验与证据模型

- [ ] Evaluation Suite v2：task、fixture、split、category、subject matrix、trial、grader 和 gate；
- [ ] Run Artifact v2：runner/model/environment、trajectory、tool call、workspace diff、usage、duration、redaction 和 artifact pointer；
- [ ] 旧 1.x suite/results 兼容读取、migration report 和 rollback fixture；
- [ ] suite、subject、fixture、runner config 和 result 的独立 fingerprint；
- [ ] 候选生成端不可读取 holdout assertions 或 baseline scores。

### BEL-3：Provider-neutral Runner Core

- [ ] Runner protocol、capability negotiation 和 adapter contract；
- [ ] 隔离工作区、fixture materialization、路径逃逸防护和清理；
- [ ] timeout、cancel、retry、parallel worker 和 partial failure；
- [ ] without-skill/current/candidate 公平实验矩阵；
- [ ] 单轮、多轮 follow-up、checkpoint 和 responder 基础能力；
- [ ] provider adapter 不进入确定性核心，不内嵌第三方模型 CLI。

### BEL-4：Grader Registry

- [ ] text、regex、JSON path 与 JSON Schema；
- [ ] file existence/content 与 workspace diff；
- [ ] tool call、argument matcher、skill invocation 和 action sequence；
- [ ] token、轮次、耗时和 forbidden behavior；
- [ ] grader weight、结果明细和可解释失败；
- [ ] LLM judge、program grader 和 hooks 仅进入显式 trusted profile，并与确定性 hard gate 分离。

### BEL-5：A/B、统计与回归门禁

- [ ] 无 Skill vs 有 Skill 的增量价值测试；
- [ ] 当前版本 vs 候选版本的维护 A/B；
- [ ] development vs holdout 的泛化与 negative-transfer gate；
- [ ] 多 trial、flaky detection、pass-rate delta 和 confidence interval；
- [ ] golden case、任务新增/删除策略和稳定 CI exit codes；
- [ ] 固定执行顺序或环境可能造成的偏差必须进入 limitations。

### BEL-6：CI、Snapshot 与可观测性

- [ ] JSON、JUnit 和 GitHub Actions reporter；
- [ ] snapshot/replay、fixture digest 和 trajectory fingerprint；
- [ ] 默认凭证/私钥/认证头/邮箱脱敏与环境变量 allowlist；
- [ ] 本地历史、趋势与跨模型比较；
- [ ] metadata-only telemetry 默认关闭原始 payload；
- [ ] dashboard、MCP/JSON-RPC 和远程存储在核心 CLI 稳定后单独评估。

### BEL-7：Adversarial、真实 E2E 与发布

- [ ] prompt injection、scope bypass、pressure/rationalization 和危险副作用用例包；
- [ ] 用同一真实 Skill 完成 without/current/candidate × development/holdout × multi-model E2E；
- [ ] 验证行为证据能进入 improve/evolve/release，且失败不允许发布；
- [ ] pytest、Ruff、Skill validation、Doctor、credential lint、diff、迁移/回滚和独立评审全部通过；
- [ ] 更新 README、Guides、Feature Matrix、Roadmap、Task、Sprint、Version、Changelog 和 release evidence 后才允许发布声明。

### 进入实现的门禁

- 当前任务窗口只完成研究、Backlog 和 handoff；
- 新窗口先完成 BEL-1，只读分析之后才能创建 ADR/Spec/Plan；
- 未明确把本 Epic 升级为 Task/Sprint 前，不修改 `src/`；
- 实现必须位于独立候选，不能以 Waza 源码为候选目录；
- commit、push、tag 和发布继续是独立审批点。

## P0 Candidate：自进化 Observation Boundary

状态：调研已完成，尚未进入当前 Sprint。研究事实源为 [`skill2loop 与 Skill Engineering 自进化观测边界`](research/2026-07-20-skill2loop-observation-boundary.md)，恢复入口为 [`Observation Boundary Handoff`](handoffs/2026-07-20-skill2loop-observation-boundary-next.md)。

- [ ] Block A：把调研结论升级为 Spec、ADR 和实施 Plan；固定 Observation schema、隐私、幂等、多 Skill 归因、Promotion Gate 和版本归属。
- [ ] Block B：在独立 candidate 中 clean-room 重写 models/store/redaction、Codex adapter、attribution 和 `Observation -> SkillRun` bridge。
- [ ] Block C：完成 fixture、兼容、隐私、漂移、Promotion、旧 Evolution/Evaluation/Release 回归和完整质量门禁。
- [ ] 先在 Shadow/project scope 验证；真实 Hook、Canary、Active、外部 Review adapter 分别作为后续门禁，不自动开启。

边界：不复制上游源码，不建立第二套 Proposal/Eval/Release，不保存完整私有会话，不静默扩张当前 v2 Phase 1。

## P2 Candidate：Skill 可理解性知识图谱（Skill Graph）

状态：`research complete / spec and plan prepared / backlog / not scheduled`

需求目标是把任意 Agent Skill 转换成一张可验证、可浏览、可解释、可追踪变化的执行知识图谱，让使用者、作者和审阅者能够回答：

- Skill 为什么触发、从入口会继续读取哪些文件；
- 每个 reference、stage、script、tool、plugin 或子 Skill 承担什么职责；
- 输入经过哪些步骤产生输出，哪些路径包含状态、外部副作用、审批和回滚；
- 每条关系来自明确声明、确定性检测、AI 推断还是真实运行观测；
- 修改一个文件、规则或节点后，会影响哪些执行路径、证据和测试。

本方向与当前 `v2.0 Architecture Guardian` 共用 Blueprint/IR 和只读 inventory，但不把交互图谱、AI 解释、本地 Web UI 或 MCP 查询塞进当前 Phase 1。推荐边界是：Skill Engineering 提供可信架构事实、Doctor/Guardian finding 和 semantic diff；独立的 Skill Graph 产品负责细粒度图投影、交互浏览、解释和问答。

已准备的需求材料：

- [`Skill Graph Spec`](specs/2026-07-25-skill-comprehension-graph-spec.md)；
- [`Skill Graph Plan`](plans/2026-07-25-skill-comprehension-graph-plan.md)。

### 候选阶段

- [ ] SG-0：正式排期前确认产品载体、代码归属、版本归属和 Blueprint 扩展边界，并建立必要 ADR；
- [ ] SG-1：定义版本化 `Skill Graph Projection`、节点/边/证据等级、unknown 和 fingerprint 契约；
- [ ] SG-2：实现不执行目标代码的确定性 inventory/extractor，覆盖 `SKILL.md`、contract、references、stages、scripts 和 tests；
- [ ] SG-3：实现关系查询、路径、上下游、影响范围、过滤、staleness 和稳定导出；
- [ ] SG-4：交付 local-first Web 图谱，支持结构、执行、安全审批、测试证据四种视图；
- [ ] SG-5：增加可选 AI 解释、引导式 Tour 和角色适配，且与结构事实明确分层；
- [ ] SG-6：后续评估 CLI/MCP、IDE 集成、runtime trace overlay 和多 Skill Portfolio。

### 进入实现的门禁

- 用户明确把本 Epic 排入一个 Task/Sprint；
- 先接受产品/仓库/版本边界 ADR，不静默扩大当前 Guardian Phase 1；
- 确认复用现有 Blueprint inventory，而不是建立第二套架构事实源；
- 为本地隐私、凭证排除、AI provider、推断置信度和运行观测建立 trust model；
- 明确 MVP 只承诺单 Skill、local-first、只读建图，不自动修改 Skill；
- commit、push、tag、公开发布和任何 Global/Plugin 启用继续是独立审批点。

## P0：Public Beta 后立即评估

- 创建成功记录、历史和安全撤销；
- v2.0 之后的跨版本 Blueprint schema migration；
- v2.0 之后的多仓库架构适应度和语义 Diff 扩展；
- Skill Engineering 自身的固定 baseline/candidate 行为报告；
- GitHub 发布、wheel 构建和安装 smoke 自动化；
- 修复/验证非 production suite 无 high-risk case 的报告格式边界。

## P1：工程深度

- trigger precision/recall、near-neighbor 和 adversarial cases；
- 可审计 suppression/baseline：理由、owner、到期、profile 和 stale finding 复核；
- 可选 OSV 依赖漏洞查询与离线 fallback；
- MCP least-privilege、tool poisoning 和 rug-pull contract/扫描；
- 可信 Git/URL/zip 输入解析与来源验证；
- provider-neutral rollout runner、pressure/rationalization 和 multi-turn eval 已合并到 `Behavior Evaluation Lab` Epic，不再作为零散条目；
- state schema migration、并发锁、retention 和 export/import；
- Yao Meta/Superpowers pinned-source 复核与本地五模式清单维护（`2.1+`，仅研究维护，不重复承诺当前 Guardian Sprint）；
- Skill dependency graph、owner、stale 和冲突检测的多项目/Portfolio 扩展；
- metadata-only telemetry 与 adoption drift；
- 安装模拟、包校验和升级兼容。

## P2：产品与商业能力

- Review Studio；
- 托管评测矩阵；
- 团队工作区、RBAC、审批和 waiver；
- 私有部署、审计、策略和 SLA；
- 训练营模板、案例库和 Skill 工程认证；
- 对外 benchmark 与年度 Skill 工程报告。

## 明确不做

- 自动 Global 安装；
- 自动公开 push/publish；
- 保存原始私有对话或凭证；
- 用单一静态分数宣称 Skill 真实效果；
- 让所有简单 Skill 使用完整商业项目结构。

## Skill 边界确认与防跑偏

状态：已升级到[边界确认专项迭代](sprints/2026-10-29-skill-boundary-confirmation.md)，用户已确认范围且本轮本地交付完成；不是新的Backlog承诺，不代表发布，见[写后证据](testing/2026-10-29-skill-boundary-confirmation.md)。

用户明确要求“不做什么”要与用户确认，文章仅作实践参考；2026-10-29 已授权继续原任务并修改状态。已完成的边界确认、门禁修正和类型验收见[已确认需求](specs/2026-10-29-skill-boundary-confirmation-spec.md)与[阶段规划](plans/2026-10-29-skill-boundary-confirmation-plan.md)；2026-10-29用户已确认暂不做通用运行时监控、自动模型评测平台或批量修改历史Skill。

[维护架构审查专项](sprints/2026-10-29-maintenance-architecture-review.md)及后续强制门禁/意图激活已完成，依赖已解除。已复核新接口和原缺口，后续仅补未覆盖能力，不重建平行维护/审批链。入口为[恢复交接](handoffs/2026-10-29-skill-boundary-confirmation-next.md)，早前证据见[只读审查](testing/2026-10-29-skill-boundary-confirmation-audit.md)。

## 训练营产品定义与工程化盘点

已确认进入[业务产品定义专项](sprints/2026-12-15-product-design.md)。下方保留盘点时的设计依据。以[需求与验收](specs/2026-12-15-product-design-spec.md)、[计划](plans/2026-12-15-product-design-plan.md)和[验证记录](testing/2026-12-15-product-design.md)为当前事实源。

- 目标是让只会描述业务的用户看懂并核对自己的工作方法、首版范围、验收标准及对应的交付证据。
- 对照[现有产品定位](PRODUCT.md#用户需求流程)与[盘点记录](logs/daily/2026-12-15.md#训练营产品定义与工程化盘点)，先评估需求画布、故事拆分、版本取舍、验收与后续回归的衔接。保留现有产物判断、隔离预览和维护路径。
- 已确认的方向是同时接住需求已清楚、目标明确但做法模糊、只有业务痛点三种情况。同一位用户在不同任务上都可能处于其中任一种情况。

### 三种起点的引导草案

先盘点可用能力，结合本轮对话和已提供材料判断还缺什么。用户无需选模式、填空表或重复讲过的事实。

| 用户带来的信息 | 建议如何接手 | 可观察的验收结果 |
|---|---|---|
| 已有完整做法、样例、画布或旧 Skill | 复用已有事实，检查矛盾和遗漏 | 资料齐全时直接给审阅稿。出现冲突时只问影响结论的问题。 |
| 知道想要什么结果，说不清做法 | 从成品倒推必要输入、判断依据、步骤与合格标准 | 能区分“依据什么判断”和“先后怎么做”，并把每个独立业务结果连到验收样例。 |
| 只知道哪件事反复出错或耗时 | 从最近一次实际工作找出卡点，对比做得好和被打回的样例，提炼可复用方法 | 能说清值得解决的最小任务。一次性需求或已有能力足够时，给出更省事的做法并停止建包。 |

建议每次只追问一个关键缺口。途中拿到完整材料就跳过已解决的问题。用户难以举例时提供明确标注为建议的对照例，不能替用户认定业务规则。引导深度随信息量变化，工程投入由风险、复杂度和维护需求决定。

### 需求分析与工作流拆分提示词草案

目标是让三种起点的用户都能通过一次业务讨论，看见这件事值得做什么、哪些环节应当独立、各自怎么做、怎样验收。用户只需说业务。以下保留创建和扩展流程在需求发现阶段的建议。

**先看完整工作，再决定做几个 Skill。** 先查现有 Skill、脚本、工具和项目规则。根据材料还原最近一次任务，问清谁拿最终成果做什么决定。沿用已有对话和样例，一次只问一个能改变方案的问题。

1. **判断是否值得封装。** 高频重复、规矩反复重讲、容易漏项或返工，三条命中两条是优先考虑信号。结合团队复用、是否需要 AI 判断和触发边界比较方案。一次性代办、规则即可解决或现有工具足够时给出相应做法，停止不必要的建包。
2. **按业务成果画流程。** 用「原材料 → 加工与判断 → 交付物 → 谁接着用」还原工作。简单任务一句带过，复杂任务画出主线、分支与人工停顿点。区分业务步骤、可单独使用的能力和纯计算。已有成品能从中途开始时，标出入口。
3. **逐个环节判断边界。** 按下表找证据，命中任意两条就建议独立。已有合适能力优先复用，其他选择包括扩展、新建或延期。未达两条的通常留在内部，长流程可在同一个 Skill 内分阶段，纯计算交给脚本。证据不足时询问最有区分度的一件事实。解释拆与不拆的理由，用户无需打分或选择架构。
4. **对需要判断的环节提炼方法。** 从用户经验、现有规范、好坏样例和退回原因里找依据。没有成熟方法时，提出简短的候选做法，用一正一反两个例子演示判断差异，请用户纠正。区分已有规则、建议和待核实事实，不把建议写成企业标准。把核实后的方法写成「看到什么证据 → 如何判断 → 怎样处理 → 何时停下」。若讨论中发现新的可独立交付成果，回看拆分决定。
5. **收束到首版。** 单个 Skill 给一张艾笑八格需求画布。多个 Skill 先给一张工作流图和分工表，再为本轮新建或实质变更的每个专职 Skill 整理八格，复用项只核对接口与证据。共用事实只说一次。格 4 写判断依据，格 5 写先后步骤，格 7 写肉眼可核对的结果，格 8 写缺料、冲突和越权停止点。总控只说明调度、交接、确认和恢复，避免复制专职规则。
6. **先定规格和测试。** 用 1–3 条核心用户故事说明谁在什么场景要拿到什么结果。把每项需求连到负责的环节、成品、验收例和版本。明确本轮必交、以后再做、职责之外。用正常、缺料或越界、不应触发三类例子摘要展示，按风险扩充。先审阅画布、拆分理由、故事、首版范围和验收，再生成候选。

#### 独立建包的四条标尺

| 标尺 | 从业务里找什么证据 |
|---|---|
| 独立有产出 | 单独叫它做这一环，产物能直接交给人用吗？ |
| 跨场景复用 | 在别的业务中也会反复用到这一能力吗？ |
| 独立升级节奏 | 规则、模板或工具会经常单独更换吗？ |
| 单次可控好验收 | 单独给一份输入，是否更容易调稳、定位问题和判定合格？ |

#### 多个 Skill 的交接与验证

- 先画图，再让各专职 Skill 单独跑通并产出有价值的文件，最后接入轻量总控。首版优先串通最有用的两三步。逐步列出谁读取哪个成品、最低内容要求、失败停止点及恢复位置。允许复用、拆旧或新建。未经授权不覆盖旧版。
- 在获准的隔离环境中用可用样本验证每个专职 Skill。缺真实试用或材料时标明待验证，不能宣称串通。教学示例总控可控制在 40 行以内，只管顺序、分支、文件、停顿与续跑。允许单步直调，默认在关键结果处停顿，明确要求连续执行时仅略过可选停顿。发送、发布、覆盖等动作仍按各自授权执行。
- 第二次审阅展示全部实际写入项与不改动项。每个变更沿用各自已预览的计划，逐项核对是否漂移并验证。中途失败要明确已写、未写和恢复点。禁止把多个独立写入描述为自动整体回滚。分开报告内容检查、脚本自测、单项真实试用、端到端运行和新会话续跑。

#### 建议用以下情景验收

| 场景 | 预期可见结果 |
|---|---|
| 只有痛点，常忘客户跟进 | 先问最近一次漏跟进发生在哪一步。若需要的是到期提醒，先看日历或任务工具，无需先建纪要 Skill。 |
| 只交一张客户跟进单，纪要不单用，提取事实只服务此单 | 推荐一个 Skill，把提取事实、判断承诺、整理动作作为内部步骤。 |
| 纪要另供团队存档，跟进单可以直接由已有纪要生成，二者分别验收 | 推荐两个专职能力。原始记录 → 会议纪要文件 → 核对 → 跟进单文件。已有纪要能力时只复用，现成合格纪要可从第二步开始。 |
| 不知道怎样判定客户承诺 | 提出备选规则，对比「回头看看」和「周五前我发合同」，待核对后再采用。缺时间不编造日期。 |
| 有完整写稿流程，标题跨平台复用，校对仅服务当前稿 | 单独起标题能交付且能复用，建议独立。顺手校对留在写稿步骤。已有资料无需重问。 |
| 纪要缺失、冲突或错误，或第二步失败 | 不臆造交接内容。显示哪步失败，保留有效成品。新会话仅凭校验合格的纪要即可续跑，重试不重复生成前序文件或触发外部动作。 |

[返回文档入口](README.md)

## 课堂试跑后的入口与目录问题

依据[实际模拟记录](testing/2026-12-15-classroom-e2e.md)，以下三项待另行评估。维持单一产品入口，不能靠降低写入权限要求来解决。

1. **自然语言建包可能绕过业务审阅。** 对照同一个完整业务需求，直接说“做成一个 Skill”时出现直接生成文件且没有观测到本产品入口读取。点名产品时进入两次确认。后续用多种表达和多个宿主对照，区分选择器、提示上下文与已激活后的流程。验收应检查是否真实读入入口及确认前文件是否保持不变。
2. **预览需更早暴露目录限制。** 临时项目的受保护目录可读，但被测客户端不能写。后续在展示预览时说明宿主写入限制及可行位置。保持原审批与拒绝覆盖，换位置重新预览。不能把普通目录创建成功表述成已被宿主自动发现。
3. **区分草稿区和正式区。** 复跑时一轮业务稿确认后，没有在测试工作区找到可核验的单文件预览。正式区保持未写入。指定独立草稿目录后七轮复测通过。应核对实际候选和预览引用，缺证据时停止，不把对话中的文件说明视为可以直接写入的计划。
