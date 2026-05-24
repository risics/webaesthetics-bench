# 金融科技产品营销落地页设计文档

## Part 1: 视觉设计系统

### 色彩系统

| 变量名 | 色值 | 用途 |
|--------|------|------|
| `--black` | #000 | 主要文字、标题、按钮、强调元素 |
| `--white` | #fff | 背景、反色文字 |
| `--neutral-lightest` | #eee | 边框、分隔线、微妙背景 |
| `--neutral-lighter` | #ccc | 次要边框 |
| `--neutral-light` | #aaa | 微妙元素 |
| `--neutral` | #666 | 次要文字 |
| `--neutral-dark` | #444 | 深色次要元素 |
| `--neutral-darker` | #222 | 深灰强调 |
| `--neutral-darkest` | #111 | 接近黑色 |

### 字体系统

**字体家族**
- **主字体**: `Outfit, sans-serif` - 现代几何无衬线，高可读性
- **中文适配**: 使用系统默认中文字体栈，确保最佳显示效果

**字号层级**

| 层级 | 字号 | 字重 | 行高 | 用途 |
|------|------|------|------|------|
| Hero Display | 3.5rem | 500 | 1.1 | 主标题 |
| H1 | 3rem | 500 | 1.15 | 章节大标题 |
| H2 | 2.5rem | 500 | 1.2 | 章节标题 |
| H3 | 2rem | 500 | 1.2 | 子章节标题 |
| H4 | 1.5rem | 500 | 1.3 | 卡片标题 |
| H5 | 1.25rem | 500 | 1.4 | 小标题 |
| Body | 1rem | 400 | 1.6 | 正文 |
| Large Text | 1.125rem | 300 | 1.6 | 强调正文 |
| Small Text | 0.875rem | 400 | 1.5 | 标签、说明 |

### 间距系统

| 名称 | 值 | 用途 |
|------|-----|------|
| tiny | 0.125rem | 微间距 |
| xxsmall | 0.25rem | 紧凑间距 |
| xsmall | 0.5rem | 紧凑内边距 |
| small | 1rem | 默认内边距 |
| medium | 2rem | 组件间距 |
| large | 3rem | 章节间距 |
| xlarge | 4rem | 大章节间距 |
| xxlarge | 5rem | 主要章节分隔 |
| huge | 6rem | 章节内边距 |

### 通用组件样式

**按钮**
```
主按钮:
- 边框: 1px solid #eee
- 内边距: 0.75rem 1.5rem
- 背景: transparent → #000 (hover)
- 颜色: #000 → #fff (hover)
- 圆角: 0 (直角)
- 过渡: 0.2s all

次要按钮:
- 背景: #000
- 颜色: #fff
- 内边距: 0.75rem 1.5rem
```

**卡片**
```
- 边框: 1px solid #eee
- 圆角: 0 (直角)
- 内边距: 2rem
- 背景: #fff
```

**表单输入**
```
- 最小高度: 2.75rem
- 背景: transparent
- 边框: 1px solid #eee (bottom only)
- 内边距: 0.5rem 0
- 聚焦: border-color → #000
- 过渡: 0.2s all
```

---

## Part 2: 全局动画与交互

### 页面加载动画

**标题逐行显示**
- 持续时间: 1200ms
- 缓动函数: cubic-bezier(0.190, 1, 0.220, 1) (outExpo)
- 变换: translateY(100%) → translateY(0)
- 每行延迟: 150ms

**内容淡入上移**
- 持续时间: 800ms
- 缓动函数: ease-out
- 变换: translateY(30px) + opacity: 0 → translateY(0) + opacity: 1
- 延迟: 600ms

### 滚动触发动画

**通用滚动显示**
- 触发: 元素进入视口 (threshold: 0.1)
- 持续时间: 800ms
- 缓动函数: cubic-bezier(0.190, 1, 0.220, 1)
- 变换: translateY(40px) + opacity: 0 → translateY(0) + opacity: 1
- 错开延迟: 100ms

**分隔线展开**
- 持续时间: 1200ms
- 缓动函数: outExpo
- 宽度: 0% → 100%
- 延迟: 元素可见时触发

### 通用悬停效果

**链接悬停**
- 持续时间: 200ms
- 效果: opacity 0.6

**按钮悬停**
- 持续时间: 200ms
- 背景色/文字色交换

**卡片悬停**
- 持续时间: 300ms
- 轻微上移 translateY(-4px)
- 阴影增强

### 性能优化

- 使用 `will-change: transform, opacity` 于动画元素
- 仅使用 transform 和 opacity 属性
- 支持 `prefers-reduced-motion` 媒体查询

---

## Part 3: 内容章节

### Section: Navigation 导航栏

