# 技术规格文档

## 组件清单

### shadcn/ui 组件
- Button - 主按钮、次要按钮、CTA按钮
- Card - 特性卡片、评价卡片
- Input - 表单输入框
- Textarea - 留言输入
- Label - 表单标签

### 自定义组件
- AnimatedSection - 滚动触发动画包装器
- CountUp - 数字计数动画组件
- StaggeredText - 逐行文字显示动画

## 动画实现规划

| 动画 | 库 | 实现方式 | 复杂度 |
|------|-----|---------|-------|
| 页面加载标题动画 | CSS + Intersection Observer | CSS animation with stagger delays | Medium |
| 滚动显示动画 | CSS + Intersection Observer | add class when visible | Low |
| 分隔线展开 | CSS | width transition | Low |
| 按钮悬停 | CSS | background/color transition | Low |
| 卡片悬停上移 | CSS | transform + shadow | Low |
| 导航栏滚动变化 | CSS + JS | class toggle on scroll | Low |
| 数字计数动画 | CSS @property | custom animation | Medium |
| 表单聚焦效果 | CSS | border/label transition | Low |

## 项目文件结构

```
/workspace/output/
├── index.html          # 单一完整文件 (CSS + HTML + JS)
└── (no other files)    # 无外部依赖
```

## 技术约束

- 单一HTML文件
- 内联CSS和JavaScript
- 无npm/构建工具
- 外部CDN: Lucide Icons (via unpkg)
- 字体: Google Fonts (Outfit)

## 响应式断点

- Desktop: > 991px
- Tablet: 768px - 991px
- Mobile: < 768px

## 性能优化

- will-change 用于动画元素
- 仅使用 transform/opacity 动画
- prefers-reduced-motion 支持
- 图片使用 CSS/SVG 替代
