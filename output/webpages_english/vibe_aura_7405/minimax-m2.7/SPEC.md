# Nexxa — Institutional Crypto Trading Infrastructure

## 1. Project Overview

**Project Name:** Nexxa
**Type:** Marketing Landing Page (Single HTML file)
**Core Functionality:** Marketing landing page for a B2B cryptocurrency trading infrastructure platform targeting institutional investors, family offices, and hedge funds.
**Target Users:** Institutional investors, crypto fund managers, family offices, high-net-worth individuals seeking crypto exposure through enterprise-grade infrastructure.

---

## 2. UI/UX Specification

### Layout Structure

**Page Sections (top to bottom):**
1. **Navigation Bar** — Fixed, transparent-to-solid on scroll
2. **Hero Section** — Full viewport height, centered headline with animated gradient mesh background
3. **Stats Bar** — Dark band with key metrics (trading volume, uptime, clients)
4. **Features Section** — 3-column grid showcasing core product features
5. **Infrastructure Section** — Split layout: text left, visual diagram right
6. **Trust/Investors Section** — Logo strip of investor/endorsement badges
7. **CTA Section** — Conversion-driven section with contact form
8. **Footer** — Minimal footer with links and legal

**Responsive Breakpoints:**
- Desktop: 1200px+ (full 3-column layouts)
- Tablet: 768px-1199px (2-column where applicable)
- Mobile: <768px (single column, stacked layouts)

### Visual Design

**Color Palette:**
- Background Primary: `#0a0e17` (deep navy black)
- Background Secondary: `#111827` (card backgrounds)
- Background Tertiary: `#1a2332` (hover states, accents)
- Accent Primary: `#00d4ff` (cyan — CTAs, highlights)
- Accent Secondary: `#6366f1` (indigo — gradients, secondary elements)
- Accent Gradient: `linear-gradient(135deg, #00d4ff 0%, #6366f1 50%, #8b5cf6 100%)`
- Text Primary: `#f1f5f9` (headings)
- Text Secondary: `#94a3b8` (body text)
- Text Muted: `#64748b` (captions, labels)
- Success: `#10b981` (positive indicators)
- Border: `rgba(255,255,255,0.08)` (subtle borders)

**Typography:**
- Headings Font: `Syne` (Google Fonts) — geometric, modern
- Body Font: `DM Sans` (Google Fonts) — clean, readable
- Hero Headline: 72px / 80px line-height, Syne 700
- Section Headlines: 48px / 56px, Syne 700
- Feature Card Titles: 24px / 32px, Syne 600
- Body Large: 18px / 28px, DM Sans 400
- Body Regular: 16px / 24px, DM Sans 400
- Caption/Labels: 14px / 20px, DM Sans 500 uppercase tracked

**Spacing System:**
- Section Padding: 120px vertical
- Container Max-Width: 1200px
- Grid Gap: 32px
- Card Padding: 32px
- Card Border Radius: 16px

**Visual Effects:**
- Glassmorphism cards: `background: rgba(17,24,39,0.7); backdrop-filter: blur(20px); border: 1px solid rgba(255,255,255,0.08);`
- Glow effects: Cyan glow on hover for interactive elements `box-shadow: 0 0 40px rgba(0,212,255,0.3)`
- Gradient text: `background: linear-gradient(...)` on select headings
- Animated mesh background in hero using CSS animations (slow-moving gradient blobs)
- Subtle floating animation on hero illustration elements

### Components

**Navigation:**
- Logo (left): "NEXXA" wordmark in Syne bold + cyan accent dot
- Nav links (center): Features, Infrastructure, Investors, Contact
- CTA button (right): "Get Started" — filled cyan button with glow
- Behavior: Background becomes solid `#0a0e17` after 50px scroll

**Hero Section:**
- Overline label: "INSTITUTIONAL CRYPTO INFRASTRUCTURE"
- Headline (2 lines): "The Infrastructure" / "Powering Tomorrow's"
- Gradient text word: "Crypto Economy"
- Subheadline: 2 sentences describing the value prop
- Two CTAs: Primary "Start Trading" (cyan filled) + Secondary "View Documentation" (ghost button)
- Animated background: 3 gradient blobs animating slowly

**Stats Bar:**
- 4 stat items in a row: $2.4B+ trading volume / 99.99% uptime / 150+ institutional clients / 24/7 support
- Each with label and large number/text
- Subtle separator lines between items

**Feature Cards (3 cards):**
1. **Institutional Grade Security** — icon: shield, description of multi-layer security
2. **Deep Liquidity Network** — icon: network nodes, description of liquidity pools
3. **Regulatory Compliance** — icon: checkmark badge, description of compliance

**Infrastructure Section:**
- Left column: Section label, headline, description paragraph, feature bullet list (4 items)
- Right column: Abstract tech diagram showing connected nodes/layers
- Bullet items: Ultra-low latency execution / Multi-region redundancy / Smart order routing / FIX protocol integration

**Trust Section:**
- Section label: "TRUSTED BY LEADING INVESTORS"
- Grid of 6 investor/endorsement logos (stylized text placeholders)
- Subtle opacity treatment to not overpower the design

**CTA Section:**
- Headline: "Ready to Elevate Your Trading?"
- Description text
- Email input + Submit button in a row
- Or: "Schedule a Demo" secondary link
- Decorative gradient glow behind form

**Footer:**
- Logo + tagline (left)
- Link columns: Product, Company, Legal
- Copyright line
- Disclaimer text (small, muted)

---

## 3. Functionality Specification

**User Interactions and Flows:**
- Smooth scroll navigation when clicking nav links (scroll-behavior: smooth + JS for offset handling)
- Nav bar background opacity transition on scroll (JS scroll listener)
- Feature cards: subtle lift on hover (translateY(-4px) + enhanced glow)
- CTA buttons: scale(1.02) + enhanced glow on hover
- Email form: validation on submit, success state display

**Dynamic Behavior:**
- Intersection Observer for fade-in animations on scroll (elements animate when entering viewport)
- Staggered animation delays for card groups
- Animated gradient mesh background (CSS @keyframes only, no JS required)

**Data Handling:**
- Email capture form stores to localStorage (simulated backend)
- Form validation: basic email format check
- Success message: "Thank you! We'll be in touch shortly."

**Edge Cases:**
- Empty email: show "Please enter your email" message
- Invalid email format: show "Please enter a valid email" message
- Form already submitted this session: show "You're already on our list!"

---

## 4. Acceptance Criteria

- [ ] Page renders without console errors
- [ ] All sections visible and properly laid out
- [ ] Navigation smooth-scrolls to sections
- [ ] Nav bar changes background on scroll
- [ ] Animated gradient background in hero works
- [ ] Feature cards have hover effects
- [ ] CTA buttons have hover effects
- [ ] Email form validates and shows success message
- [ ] Intersection Observer animations trigger on scroll
- [ ] Fully responsive (mobile-friendly)
- [ ] Google Fonts load correctly
- [ ] No external dependencies beyond Google Fonts CDN