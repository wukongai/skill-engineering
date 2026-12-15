# Skill Engineering 文档入口

本目录是产品、架构、版本和交付状态的事实源。聊天记录、临时 TODO 和根 `SKILL.md` 不得替代这里的正式工件。

## 当前版本

业务产品定义专项（已写入工作树，未发布）见[需求与验收](specs/2026-12-15-product-design-spec.md)、[实施计划](plans/2026-12-15-product-design-plan.md)、[专项迭代](sprints/2026-12-15-product-design.md)、[架构决定](adr/0014-product-design.md)和[验证记录](testing/2026-12-15-product-design.md)。写入后的[模拟学员端到端测试](testing/2026-12-15-classroom-e2e.md)分别列出真实客户端路径与受限情形。

- 产品定位：[`PRODUCT.md`](PRODUCT.md)
- 长期原则：[`constitution.md`](constitution.md)
- 当前架构：[`architecture.md`](architecture.md)
- 执行架构与全生命周期流程图：[`guides/skill-engineering-execution-architecture.md`](guides/skill-engineering-execution-architecture.md)
- 版本规则：[`VERSIONING.md`](VERSIONING.md)
- 版权与安装：[`guides/licensing-and-installation.md`](guides/licensing-and-installation.md)
- 功能总表：[`FEATURE-MATRIX.md`](FEATURE-MATRIX.md)
- 发布日志：[`releases/RELEASE-LOG.md`](releases/RELEASE-LOG.md)
- 当前任务：[`TASK.md`](TASK.md)
- 路线图：[`ROADMAP.md`](ROADMAP.md)
- 后续候选：[`BACKLOG.md`](BACKLOG.md)
- 当前任务 Sprint：[`sprints/2026-08-v1.1.1-maintenance-versioning.md`](sprints/2026-08-v1.1.1-maintenance-versioning.md)（2026-08-01 非计划 P2；`1.1.0` 发布收口见 [`sprints/2026-07-v1.1-native-authoring.md`](sprints/2026-07-v1.1-native-authoring.md)，2.0 Phase 1 暂停中：[`sprints/2026-07-v2.0-architecture-guardian.md`](sprints/2026-07-v2.0-architecture-guardian.md)）
- 当前 Handoff：[`handoffs/2026-08-01-v1.1.1-maintenance-versioning-next.md`](handoffs/2026-08-01-v1.1.1-maintenance-versioning-next.md)（v1.1.1 Maintenance Tiers & Versioning；2.0 恢复时回到 [`handoffs/2026-07-16-v2-phase1-next.md`](handoffs/2026-07-16-v2-phase1-next.md)）
- 1.1 验收证据：[`testing/2026-07-29-v1.1-native-authoring-cases.md`](testing/2026-07-29-v1.1-native-authoring-cases.md)
- 1.1 正式发布决策：[`testing/2026-08-01-v1.1-release-decision.md`](testing/2026-08-01-v1.1-release-decision.md)
- 1.1 正式发布验证：[`testing/2026-08-01-v1.1-release-verification.md`](testing/2026-08-01-v1.1-release-verification.md)
- 1.1 发布后完整用户回归：[`testing/2026-08-01-v1.1-post-release-user-regression.md`](testing/2026-08-01-v1.1-post-release-user-regression.md)
- Apache-2.0 收口证据：[`testing/2026-07-18-apache-2.0-license-closeout.md`](testing/2026-07-18-apache-2.0-license-closeout.md)
- V0.1 Spec：[`specs/2026-07-13-v0.1-public-beta-spec.md`](specs/2026-07-13-v0.1-public-beta-spec.md)
- V0.1 Plan：[`plans/2026-07-13-v0.1-public-beta-plan.md`](plans/2026-07-13-v0.1-public-beta-plan.md)
- V1.0 Spec/Plan：[`specs/2026-07-16-v1.0-stable-contract-spec.md`](specs/2026-07-16-v1.0-stable-contract-spec.md) / [`plans/2026-07-16-v1.0-stable-contract-plan.md`](plans/2026-07-16-v1.0-stable-contract-plan.md)
- V1.1 Spec/Plan：[`specs/2026-07-29-v1.1-native-authoring-spec.md`](specs/2026-07-29-v1.1-native-authoring-spec.md) / [`plans/2026-07-29-v1.1-native-authoring-plan.md`](plans/2026-07-29-v1.1-native-authoring-plan.md)
- Universal Mini Governance Spec/Plan：[`specs/2026-10-20-universal-mini-governance-spec.md`](specs/2026-10-20-universal-mini-governance-spec.md) / [`plans/2026-10-20-universal-mini-governance-plan.md`](plans/2026-10-20-universal-mini-governance-plan.md)
- Boundary Contract / Skill TDD / Maintenance Convergence Spec/Plan：[`specs/2026-10-20-boundary-tdd-convergence-spec.md`](specs/2026-10-20-boundary-tdd-convergence-spec.md) / [`plans/2026-10-20-boundary-tdd-convergence-plan.md`](plans/2026-10-20-boundary-tdd-convergence-plan.md)
- Codex 主发布门禁 Spec/Plan：[`specs/2026-07-31-codex-canonical-release-gate-spec.md`](specs/2026-07-31-codex-canonical-release-gate-spec.md) / [`plans/2026-07-31-codex-canonical-release-gate-plan.md`](plans/2026-07-31-codex-canonical-release-gate-plan.md)
- V2.0 Spec/Plan：[`specs/2026-07-16-v2.0-architecture-guardian-spec.md`](specs/2026-07-16-v2.0-architecture-guardian-spec.md) / [`plans/2026-07-16-v2.0-architecture-guardian-plan.md`](plans/2026-07-16-v2.0-architecture-guardian-plan.md)
- Apache-2.0 与署名 Spec/Plan：[`specs/2026-07-18-apache-2.0-attribution-spec.md`](specs/2026-07-18-apache-2.0-attribution-spec.md) / [`plans/2026-07-18-apache-2.0-attribution-plan.md`](plans/2026-07-18-apache-2.0-attribution-plan.md)
- 当前许可证决策：[`adr/0006-apache-2.0-attribution-and-brand-boundary.md`](adr/0006-apache-2.0-attribution-and-brand-boundary.md)（取代历史 ADR 0005；安装器入口见 [`adr/0004-standard-skill-cli-install.md`](adr/0004-standard-skill-cli-install.md)）
- 当前创建链路决策：[`adr/0008-native-authoring-kernel.md`](adr/0008-native-authoring-kernel.md)
- 当前发布宿主决策：[`adr/0009-codex-canonical-release-gate.md`](adr/0009-codex-canonical-release-gate.md)
- V1.1 三方评估：[`testing/2026-07-31-v1.1-three-way-evaluation.md`](testing/2026-07-31-v1.1-three-way-evaluation.md)
- V1.1.1 维护分级与版本管理 Handoff：[`handoffs/2026-08-01-v1.1.1-maintenance-versioning-next.md`](handoffs/2026-08-01-v1.1.1-maintenance-versioning-next.md)

