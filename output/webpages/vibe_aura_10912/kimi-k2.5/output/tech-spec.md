# BerryPay 技术规格文档

## 组件清单

### shadcn/ui 组件
- Button - 主按钮样式
- Card - 特性卡片、定价卡片
- Badge - 标签展示
- Tabs - 定价月付/年付切换

### 第三方依赖
- lucide-react - 图标库
- 无需其他外部依赖

### 自定义组件
- AnimatedButton - 带文字滑动效果的按钮
- FeatureCard - 带悬停动画的特性卡片
- LogoMarquee - 无限滚动 Logo 组件
- PricingCard - 定价方案卡片
- CodeBlock - 代码展示组件

## 动画实现表

| 动画 | 库 | 实现方式 | 复杂度 |
|------|-----|----------|--------|
| 按钮文字滑动 | CSS | overflow hidden + translateY | 低 |
| 卡片缩放入场 | CSS + Intersection Observer | transform scale | 中 |
| 无限滚动 Logo | CSS animation | translateX keyframes | 低 |
| FAQ 手风琴 | CSS transition | max-height transition | 低 |
| 滚动触发淡入 | CSS + Intersection Observer | opacity + translateY | 中 |
| 定价切换 | React state + CSS | 条件渲染 | 低 |
| 卡片悬停上移 | CSS transition | transform translateY | 低 |

## 项目结构

```
index.html
├── 内联 CSS (Tailwind CDN + 自定义样式)
├── 内联 JavaScript (React + 组件逻辑)
└── 所有组件和页面内容
```

## 技术约束

- 单文件实现 (index.html)
- 使用 CDN 加载 React、ReactDOM、Babel
- 使用 Tailwind CSS CDN
- 所有样式内联，无外部 CSS 文件
- 所有脚本内联，无外部 JS 文件
