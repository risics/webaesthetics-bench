# 技术规范文档

## 组件清单

### shadcn/ui 组件
- Button - CTA按钮
- Card - 项目卡片、服务卡片
- Input - 表单输入
- Textarea - 文本域
- Select - 下拉选择
- Accordion - FAQ折叠面板
- Form - 表单处理
- Label - 表单标签
- Progress - 表单进度

### 自定义组件
- AnimatedSection - 滚动触发动画容器
- ParallaxImage - 视差图片组件
- HorizontalScroll - 横向滚动画廊
- StepForm - 多步骤表单
- Counter - 数字计数动画
- ScrollIndicator - 滚动指示器

## 动画实现计划

| 动画 | 库 | 实现方式 | 复杂度 |
|-----|-----|---------|-------|
| 页面加载序列 | GSAP | Timeline with stagger | 高 |
| Hero文字逐字动画 | GSAP | SplitText + stagger | 高 |
| 背景视差 | GSAP ScrollTrigger | scrub parallax | 中 |
| 元素进入动画 | GSAP ScrollTrigger | fromTo animations | 中 |
| 横向滚动画廊 | GSAP ScrollTrigger | horizontal scroll | 高 |
| 数字计数动画 | GSAP | animate number values | 中 |
| 按钮hover填充 | CSS | ::before pseudo element | 低 |
| FAQ展开/收起 | GSAP | height auto animation | 中 |
| 表单步骤切换 | GSAP | fade + slide transition | 中 |
| 卡片hover缩放 | CSS | transform scale | 低 |

## 项目文件结构

```
output/
├── design.md          # 设计文档
├── tech-spec.md       # 技术规范
├── index.html         # 主HTML文件 (内联所有CSS/JS)
```

## 依赖

### CDN资源
- Tailwind CSS v4: `https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4`
- GSAP + ScrollTrigger: `https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js`
- Lucide Icons: `https://unpkg.com/lucide@latest`
- Google Fonts: Playfair Display, Inter

### 中文字体
- 使用系统字体栈，优先使用思源黑体/宋体

## 实现优先级

1. **高优先级**
   - Hero区域与加载动画
   - 导航栏与平滑滚动
   - 品牌故事与计数动画
   - 响应式基础布局

2. **中优先级**
   - 精选项目横向画廊
   - 联系表单多步骤
   - FAQ手风琴

3. **低优先级**
   - 服务卡片hover效果
   - 页脚细节动画
   - 性能优化微调

## 技术要求

- 所有CSS和JavaScript内联在index.html中
- 不使用外部构建工具
- 使用CDN引入依赖
- 支持现代浏览器 (Chrome, Firefox, Safari, Edge)
- 实现prefers-reduced-motion支持
