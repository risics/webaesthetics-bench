# Digital Agency Landing Page Specification

## Project Overview
- **Project Name**: Nexus Digital Agency
- **Type**: Single-page landing website
- **Core Functionality**: Showcase agency services, case studies, and client testimonials
- **Target Users**: Potential B2B clients seeking digital transformation services

## UI/UX Specification

### Layout Structure
- **Header**: Fixed navigation bar (60px height)
- **Hero Section**: Full viewport height with animated background
- **Services Section**: 3-column grid cards
- **Case Studies**: Masonry-style gallery grid
- **Testimonials**: Carousel/slider with quotes
- **Footer**: Minimal contact info and social links

### Responsive Breakpoints
- Desktop: > 1200px (full layout)
- Tablet: 768px - 1200px (2-column grids)
- Mobile: < 768px (single column stack)

### Visual Design

#### Color Palette
- Primary: `#0a0a0f` (deep black)
- Secondary: `#1a1a2e` (dark navy)
- Accent: `#e94560` (vibrant coral-red)
- Accent Secondary: `#16c79a` (mint green)
- Background: `#0f0f1a` (near black)
- Text Primary: `#ffffff`
- Text Secondary: `#a0a0b0`
- Card Background: `#16162a`

#### Typography
- Headings: 'Syne', sans-serif (Google Font)
- Body: 'DM Sans', sans-serif (Google Font)
- Hero Title: 72px desktop / 48px mobile
- Section Titles: 48px desktop / 32px mobile
- Body Text: 16px / 14px

#### Spacing System
- Section Padding: 100px vertical
- Card Gap: 30px
- Container Max-width: 1400px

#### Visual Effects
- Gradient overlays on hero
- Subtle floating animation on service icons
- Hover lift effect on cards (translateY -8px, box-shadow increase)
- Gradient border glow on hover for case study cards
- Smooth scroll behavior

### Components

#### Navigation
- Logo on left
- Nav links center with hover underline animation
- CTA button right
- Transparent to solid background on scroll

#### Hero Section
- Large headline with gradient text accent
- Subheadline text
- Two CTA buttons (primary filled, secondary outline)
- Animated geometric shapes in background
- Floating metrics/stats display

#### Service Cards
- Icon container with gradient background
- Service title
- Brief description
- Hover: scale up slightly, border glow

#### Case Study Cards
- Large image thumbnail
- Category tag overlay
- Title and brief description
- Hover: reveal full overlay with "View Project" CTA

#### Testimonial Section
- Large quote icon
- Client quote text (rotating)
- Client avatar, name, company
- Navigation dots for carousel

## Functionality Specification

### User Interactions
- Smooth scroll navigation to sections
- Service cards hover effects
- Case study cards with overlay reveal
- Testimonial carousel auto-play (5s interval) with manual navigation
- Mobile hamburger menu toggle

### Animations
- Hero text fade-in on load (staggered 200ms)
- Scroll-triggered fade-in for sections
- Floating animation on hero decorative elements (8s infinite)
- Card hover transitions (0.3s ease)

## Acceptance Criteria
- [ ] Hero section displays with animated background
- [ ] Navigation smooth scrolls to sections
- [ ] 6 service cards display in responsive grid
- [ ] 6 case study cards with hover effects
- [ ] Testimonial carousel functions with auto-play
- [ ] Fully responsive across all breakpoints
- [ ] All animations smooth (60fps)
- [ ] No external dependencies except Google Fonts CDN
