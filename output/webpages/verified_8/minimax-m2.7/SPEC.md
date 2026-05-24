# Personal Website Multi-Page Showcase System

## 1. Project Overview
- **Project Name**: Personal Portfolio
- **Type**: Single-page application with multi-page navigation
- **Core Functionality**: A sleek personal portfolio website with smooth page transitions, bilingual support (EN/中文), and organized sections for personal info and project experiences
- **Target Users**: Developers, designers, and professionals showcasing their portfolio

## 2. UI/UX Specification

### Layout Structure
- **Header**: Fixed top navigation bar with logo, nav links, and language toggle
- **Main Content**: Full-height sections that slide in/out
- **Footer**: Minimal footer with social links
- **Pages/Sections**:
  1. Home (Hero) - Introduction with animated text
  2. About - Personal information
  3. Projects - Project showcase with cards
  4. Contact - Contact form/information

### Responsive Breakpoints
- Mobile: < 768px
- Tablet: 768px - 1024px
- Desktop: > 1024px

### Visual Design

**Color Palette**
- Background: #0a0a0f (deep space black)
- Primary: #00ff88 (neon mint)
- Secondary: #ff3366 (electric rose)
- Accent: #00d4ff (cyan glow)
- Text Primary: #ffffff
- Text Secondary: #8a8a9a
- Card Background: rgba(255, 255, 255, 0.03)
- Border: rgba(255, 255, 255, 0.08)

**Typography**
- Headings: 'Orbitron', sans-serif (futuristic)
- Body: 'Rajdhani', sans-serif
- Code/Accent: 'Fira Code', monospace
- Heading sizes: Hero 4rem, H1 2.5rem, H2 1.8rem, H3 1.3rem
- Body: 1.1rem, Line height 1.7

**Spacing System**
- Base unit: 8px
- Section padding: 80px vertical
- Card padding: 24px
- Gap between cards: 24px

**Visual Effects**
- Glass morphism cards with backdrop-blur
- Gradient borders on hover
- Floating particles background animation
- Smooth page transitions (slide + fade)
- Glow effects on interactive elements
- Subtle noise texture overlay

### Components

**Navigation**
- Horizontal nav on desktop, hamburger menu on mobile
- Active state: neon mint underline with glow
- Hover: scale 1.05 with color shift
- Language toggle: pill-shaped switcher

**Hero Section**
- Large animated name with typing effect
- Rotating subtitle/roles
- Floating geometric shapes
- CTA buttons with gradient borders

**About Section**
- Profile image with glow ring
- Stats grid (years experience, projects, etc.)
- Skills tags with gradient borders
- Timeline for education/experience

**Project Cards**
- Glass morphism design
- Image preview area
- Tech stack tags
- Hover: lift + border glow
- Click: expand modal with details

**Contact Section**
- Social links with icon hover effects
- Email link with copy functionality
- Availability status indicator

## 3. Functionality Specification

### Core Features
1. **SPA Navigation**: Hash-based routing with smooth transitions
2. **Language Switching**: Toggle between EN and 中文, persists in localStorage
3. **Animated Background**: Floating particles/constellation effect
4. **Project Modal**: Click project card to view full details
5. **Typing Effect**: Animated text on hero section
6. **Scroll Animations**: Elements fade/slide in on scroll

### User Interactions
- Click nav links → smooth scroll/transition to section
- Click language toggle → instant UI text change
- Click project card → open modal overlay
- Hover effects on all interactive elements
- Mobile menu toggle

### Data Structure
```javascript
const siteData = {
  en: {
    nav: { home: "Home", about: "About", projects: "Projects", contact: "Contact" },
    hero: { name: "Alex Chen", role: "Creative Developer", subtitle: "Building digital experiences" },
    about: { ... },
    projects: [ { title, description, tech, image } ],
    contact: { ... }
  },
  zh: {
    nav: { home: "首页", about: "关于", projects: "项目", contact: "联系" },
    hero: { name: "陈Alex", role: "创意开发者", subtitle: "构建数字体验" },
    ...
  }
}
```

### Edge Cases
- Handle missing translations gracefully
- Smooth handling of rapid language switching
- Responsive behavior on window resize

## 4. Acceptance Criteria

- [ ] Page loads without errors
- [ ] Navigation smoothly transitions between sections
- [ ] Language toggle switches all UI text instantly
- [ ] Language preference persists on refresh
- [ ] Hero typing animation plays on load
- [ ] Project cards display with proper styling
- [ ] Hover effects work on all interactive elements
- [ ] Mobile menu opens/closes properly
- [ ] Background animation runs smoothly
- [ ] All sections are visible and properly styled
- [ ] No console errors