**布局与样式:**
- 固定顶部，全宽
- 高度: 4.5rem
- 背景: 透明 → #fff (滚动后)
- 边框底部: 1px solid #eee (滚动后)
- Logo 左侧，导航右侧
- 移动端: 汉堡菜单

**交互:**
- 滚动时背景变化: 200ms ease
- 导航链接悬停: opacity 0.6
- 移动端菜单: 全屏覆盖，600ms outExpo

**内容:**
- Logo: "FinCore" 或品牌名
- 导航项: 产品特性、基础设施、投资者、联系我们
- CTA按钮: 立即开户

---

### Section: Hero 主视觉区

**布局与样式:**
- 全视口高度 (100vh - 导航栏高度)
- 垂直居中布局
- 左侧大标题，右侧装饰性元素/图表
- 背景: 纯白色，微妙网格纹理

**交互:**
- 标题逐行显示动画
  - 每行延迟 150ms
  - 持续时间: 1200ms
  - 缓动: outExpo
- 副标题淡入
  - 延迟: 600ms
  - 持续时间: 800ms
- CTA按钮微光效果

**内容:**
- 标题: "下一代金融科技基础设施"
- 副标题: "为机构投资者与交易所打造的安全、高性能数字资产交易解决方案"
- 主CTA: "预约演示" (黑色填充按钮)
- 次要CTA: "了解更多" (边框按钮)
- 信任指标: "已获得 200+ 机构客户信赖"

**图片:**
- **Source type**: generate
- **Prompt**: Abstract geometric illustration of financial technology concept, floating 3D cubes and lines forming a network structure, minimal black and white color scheme with subtle gray gradients, clean vector style, modern tech aesthetic, white background, professional fintech visualization

---

### Section: Features 产品特性

**布局与样式:**
- 三列网格布局 (桌面端)
- 单列堆叠 (移动端)
- 每个特性卡片: 2rem 内边距
- 图标 + 标题 + 描述的垂直结构

**交互:**
- 滚动进入时卡片错开显示
  - 延迟间隔: 150ms
  - 持续时间: 800ms
  - 缓动: outExpo
- 卡片悬停:
  - translateY(-4px)
  - 阴影增强
  - 持续时间: 300ms

**内容:**

特性1:
- 图标: Shield (安全防护)
- 标题: "银行级安全防护"
- 描述: "采用多层加密、冷钱包存储与实时风控系统，确保您的数字资产安全无忧。通过 SOC 2 Type II 认证。"

特性2:
- 图标: Zap (高速性能)
- 标题: "微秒级交易执行"
- 描述: "自主研发的高性能撮合引擎，支持每秒百万级订单处理，延迟低于 100 微秒。"

特性3:
- 图标: Globe (全球覆盖)
- 标题: "全球化合规布局"
- 描述: "覆盖全球主要金融中心，持有多个国家/地区的金融牌照，支持多币种与本地支付。"

特性4:
- 图标: BarChart (数据分析)
- 标题: "智能数据分析"
- 描述: "实时市场数据、深度分析与风险管理工具，助您做出明智的投资决策。"

特性5:
- 图标: Layers (基础设施)
- 标题: "模块化基础设施"
- 描述: "灵活可扩展的 API 与 SDK，支持快速集成与定制化开发，满足多样化业务需求。"

特性6:
- 图标: Clock (全天候支持)
- 标题: "7×24 小时支持"
- 描述: "专业的客户成功团队全天候在线，为您提供技术支持与业务咨询服务。"

---

### Section: Infrastructure 交易所基础设施

**布局与样式:**
- 左右分栏布局 (6:6)
- 左侧: 文字说明 + 统计数据
- 右侧: 架构示意图
- 背景: 浅灰 #f5f5f5

**交互:**
- 文字内容淡入上移
  - 持续时间: 800ms
  - 延迟: 100ms 错开
- 统计数据计数动画
  - 持续时间: 2000ms
  - 缓动: outExpo
- 架构图逐步绘制效果
  - 持续时间: 1500ms

**内容:**

标题: "高性能交易引擎"
描述: "我们的核心撮合引擎采用分布式架构设计，具备超低延迟、高吞吐量和 99.99% 可用性保障，为全球顶级交易所提供底层技术支持。"

统计数据:
- "10M+" 日均交易量
- "99.99%" 系统可用性
- "<100μs" 平均延迟
- "200+" 全球节点

架构亮点:
- 分布式撮合引擎
- 多层安全架构
- 智能路由系统
- 实时风控监控

**图片:**
- **Source type**: generate
- **Prompt**: Technical architecture diagram illustration, layered system structure showing trading engine components, clean minimal design, black lines on white background, geometric shapes representing servers and connections, modern fintech infographic style, professional and clean

---

### Section: Trust 投资者信任背书

**布局与样式:**
- 标题居中
- Logo 墙: 多列网格展示
- 客户评价: 单列卡片轮播或网格
- 背景: 白色

