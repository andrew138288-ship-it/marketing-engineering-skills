# 执行手册
来源：用户提供 Greg Isenberg《How to Become a Marketing Engineer》2027 edition 图片第1–12页。第13–14页缺失；以下为独立改写与工程适配，未核验教材外部统计。

|技能|输入→执行→输出|来源页|
|---|---|---|
|architect|现有工具→映射 Data/Brain/Agents/Channels/Measure→架构与缺口|3|
|brain|授权企业资料→整理 start-here/customers/offers/voice/opinions/failed 六文件→待审批知识库|4|
|data|渠道事件→统一客户与活动标识、去重→数据质量报告|3–4|
|attribution|活动ID、成本、客户、60天利润→按ID汇总→回收率=利润/成本，零成本记空值，缺ID记unknown|4|
|customer-research|销售、工单、评论→逐字证据与来源→需求清单|5|
|positioning|需求与证据→受众、现状、价值、可信理由→定位草稿|5|
|angle-scoring|候选角度→频率、证据、新颖各1–5相乘→排序；无证据阻止发布|5|
|omnichannel|统一brief→按渠道任务适配→素材矩阵与ID|6|
|repurpose|授权录音→先选题再生成→20短视频、10帖子、2轮播、1通讯、3搜索页目标|7|
|hook-testing|同一主题→10种开头、记录基线→比较表现；3倍基线仅作为候选信号|7|
|listening|公开授权来源→提取需求→回复草稿和链接，不自动评论|7|
|search|买家问题→匹配问答、计算器、对比、集成、价格页面→优化清单|8|
|ai-visibility|50问题→每周重复采样四平台→品牌提及、竞品、引用、趋势；缺接口标阻塞|8|
|landing-page|brief→证据、三项异议、单CTA、隐藏活动ID→预览与移动端测试|9|
|free-tool|客户计算需求→三输入一结果、展示公式→原型与测试|9|
|creative|不同受众/购买理由/形式→先静图后视频→差异化素材；禁止虚构见证|10|
|budget-guard|成本、目标、注册、延迟→不足3倍且无注册观察；达到3倍无注册建议暂停；成本超2倍建议暂停；10注册且低于目标申请预算→待审批决策|10|
|outbound|公开商业信号→排除现有客户及退订、验证联系渠道→短邮件草稿与审批|11|
|partners|客户信任对象→顾问/创作者/软件伙伴→合作方案及追踪链接|11|
|lifecycle|注册未设置1天、首次成果、闲置10天、良好成果、取消→对应教程/成果/召回/推荐/反馈草稿→满足停止条件即停止|12|

统一输出字段：project_id, campaign_id, evidence, source_date, audience, angle, proof, offer, channel, metric, baseline, approval, blockers。任何跨项目数据不得混用。预算规则是可配置启发式，不替代统计检验；缺失数据不作零值处理。所有外部操作保留审计记录。
