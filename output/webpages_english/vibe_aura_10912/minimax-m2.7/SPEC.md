# BerryPay Fintech Landing Page Specification

## 1. Project Overview

**Project Name:** BerryPay Marketing Landing Page
**Type:** Single-page marketing website
**Core Functionality:** A conversion-focused landing page for BerryPay, a fintech payment platform, showcasing product features, developer onboarding, subscription plans, and payment functionality.
**Target Users:** Developers, business owners, and finance teams seeking payment processing solutions.

---

## 2. UI/UX Specification

### Layout Structure

**Page Sections (top to bottom):**
1. **Navigation Bar** - Fixed top, transparent → solid on scroll
2. **Hero Section** - Full viewport height, bold headline with animated gradient
3. **Product Features Showcase** - Card grid layout
4. **Developer Onboarding** - Step-by-step guidance section
5. **Subscription & Payments** - Pricing tiers and payment features
6. **Conversion CTA Section** - Final push before footer
7. **Footer Navigation** - Multi-column links

**Responsive Breakpoints:**
- Desktop: 1200px+
- Tablet: 768px - 1199px
- Mobile: < 768px

### Visual Design

**Color Palette:**
- Primary Dark: `#0D0D1A` (deep navy, main background)
- Secondary Dark: `#1A1A2E` (card backgrounds)
- Accent Purple: `#7B2CBF` (primary accent)
- Accent Pink: `#E91E8C` (secondary accent/gradients)
- Accent Cyan: `#00D4FF` (highlights, glow effects)
- Success Green: `#00E676`
- Text Primary: `#FFFFFF`
- Text Secondary: `#A0A0B0`
- Border: `rgba(255, 255, 255, 0.08)`

**Typography:**
- Headings: `Space Grotesk` (Google Fonts), bold
- Body: `DM Sans` (Google Fonts), regular/medium
- Code/Mono: `JetBrains Mono` (Google Fonts)
- Hero Title: 72px desktop / 40px mobile
- Section Titles: 48px desktop / 32px mobile
- Body Text: 16px-18px
- Small Text: 14px

**Spacing System:**
- Section Padding: 120px vertical (desktop), 60px (mobile)
- Card Padding: 32px
- Grid Gap: 24px
- Border Radius: 16px (cards), 8px (buttons), 4px (small elements)

**Visual Effects:**
- Gradient backgrounds: Purple to Pink for hero and CTA
- Animated glow effects on cards (cyan glow on hover)
- Glass-morphism cards with subtle transparency
- Floating particle animation in hero background
- Smooth scroll behavior
- Button hover: scale(1.05) with glow
- Card hover: translateY(-8px) with enhanced glow

### Components

**Navigation:**
- Logo (left)
- Nav links: Features, Developers, Pricing, Docs (center)
- CTA Buttons: Sign In (ghost), Get Started (gradient)
- Mobile: Hamburger menu with slide-out drawer

**Hero Section:**
- Main headline with gradient text
- Subheadline paragraph
- Two CTA buttons side by side
- Trust badges row (logos)
- Animated background with floating particles

**Feature Cards (6 total):**
- Icon (emoji or SVG)
- Title
- Description
- Hover: cyan glow border, lift effect

**Developer Onboarding:**
- 3-step horizontal timeline (desktop) / vertical (mobile)
- Step number, title, description
- Code snippet example
- "View Documentation" button

**Pricing Cards (3 tiers):**
- Starter (free), Growth, Enterprise
- Feature list with checkmarks
- Price display
- CTA button
- Popular badge on Growth tier

**CTA Section:**
- Large headline
- Gradient background
- Primary CTA button with glow effect

**Footer:**
- 4-column layout (desktop): Brand, Product, Developers, Company
- Social icons
- Legal links
- Copyright

---

## 3. Functionality Specification

### Core Features

**Navigation:**
- Smooth scroll to sections on nav link click
- Fixed navbar with background opacity change on scroll
- Mobile hamburger toggle

**Hero:**
- Animated gradient background
- Floating particle effect (pure CSS/JS)
- Staggered fade-in animation for content

**Feature Cards:**
- Hover effects with glow
- Responsive grid (3 columns desktop, 2 tablet, 1 mobile)

**Developer Steps:**
- Visual timeline connector
- Hover highlight on steps
- Interactive code snippet with syntax highlighting

**Pricing:**
- Toggle for monthly/annual (visual only for this spec)
- Popular tier highlighted
- Hover effects on cards

**CTA:**
- Pulsing glow animation on primary button
- Parallax-like background effect

**Footer:**
- Hover underline on links
- Social icon hover effects

### User Interactions
- Scroll-triggered animations for each section
- Smooth anchor navigation
- Responsive mobile menu toggle

### Edge Cases
- Mobile menu closes when link clicked
- All internal links point to appropriate sections
- Graceful degradation without JS (static state)

---

## 4. Acceptance Criteria

1. Page loads without console errors
2. All sections are visible and properly styled
3. Navigation links scroll to correct sections smoothly
4. Mobile hamburger menu works correctly
5. Feature cards display in responsive grid
6. Pricing section shows 3 tiers with proper highlighting
7. Footer displays all navigation columns
8. Gradient text and animations render correctly
9. Page is fully responsive across breakpoints
10. All fonts load correctly from Google Fonts CDN