**交互:**
- Logo 滚动进入时淡入
  - 持续时间: 600ms
  - 错开延迟: 50ms
- 评价卡片悬停:
  - 轻微放大 1.02
  - 阴影增强
  - 持续时间: 300ms

**内容:**

标题: "获得全球顶级投资者信赖"
副标题: "众多知名机构投资者与交易所选择我们的解决方案"

投资者/合作伙伴 Logo 列表:
- Sequoia Capital (红杉资本)
- Tiger Global (老虎环球)
- SoftBank Vision Fund (软银愿景基金)
- Andreessen Horowitz
- Coinbase Ventures
- Pantera Capital

客户评价1:
- 公司: GlobalX Exchange
- 职位: CTO
- 姓名: Michael Chen
- 内容: "FinCore 的高性能撮合引擎帮助我们将交易延迟降低了 80%，显著提升了用户体验和市场竞争力。"
- 头像: 专业商务人士

客户评价2:
- 公司: Digital Asset Fund
- 职位: 投资总监
- 姓名: Sarah Williams
- 内容: "他们的安全架构与合规解决方案让我们能够专注于投资策略，无需担心底层技术风险。"
- 头像: 专业商务女性

客户评价3:
- 公司: AsiaBlock Trading
- 职位: CEO
- 姓名: David Park
- 内容: "全球化部署与本地合规支持帮助我们快速进入新市场，是值得信赖的长期合作伙伴。"
- 头像: 专业商务人士

**图片:**
- **Source type**: generate
- **Prompt**: Professional headshot portrait of a confident Asian male business executive in his 40s, wearing a dark suit, neutral gray background, corporate photography style, clean and professional, soft lighting
- **Source type**: generate
- **Prompt**: Professional headshot portrait of a confident Caucasian female business executive in her 30s, wearing professional attire, neutral gray background, corporate photography style, clean and professional, soft lighting
- **Source type**: generate
- **Prompt**: Professional headshot portrait of a confident Asian male CEO in his 50s, wearing formal business suit, neutral gray background, corporate photography style, authoritative and professional, soft lighting

---

### Section: CTA 转化引导

**布局与样式:**
- 全宽背景: 黑色 #000
- 文字: 白色 #fff
- 内容居中
- 大型标题 + 描述 + 双按钮
- 上下大内边距 (6rem)

**交互:**
- 滚动进入时内容淡入上移
  - 持续时间: 800ms
- 按钮悬停:
  - 主按钮: 背景变白，文字变黑
  - 次要按钮: 边框变白，背景半透明
- 背景微妙动态渐变 (可选)

**内容:**
- 标题: "准备好升级您的交易基础设施？"
- 描述: "立即联系我们的专家团队，获取定制化解决方案演示"
- 主CTA: "预约演示" (白色填充)
- 次要CTA: "查看 API 文档" (边框)

---

### Section: Contact 联系入口

**布局与样式:**
- 两栏布局 (5:7)
- 左侧: 联系信息 + 社交媒体
- 右侧: 联系表单
- 背景: 白色

**交互:**
- 表单输入聚焦:
  - 边框颜色: #eee → #000
  - 标签上移动画
  - 持续时间: 200ms
- 提交按钮:
  - 悬停背景反转
  - 点击涟漪效果
- 表单验证:
  - 实时验证反馈
  - 错误状态红色提示

**内容:**

左侧信息:
- 标题: "联系我们"
- 描述: "无论您有任何问题或需求，我们的团队随时准备为您提供帮助。"

联系信息:
- 邮箱: contact@fincore.com
- 电话: +86 400-888-8888
- 地址: 上海市浦东新区陆家嘴金融中心

社交媒体:
- LinkedIn
- Twitter
- GitHub
- WeChat

右侧表单:
- 姓名 (必填)
- 公司名称
- 邮箱 (必填)
- 电话
- 留言内容 (多行文本)
- 提交按钮: "发送消息"

---

### Section: Footer 页脚

**布局与样式:**
- 背景: #000 (黑色)
- 文字: #fff (白色)
- 多列布局
- 底部版权栏带分隔线

**交互:**
- 链接悬停: opacity 0.6
- 社交图标悬停: scale(1.1)
- 持续时间: 200ms

**内容:**

Logo + 简介:
- FinCore
- "为数字资产时代提供安全、高效的基础设施解决方案"

链接列1 - 产品:
- 交易引擎
- 钱包服务
- API 接口
- 合规方案

链接列2 - 公司:
- 关于我们
- 新闻动态
- 加入我们
- 联系我们

链接列3 - 资源:
- 开发者文档
- API 参考
- 服务状态
- 帮助中心

底部:
- 版权: © 2024 FinCore. All rights reserved.
- 法律链接: 隐私政策 | 服务条款 | Cookie 设置
