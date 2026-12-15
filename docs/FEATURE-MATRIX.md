# Skill Engineering 功能总表

这份表回答“现在能做什么、属于哪个版本、证据在哪里”。`1.1.0` 已于 2026-08-01
正式发布；正式 Tag 的完整新手用户回归已在独立 Codex 项目完成，结论为
`passed_with_limitations`、无阻断问题，范围不扩展到非 Codex 宿主或生产外部集成。

| 能力域 | 功能 | 当前状态 | 目标版本 | 主要入口/证据 |
|---|---|---|---|---|
| Discover / Design | 业务画布、故事、版本、前置用例、单项与串联判断 | 工作树已写入，课堂试跑有限制 | 下一兼容功能版 | [业务示例](../skills/skill-engineering/references/product-design.md) · [验证记录](testing/2026-12-15-product-design.md) |
| Discover | 自查已有 Skill/Script/Plugin/规则 | 已交付 | 1.0 稳定 | `decide`、PRODUCT、Spec |
| Decide | 逐步澄清并判断产物类型 | 已交付 | 1.0 稳定 | `decide`、decision tests |
| Create | 最小架构选择与完整 Skill 候选 | 已交付 | 1.0 稳定 | `create` |
| Create | Preview → 同一计划 Apply → postflight | 已交付 | 1.0 稳定 | build plan、scaffold tests |
| Create | Authoring Brief 契约与原生完整候选生成 | 1.1 Stable | 1.1.0 | authoring-brief、authoring/native-authoring tests |
| Create | 所有 Skill 的 mini Product / mini Spec / mini Plan 前置治理 | Implemented in working tree | Next maintenance window | mini-governance、Universal Mini Governance Spec/Plan、feedback tests |
| Create | Boundary Contract 与创建行为测试矩阵 | Implemented in working tree | Next maintenance window | boundary-contract、Authoring Brief、native-plan、feedback/native authoring tests |
| Create | Content Completion Gate(portable + Agent-native) | 1.1 Stable | 1.1.0 | content_gate.py、content gate tests |
| Create | 创建评审评分、六态状态机、创建后自测入口 | 1.1 Stable | 1.1.0 | creation-review、skill_self_test.py |
| Create | 宿主适配契约(Codex/Claude Code/Hermes/Pi/Kimi CLI) | 1.1 Stable；非 Codex 实测非阻断 | 1.1.0 | host-adapters、Case E fixture |
| Create | 旧 create fallback 的 scaffold_only 降级语义 | 1.1 Stable | 1.1.0 | scaffold_only tests |
| Doctor | 结构、行为风险、安全和治理检查 | 已交付 | 1.0 稳定 | `doctor` / `audit` |
| Doctor | AST 动态执行、shell、source-to-sink | 1.0 Stable | 1.0 稳定 | `SEC108-SEC111`、security tests |
| Doctor | JSON 与 SARIF 2.1.0 报告 | 1.0 Stable | 1.0 稳定 | `--format sarif` |
| Evaluate | baseline/holdout/high-risk/negative-transfer | 已交付 | 1.0 稳定 | `evaluate`、evaluation docs |
| Activation | 创建、维护、检查及上下文模糊意图；反例与澄清 | 本地实现与原生安装复验完成（未发布） | 本轮未发布增量 | [激活需求](specs/2026-10-29-implicit-skill-activation-spec.md)、[验证记录](testing/2026-10-29-implicit-skill-activation.md) |
| Improve | 隔离候选、失败模式、复杂度 diff、维护记录 | 已交付 | 1.0 稳定 | `improve`、verify/undo |
| Improve | 内部架构审查、需求裁决与累计预算/债务 | 本地实现与验证完成（未发布） | 本轮未发布增量 | [维护架构需求](specs/2026-10-29-maintenance-architecture-review-spec.md)、[验证记录](testing/2026-10-29-maintenance-architecture-review.md) |
| Improve | CLI 默认强制架构审查、旧计划写入资格、Active 同门禁 | 本地实现与安装复验完成（未发布） | 本轮未发布增量 | [强制审查需求](specs/2026-10-29-mandatory-architecture-review-spec.md)、[验证记录](testing/2026-10-29-mandatory-architecture-review.md) |
| Improve | hotfix/feature/refactor 维护分流 | P2 任务，尚未实现 | 1.1.1 | 1.1.1 Handoff/Sprint |
| Improve | 当前阻断与结构债务分离、分级回归 | P2 任务，尚未实现 | 1.1.1 | 1.1.1 Handoff/Sprint |
| Improve | 有限修复轮数、完成门与延后债务收敛 | Implemented in working tree | Next maintenance window | maintenance plan/record、convergence fields、maintenance tests |
| Versioning | SemVer 建议、Changelog 与 MaintenanceRecord 闭环 | P2 任务，尚未实现 | 1.1.1 | 1.1.1 Handoff/Sprint |
| Evolve | 脱敏 run、候选、Pareto、Shadow/Canary/Active | 已交付 | 1.0 稳定 | evolution/release plan |
| Release | 预览、审批、验证、回滚证据 | 1.0 Stable | 1.0 稳定 | release plan、release installer |
| Governance | 所有 Skill 的 mini 治理，复杂/商业 Skill 的完整 Product/Architecture/Spec/Plan/ADR/Sprint/Changelog | 已交付（完整门禁待验证） | Cross-version | `references/mini-governance.md`、`docs/` |
| Packaging | wheel、安装 smoke、版本兼容矩阵 | 1.0 Stable | 1.0 稳定 | 1.0 spec/plan、兼容指南、release evidence |
| Contract | 稳定 CLI、JSON、contract schema 与迁移 | 1.0 Stable | 1.0 稳定 | 1.0 spec/plan、公开契约 |
| Blueprint | 组件角色、执行拓扑、治理等级三轴描述 | Schema/模型已交付，inventory 待开发 | 2.0.0 | `blueprint.py`、schema、2.0 spec/plan |
| Architecture Guardian | 依赖、冲突、重复职责、context budget、route collision | 2.0 计划 | 2.0.x | 2.0 spec/plan |
| Semantic Diff | 识别 Skill 修改后的架构语义变化 | 2.0 计划 | 2.0.x | 2.0 spec/plan |
| Migration | 自动生成拆分、迁移、压缩和废弃计划 | 2.0 计划 | 2.0.x | 2.0 spec/plan |
| Portfolio | owner、stale、依赖图、安装兼容 | Backlog | 2.1+ | `docs/BACKLOG.md` |
| Distribution | Registry/Profile/Adapter/多项目分发 | 外部边界 | Agent Skill Hub | architecture boundary |
| Hosted/Enterprise | 云端协作、RBAC、托管评测、SLA | 明确不在当前范围 | 未来商业版本 | PRODUCT/BACKLOG |

## 版本阅读方式

- 想使用当前能力：看 README 和 `v1.1.0` GitHub Release。
- 想依赖稳定契约：看 `1.0.0` Spec/Plan、公开契约和发布证据。
- 想参与当前开发：先看 `1.1.1` Handoff 与 2026-08 Sprint；Spec/Plan 尚待当前任务创建。
- 想恢复 Architecture Guardian：看已暂停的 `2.0.0` Sprint、Spec、Plan 和 ADR。
- 想提议额外能力：先进入 Backlog，不直接扩大当前 Sprint。

## 用户边界确认本地增量

创建/维护当前边界确认、空断言阻断、能力相关类别、核心/portable一致性与原计划绑定，属于本轮本地未发布增量；状态见[专项迭代](sprints/2026-10-29-skill-boundary-confirmation.md)，效果限制见[验证记录](testing/2026-10-29-skill-boundary-confirmation.md)。不将候选文本通过写成真实多轮效用，也不改变正式1.1.0发行物。
