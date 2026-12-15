# Design 阶段

1. 复用[探索](../discover/INSTRUCTIONS.md)的画布、已有工具和拆分判断。直接创建也要补齐探索，已有证据跳过追问。按[需求契约](../../references/authoring-brief.md)、[轻量治理](../../references/mini-governance.md)归并脱敏事实。
2. 按[产品定义](../../references/product-design.md)生成《产品规格与版本计划摘要》。每项用户故事落实到触发与反触发、输入、判断、执行、输出、验收、停止与授权。先定验收测试点，按[边界确认细则](../../references/boundary-confirmation.md)补齐风险用例，再动笔。多环节遵循[工作流拆分](../../references/workflow-design.md)。
3. 第一次确认把画布、用户故事、v1.0 版本计划、暂缓项和测试点合并审阅。能运行 Python 时先用 `scripts/design_review.py` 核对材料。展示业务结果与待核对建议，复用已明确的表达。缺关键证据、未获确认、内容漂移时停在设计，不写任何候选文件。
4. 按[撰写标准](../../references/authoring-standard.md)在隔离区生成完整候选。根入口保持轻薄。按需生成 references、assets、scripts 和测试。复杂任务先定职责、委派和契约，再写长流程。新建走 Native，扩展或重构进入[维护架构审查](../architecture-review/INSTRUCTIONS.md)与原维护引擎。
5. 第二次确认前完成候选检查和预览。列出目标、增改删、保留项、影响、风险和恢复办法。批准后逐目标绑定原计划应用、验证并[自测](../../references/creation-review.md)。只读探索、业务确认和预览均不授予写入、外发、安装或发布权限。
