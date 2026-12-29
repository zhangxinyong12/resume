# 张新永

**AI 全栈工程师 · Agent 应用开发（FDE 方向）**

上海 ｜ 13271150671 ｜ 13271150671@wo.cn ｜ [github.com/zhangxinyong12](https://github.com/zhangxinyong12) ｜ [在线主页](https://daydayago.top/)

12 年工作经验 · 4 条 AI 产品线 0→1 · 5 人团队带教

---

## 个人优势

- 12 年开发经验，近 5 年全栈、近 4 年专注 Agent 应用开发，定位：AI 全栈 / FDE。
- 多条产品线独立交付：4 条 AI 产品线（Agent 合规 SaaS、AI 文档翻译、流式多模型对话平台、企业文档 RAG）及 KOL 业财等多个全栈系统从 0 到 1 上线；带过 5 人研发团队。
- 生产级 Agent 工程：主导 SaaS 对话引擎从多层规则壳重构为 tool-calling Agent，流程编排与合规判定落在代码、模型只负责理解与表达——双引擎对照实测（6 个业务剧本 × 5 次）分支判定 30/30 对 3/30；新合规场景从改代码变为改配置接入。
- AI Coding 研发方式：以 Claude Code / Codex 贯通需求、编码、测试全流程，9 个月内并行推进两条 AI 产品线与平台前端迁移；连续进入欧盟合规、文档翻译、达人营销等全新领域完成 0→1 生产交付。

**Agent 工程：** tool-calling、LangGraph 代码编排、Agent 路由与技能（Skills）、会话记忆、结构化输出、RAG、回归评测、Langfuse 可观测、Docker 部署。

**技术栈：** Python（FastAPI）、TypeScript 全栈（Node.js / NestJS）、LangChain / LangGraph、Langfuse / Milvus、MySQL、Docker、阿里云 / Jenkins；前端 React / Vue / Angular / Next.js、Uniapp、Chrome 插件。

---

## 精选作品（可在线验证）

- **财经 RAG 问答系统**——上市公司年报财报问答，在线演示 <https://caijing.daydayago.top>（免登录）。
- **映卷 ReelBook**——输入主题一键生成竖屏短视频成片（LLM 写稿→豆包配音→本地 ASR 字幕→AI 配图→WebCodecs + FFmpeg 渲染），60 秒成片模型成本约 1–2 元；已打包发行并实际起号。源码：<https://github.com/zhangxinyong12/story-forge>
- **AI 自媒体工坊**——海外财经新闻自动生成合规中文资讯短视频（Electron + DeepSeek + DashScope + FFmpeg）。源码：<https://github.com/zhangxinyong12/ai-finance-video>
- **小红书商品笔记 AI 发布系统**——Plasmo 插件采集 + DeepSeek 文案 + 百炼配图 + 本地队列定时发布，三端架构（Umi Max 后台 + NestJS 服务端）。
- **万流汇获客**——抖音智能获客系统，产品页：<https://daydayago.top/wanliuhui/>
- **公众号「daydayago」**——实际运营中，配套自研 Markdown 转微信排版工具。

---

## 工作经历

### 谦楹信息科技（上海）｜ 全栈工程师 ｜ 2026.03 – 至今

负责 SOHUB ESG 合规平台上 EUDR、LingO 两条 AI 产品线的核心交付：对话引擎与 Python Agent 后端、React 应用层、容器化部署。

**EUDR 合规 AI 助手（欧盟毁林法案尽职调查 SaaS）｜ 2026.06 – 2026.12**

Next.js / Python (FastAPI) / tool-calling Agent / LangGraph / SSE / Langfuse / GeoJSON

1. 对话引擎重构：将「正则意图路由 + 槽位状态机 + LLM 复述」多层规则壳重写为单层 tool-calling Agent，10 个工具读写全部事实；范围核对、规模分级、国别风险由规则引擎强制调用，法规日期与阈值不经模型生成。
2. 编排路线实测定稿：同一判定流程做成 LangGraph 代码编排与提示词驱动双引擎对照（6 个业务剧本 × 5 次重复），分支正确率 30/30 对 3/30，代码编排胜出。
3. 会话记忆：facts（最新事实）/ turns（逐轮原文）/ traces（逐字段变更时间线）三层存储，文件原文、模型推断与人工确认三种来源分开标注，重新解析材料保留人工确认结果。
4. Agent 平台化：画布式工作流编排 + 提示词驱动 Agent 卡片，打通 EUR-Lex 法规双语翻译管道，新合规场景从改代码升级为改配置接入。
5. 全栈实现与可观测：SSE 流式对话、PDF/Excel 附件解析、GeoJSON 地块毁林核验报告与 DDS 申报草案自动生成；自托管 Langfuse 全链路 tracing，全量 API 回归评测 + 批量测试脚手架 + 失败聚类。

业绩：引擎重构稳定上线；尽调全流程自动化，DDS 申报草案一键生成；新合规场景配置化接入。

**SOHUB LingO——AI 文档翻译 SaaS ｜ 全栈负责人 ｜ 2026.10 – 2026.12**

PDF/DOCX/PPTX 上传 → 解析切片（OCR/MinerU）→ 四段式 LLM 翻译管线 → 质量闸门 → 双语对照导出，配套术语库、NER 术语确认与 Milvus 向量检索。

1. 四段式翻译管线（qwen-mt/百炼）：MT → 准确性 → 审校修复 → 润色；修辞章节整章共享上下文翻译、超长块按段落边界预切分限流。
2. 翻译质量工程：确定性闸门 + 事实审校独立复核；表格逐格质检（缺号/重号只重译受影响格）、数值保真量级闸门（中文亿/万与英文 billion/million 不一致即标红）、GRI 官方英文标题典 112 条回填。
3. 任务自驱与自愈：上传即自动、重启自动续跑、挂死自动退款，心跳判死 + 原地重试。
4. React 2.0 应用层：pc-vue → React 19 + Vite + antd 6 逐页零差异迁移，块级进度心跳与平滑百分比、术语/审校质检界面、邀请内测审核制。
5. 评测与回归：以宁德时代、国航等上市公司官方双语报告做跨公司回归，确定性指标 + 双序一致盲评，首轮对比官方英文版：数字类问题 2 对 13、中文残留 0、盲评忠实 10 对 1。

业绩：独立交付四段式 LLM 翻译管线与 React 2.0 应用层（前后端完整闭环）；任务自愈机制落地，内测用户生产环境使用。

**SOHUB——ESG 合规 SaaS 平台与 AI 后端服务（多 Agent 应用）｜ 全栈负责人 ｜ 2026.03 – 2026.12**

1. Agent 服务架构：共建 L1 路由 + L2 领域负责人混合架构；风格技能系统（Skills 注册表 + 启动播种、多用户隔离），定位并解决 JSON mode 与 function calling 互斥导致的结构化输出失效。
2. 流式与一致性：SSE 真流式（错误脱敏、断流兜底重试、双层 nginx 缓冲穿透）；会话流水用 SQLite outbox 同事务写入 + event_id 幂等，根治历史缺轮与重复。
3. 主导 React 2.0 迁移：pc-vue → React 19 + Vite + antd 6 逐页零差异迁移方案与落地，统一承接 EUDR/LingO 应用层；全站 i18n。
4. 工程化：Docker 容器化、Jenkins 多环境 + rsync 安全发布、check-i18n 校验卡点，三仓库全自动 CI/CD。

### 薯道电子科技（上海）｜ 资深前端开发工程师 ｜ 2025.08 – 2026.02

达人营销行业，7 个月内独立交付 KOL 业财一体化系统与四平台数据采集工具链，从 0 到 1 上线阿里云。

1. KOL 业财系统（UmiJS + Antd Pro）：独立完成前端架构与全部页面，覆盖达人数据、合同、发票、财务管理全流程；对接飞书登录（扫码/密码）与 KOL 下单。
2. 四平台采集插件（wxt）：覆盖蒲公英、千帆、小红书、抖音，接口请求拦截 + 页面元素注入自动采集，采集—清洗—校验—入库全链路自动化。
3. 页面级 + 按钮级权限、明暗双水印溯源；统一 Layout/Form/Table 规范与接口封装，编写 AI Rule 规则与标准化 MD 开发文档辅助 AI 编码；阿里云效 + OSS 发布部署。

### 上海知定堂科技有限公司 ｜ 全栈工程师 ｜ 2021.09 – 2025.04

带领 5 人前端团队，负责公司全部前端项目的技术选型、架构与交付，搭建 CI/CD 流水线，3 年多交付 10+ 项目。

**AI 对话平台与文档 RAG 知识库（AI 聊天 · AI 文档 RAG · AI 表格）｜ 2023.01 – 2025.04**

Next.js + Umi4 + React + Node.js + Koa + LangChain + Nginx + WebSocket

1. AI 聊天（Next.js）：流式多模型对话，可选模型与对话轮次；EventStream 接收并处理流数据，Node.js + Koa 代理跨域、Nginx 不缓存流数据，React Markdown 定制解决公式异常。
2. AI 文档知识库 RAG（Umi4）：创建机器人、上传解析 + 切片管理、按组织问答（向量库 + 模型接入 + 动态权限 + i18n），支持删除/复制/重问。
3. AI 表格数据分析：对表格数据总结、分析并生成可视化报告或统计结果，Node.js 后台预处理与解析。

业绩：公司最早的 AI 生产项目，持续迭代 2 年多。

其他：基于 wxt 开发蒲公英达人数据采集、千川广告自动化 Chrome 插件（集成 Canvas 与 Puppeteer），运营效率提升 50%+；Next.js 官网重构（App Router + Three.js + GSAP + Prisma）；Next.js 全栈企业视频学习系统（Range 分段加载 + 大文件分片上传流式合并，独立 0→1）；Uniapp 跨端积分商城 + Vue3 管理后台。

### 上海宝尊电子商务有限公司 ｜ 前端开发工程师 ｜ 2018.07 – 2021.06

电商中台方向，主导 OMS4 订单中台（宝尊全渠道订单中枢）iosp/adbo 核心模块前端开发（Angular + Antd + React + DevExpress）。

1. 封装 Steve npm 组件包在公司多条产品线复用，负责维护、培训与推广；DevExpress 表格深度定制（自定义列存储）；hub4 项目 Angular 重构与页面性能优化。
2. 独立开发 NestJS 全栈业务推广问答系统（2019.10–2020.05）：Excel 题库批量解析入库、抢答与实时排行，React + AntD 适配运营管理与员工答题双端。

### 德邦物流股份有限公司 ｜ 前端开发工程师 ｜ 2017.06 – 2018.07

外派至德邦 BI 部门，带领 3–4 人团队将项目由 1.0 迭代至 2.0：无人车送货（Node.js + WebSocket 实时展示车辆位置与箱门状态，结合地图 API 定位与路径规划）；智慧收派（Ionic3 嵌入移动办公 APP，用户等级权限控制与 ECharts 图表）。

### 北京隆盛佳创科技有限公司 ｜ 前端开发工程师 ｜ 2014.06 – 2017.06

负责集团端管理系统前端开发（订单管理、统计分析、分权限信息管理），并用 Node.js 完成接口代理与数据处理脚本。

---

## 教育经历

- **郑州大学** ｜ 本科 · 非全日制 · 计算机科学与技术 ｜ 2021 – 2023
- **河南工业大学** ｜ 大专 · 材料科学 ｜ 2010 – 2014
