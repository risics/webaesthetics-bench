# Mobile Game Promotion Platform - Landing Page Specification

## 1. Project Overview
- **Project Name**: GameVault - Mobile Game Promotion Platform
- **Type**: Landing page (single HTML file with inline CSS/JS)
- **Core Functionality**: Showcase mobile games, categories, developer studios, and annual promotions
- **Target Users**: Mobile game developers and players

## 2. UI/UX Specification

### Layout Structure
- **Header**: Fixed navigation with logo, nav links, and CTA button (80px height)
- **Hero Section**: Full-width promotional banner (100vh minus header)
- **Game Showcase Grid**: 4-column responsive grid (gap: 24px)
- **Featured Categories**: 3-column card layout
- **Developer Studio**: 2-column showcase layout
- **Annual Banner**: Full-width promotional strip (300px height)
- **Footer**: Multi-column footer with links

### Responsive Breakpoints
- Desktop: 1200px+ (4-column grid)
- Tablet: 768px-1199px (2-column grid)
- Mobile: <768px (1-column stack)

### Visual Design

#### Color Palette
- **Background Primary**: #0a0a0f (deep space black)
- **Background Secondary**: #12121a (card dark)
- **Background Tertiary**: #1a1a2e (elevated surfaces)
- **Accent Primary**: #ff3e6c (neon pink)
- **Accent Secondary**: #00d4ff (electric cyan)
- **Accent Gradient**: linear-gradient(135deg, #ff3e6c, #ff8a00)
- **Text Primary**: #ffffff
- **Text Secondary**: #a0a0b0
- **Text Muted**: #606070

#### Typography
- **Font Family**: 'Inter', sans-serif (Google Fonts CDN)
- **Logo/Brand**: 28px, 700 weight
- **Section Titles**: 42px, 700 weight
- **Card Titles**: 18px, 600 weight
- **Body Text**: 15px, 400 weight
- **Small Text**: 13px, 400 weight

#### Spacing System
- **Section Padding**: 80px vertical, 40px horizontal
- **Card Padding**: 20px
- **Grid Gap**: 24px
- **Border Radius**: 16px (cards), 12px (buttons), 8px (small elements)

#### Visual Effects
- **Card Hover**: translateY(-8px), box-shadow glow with accent color
- **Button Hover**: brightness increase, subtle scale (1.02)
- **Gradient Text**: background-clip text for headings
- **Glassmorphism**: backdrop-filter blur on header
- **Shimmer Effect**: animated highlight on promotional banner

### Components

#### Navigation Bar
- Glassmorphism effect (blur 20px, bg rgba)
- Logo on left
- Nav links: Games, Categories, Developers, Awards
- CTA Button: "Submit Game" with gradient background

#### Hero Section
- Animated gradient background
- Large headline with gradient text
- Subheadline text
- Two CTA buttons (primary gradient, secondary outline)
- Floating game preview cards with animation

#### Game Showcase Grid
- Section title with "View All" link
- 8 game cards in 4x2 grid
- Each card: thumbnail, game title, developer, category badge, rating stars
- Hover effect with glow and lift

#### Featured Category Cards
- 6 category cards (3x2 grid)
- Each card: icon, category name, game count
- Gradient border on hover
- Categories: Action, RPG, Puzzle, Strategy, Casual, Sports

#### Developer Studio Showcase
- Section title with description
- 4 developer cards in 2x2 grid
- Each card: studio logo placeholder, studio name, famous games, follower count
- "Follow" button on each

#### Annual Promotional Banner
- Full-width animated gradient background
- "GameVault Awards 2026" headline
- Countdown timer (static display)
- Prize pool amount
- CTA button to participate

#### Footer
- Multi-column layout
- Logo and tagline
- Link columns: Platform, Resources, Community, Legal
- Social media icons
- Copyright text

## 3. Functionality Specification

### User Interactions
- Smooth scroll to sections on nav click
- Card hover animations with CSS transitions
- Floating animation on hero game previews
- Button click feedback (active state)
- Countdown timer (JavaScript powered)

### Animations
- Hero background: subtle gradient shift animation (15s loop)
- Game cards: hover lift with glow (0.3s ease)
- Floating cards: gentle up/down float animation (3s ease-in-out)
- Category cards: border gradient animation on hover
- Promotional banner: shimmer sweep effect (3s loop)

### JavaScript Features
- Countdown timer (calculates days/hours/minutes to future date)
- Smooth scroll navigation
- Mobile menu toggle

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark gaming theme with neon pink/cyan accents visible
- [ ] Glassmorphism header with blur effect
- [ ] Hero section fills viewport with gradient background
- [ ] Game grid displays 8 game cards in 4-column layout
- [ ] Category cards show all 6 categories
- [ ] Developer cards display studio information
- [ ] Annual banner has animated shimmer effect
- [ ] Footer displays all link columns

### Functional Checkpoints
- [ ] Navigation links scroll to sections smoothly
- [ ] All hover animations work correctly
- [ ] Countdown timer displays calculated time
- [ ] Responsive layout collapses to single column on mobile
- [ ] No external dependencies except Google Fonts CDN

### Technical Checkpoints
- [ ] Single index.html file
- [ ] All CSS inline in <style> tag
- [ ] All JavaScript inline in <script> tag
- [ ] Uses Google Fonts CDN for typography
- [ ] No npm/build tools required