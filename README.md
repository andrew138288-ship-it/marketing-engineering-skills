# Marketing Engineering Skills

[全部技能包使用说明](docs/USAGE.md) · [Skill package index](skill-packages/README.md)

[English](README.en.md) · [技能入口](skills/marketing-engineering/SKILL.md) · [20 项工作流](skills/marketing-engineering/references/workflows.md) · [适配器协议](skills/marketing-engineering/references/adapters.md)

**v0.6.0 · Python 标准库 · SQLite · 离线演练**

营销团队可以在投入预算前，用这个插件检查一次活动是否具备执行条件。它把客户证据、营销策略、渠道任务和收入记录关联到同一个项目与活动编号，指出哪些任务可以继续、哪些缺少资料、哪些需要人工审批。

例如，广告目标注册成本为 100 美元，已花费 300 美元且没有注册。转化观察期结束后，程序会建议暂停并请求审批。观察期尚未结束时，程序会建议继续观察。两种情况都不会改动广告账户。

## 快速开始

准备带 SQLite 的 Python 3 环境，建议使用 Python 3.11 或更高版本。也可下载仓库 ZIP 并解压，从仓库根目录进入技能目录。示例使用临时数据库和虚构数据，无需密钥。

```bash
git clone https://github.com/andrew138288-ship-it/marketing-engineering-skills.git
cd marketing-engineering-skills/skills/marketing-engineering
python demo.py
python -m unittest discover -s tests -v
```

示例预期出现 `ads approval_required recommend_pause`、`Postiz connector_missing` 和 `ROAS 3.0`。未绑定发布服务时，程序会明确报告缺少连接。示例退出时删除临时数据库。

## 在智能体中使用

支持此插件格式的宿主可从仓库根目录读取 [.codex-plugin/plugin.json](.codex-plugin/plugin.json)。仅支持技能目录时，将整个 [marketing-engineering](skills/marketing-engineering) 目录放到宿主扫描的技能路径，保留相对目录。宿主需要另行提供 Python 执行能力。也可直接按上面的命令独立运行。

> 使用 marketing-engineering 检查活动 spring-01。根据我提供的访谈和广告记录，列出有证据支持的卖点、三个渠道草稿、缺失数据和待审批动作。不要发布或修改预算。

技能文档指导宿主生成内容。Python 程序负责规则判断和记录，八个角色按固定依赖顺序执行，不需要启动八个模型。

## 任务如何流转

| 角色 | 前置条件 | 程序判断 |
|---|---|---|
| Research | 活动输入 | 检查是否提供证据，真实性由人复核 |
| Strategy | 研究就绪 | 检查受众、切入点、依据与方案 |
| Content | 策略就绪 | 标记可准备草稿 |
| Search | 策略就绪 | 检查调用方声明的连接状态 |
| Ads | 内容就绪 | 按观察期、成本、注册量给出建议 |
| Outbound | 策略就绪 | 排除退订、已有客户与未验证联系人 |
| Retention | 策略就绪 | 完成设置或退订时停止提醒 |
| Analytics | 研究就绪 | 计算输入的利润与成本之比 |

## 数据与扩展

- [Brain](skills/marketing-engineering/runtime/brain.py) 保存带来源和版本的知识草稿。批准后才能按关键词检索。事件按项目和事件 ID 去重，按活动与币种汇总。ROAS 为收入除以成本，成本为零时返回空值。缺失收入可能显示为零，解释前请核对事件完整性。
- [Automation](skills/marketing-engineering/runtime/automation.py) 读取批准的知识，运行编排并保存快照。相同请求会重放已有结果。刷新数据需使用新的活动编号，并为该编号准备相应事件。
- [AdapterRegistry](skills/marketing-engineering/runtime/adapters.py) 定义十个读操作或草稿接口，包括 Postiz、Chatwoot、Dub 和 HyperFrames。宿主提供回调。集成演练只使用模拟模式，模拟结果不会自动成为下游证据。
- [输入](skills/marketing-engineering/schemas/input.json)和[输出](skills/marketing-engineering/schemas/output.json)描述单任务数据格式。整场活动的输入示例见 [demo.py](skills/marketing-engineering/demo.py)。

## 测试与限制

五组测试覆盖决策、编排、知识库、适配器与集成演练。原版 58 项本地测试通过，部分 Python 环境会提示测试连接未关闭。测试使用模拟数据，未验证供应商 API。

当前版本适合本地顺序执行。未包含实时平台客户端、定时调度、独立模型或生产身份认证。SQLite 保存请求和结果，宿主需控制文件访问与回调权限。请勿提交客户数据、凭据或数据库。审批标志不能替代身份校验。

## 版本与路线

v0.1 记录营销方法，v0.2 加入决策规则，v0.3 引入角色编排，v0.4 定义适配接口，v0.5 增加知识与事件存储，v0.6 将这些模块接入本地演练。后续方向包括增长分析、异常检测及经授权的渠道联调。

工作流设计参考 Greg Isenberg 的 *How to Become a Marketing Engineer* 部分材料。仓库不含教材原图。第三方服务名称仅用于标识接口。
