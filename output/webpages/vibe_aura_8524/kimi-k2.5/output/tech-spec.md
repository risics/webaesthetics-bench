# 智聊云 AI ChatBot SaaS 平台 - 技术规范

## 技术栈

由于是单文件HTML要求，我们将使用：
- **HTML5** - 语义化结构
- **Tailwind CSS v4** - CDN引入 (https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4)
- **Lucide Icons** - CDN引入 (https://unpkg.com/lucide@latest)
- **Clash Display Font** - CDN引入 (https://api.fontshare.com)
- **Inter Font** - Google Fonts CDN
- **原生JavaScript** - 交互逻辑 (FAQ展开收起、平滑滚动)

## 组件清单

### shadcn/ui 组件
由于使用单文件HTML，不使用shadcn/ui组件库。

### 自定义组件
| 组件名 | 用途 | 复杂度 |
|--------|------|--------|
| Header | 导航栏 | 中等 |
| Hero | 首屏展示 | 中等 |
| LogoWall | 客户Logo展示 | 低 |
| Features | 功能卡片网格 | 中等 |
| Pricing | 定价卡片 | 中等 |
| FAQ | 手风琴问答 | 中等 |
| CTA | 行动召唤区 | 低 |
| Footer | 页脚 | 中等 |

## 动画实现方案

| 动画 | 库 | 实现方式 | 复杂度 |
|------|------|----------|--------|
| 导航链接悬停 | CSS | transition: color 0.3s | 低 |
| 按钮悬停 | CSS | transition: all 0.3s | 低 |
| 卡片悬停上移 | CSS | transform + transition | 低 |
| 卡片边框高亮 | CSS | border-color transition | 低 |
| FAQ展开收起 | JS + CSS | height animation | 中等 |
| 平滑滚动 | CSS | scroll-behavior: smooth | 低 |
| 移动端菜单 | JS | classList toggle | 中等 |

## 项目结构

```
/workspace/output/
└── index.html          # 单一HTML文件，包含所有CSS和JS
```

## 依赖引入 (CDN)

```html
<!-- Tailwind CSS v4 -->
<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>

<!-- Lucide Icons -->
<script src="https://unpkg.com/lucide@latest"></script>

<!-- Google Fonts - Inter -->
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">

<!-- Fontshare - Clash Display -->
<link href="https://api.fontshare.com/v2/css?f[]=clash-display@200,300,400,500,600,700&display=swap" rel="stylesheet">
```

## CSS变量定义

```css
:root {
  --black: #000000;
  --white: #ffffff;
  --accent-orange: #dc5f00;
  --dark-bg: #1e1e1e;
  --border-color: #292929;
  --grey-text: #939393;
}
```

## 响应式断点

- Desktop: 1440px+
- Tablet: 768px - 1439px
- Mobile: < 768px

## 性能优化

- 使用CSS动画而非JS动画
- 图片使用CDN或SVG图标
- 最小化JavaScript代码
- 使用will-change优化动画性能