- 本轮维护架构审查：[需求与验收](specs/2026-10-29-maintenance-architecture-review-spec.md) · [实施计划](plans/2026-10-29-maintenance-architecture-review-plan.md) · [专项迭代](sprints/2026-10-29-maintenance-architecture-review.md) · [验证记录](testing/2026-10-29-maintenance-architecture-review.md) · [安装流程实测](testing/2026-10-29-installed-architecture-review-smoke.md) · [内部阶段决策](adr/0010-internal-maintenance-architecture-review.md)。本轮未发布增量，正式版本保持 1.1.0。

当前自然语言激活专项：[需求与验收](specs/2026-10-29-implicit-skill-activation-spec.md) · [实施计划](plans/2026-10-29-implicit-skill-activation-plan.md) · [专项迭代](sprints/2026-10-29-implicit-skill-activation.md) · [验证记录](testing/2026-10-29-implicit-skill-activation.md)。状态：实现、原生宿主与既有安装验证完成；源码已提交并推送独立分支；名称不变，未正式发布。

## 长期记录

当前强制维护审查增量：[需求与验收](specs/2026-10-29-mandatory-architecture-review-spec.md) · [实施计划](plans/2026-10-29-mandatory-architecture-review-plan.md) · [专项迭代](sprints/2026-10-29-mandatory-architecture-review.md) · [验证记录](testing/2026-10-29-mandatory-architecture-review.md) · [默认强制决定](adr/0011-mandatory-maintenance-architecture-review.md)。状态：实现、安装核对与验证完成，源码已提交并推送独立分支，未发布；取代上一轮缺声明仍可写入的兼容策略。

- `adr/`：跨版本架构决策。
- `logs/daily/`：当天事实、验证和未解决问题。
- `testing/`：可复现的端到端验收证据。
- `guides/`：对外工程标准。
- `references/`：模板和机器接口参考。
- `superpowers/`：仓库拆分前形成的历史 spec/plan；保留作为证据，新增工作使用 `docs/specs/` 与 `docs/plans/`。

## 更新规则

1. 功能级改动先更新 Spec 和 Plan。
2. 当前承诺放 `TASK.md` 和当前 Sprint，不把所有想法都塞进版本。
3. 尚未承诺的能力放 `BACKLOG.md`。
4. 跨版本架构取舍写 ADR。
5. 当天过程写 Daily Log；稳定规则升级到正式文档后，Daily Log 不再作为执行入口。
6. 发布前对齐 README、版本、Changelog、Roadmap、Task、Sprint 和测试证据。

## 边界确认与防跑偏任务

[需求与确认要求](specs/2026-10-29-skill-boundary-confirmation-spec.md) · [分阶段规划](plans/2026-10-29-skill-boundary-confirmation-plan.md) · [恢复交接](handoffs/2026-10-29-skill-boundary-confirmation-next.md) · [现状审查证据](testing/2026-10-29-skill-boundary-confirmation-audit.md)。

2026-10-29 前置[维护架构审查专项](sprints/2026-10-29-maintenance-architecture-review.md)及后续已完成，用户已恢复任务。本轮边界确认增量已应用，混合工作区601项测试通过；干净提交候选结果另见[源码交付](testing/2026-10-29-skill-boundary-confirmation.md#源码提交与推送收尾)；真实业务长期效用未验证，没有新增发布承诺。

边界确认实施入口：[专项迭代](sprints/2026-10-29-skill-boundary-confirmation.md)、[兼容决定](adr/0013-confirmed-boundaries-and-behavior-policy.md)、[实现与验证](testing/2026-10-29-skill-boundary-confirmation.md)。用户已确认本轮包含与排除范围，工程交付与OB收尾已完成；[结构化证据](testing/2026-10-29-skill-boundary-confirmation-evidence.json)区分候选文本、有限宿主样例与真实业务效用。

本轮边界确认源码已提交并推送，干净交付目录508项及全部工程门禁通过；[源码范围和远端回执](testing/2026-10-29-skill-boundary-confirmation.md#源码提交与推送收尾)。
