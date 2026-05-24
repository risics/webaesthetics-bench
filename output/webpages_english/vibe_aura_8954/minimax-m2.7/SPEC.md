# SPEC.md — Luxury Real Estate Landing Page

## 1. Project Overview

**Project Name:** Élysian Estates — Luxury Real Estate Marketing Landing Page
**Project Type:** Single-page marketing website (index.html)
**Core Functionality:** A sophisticated, immersive landing page for a luxury real estate brand featuring visual storytelling, property gallery, lead capture, and buyer FAQ.
**Target Users:** High-net-worth individuals seeking premium residential properties

---

## 2. UI/UX Specification

### Layout Structure

**Page Sections (top to bottom):**
1. **Navigation Bar** — Fixed, transparent on hero, solid on scroll
2. **Hero Section** — Full viewport height, dramatic property image with overlay
3. **Visual Storytelling Showcase** — Horizontal scroll storytelling with 4 chapters
4. **Curated Projects Gallery** — 3-column masonry grid with hover reveals
5. **Lead Capture Contact Form** — Split layout: form left, image right
6. **Buyer FAQ Section** — Accordion-style expandable questions
7. **Footer** — Minimal with contact info and social links

**Responsive Breakpoints:**
- Desktop: 1200px+ (full experience)
- Tablet: 768px–1199px (2-column grids, adjusted spacing)
- Mobile: <768px (single column, stacked layout)

**Grid System:**
- Max content width: 1400px
- Section padding: 120px vertical (desktop), 80px (tablet), 60px (mobile)
- Column gutter: 32px

### Visual Design

**Color Palette:**
- Primary: `#1a1a1a` (rich charcoal)
- Secondary: `#c9a962` (champagne gold)
- Accent: `#8b7355` (warm bronze)
- Background: `#f8f6f1` (warm ivory)
- Dark Background: `#0d0d0d` (near black)
- Text Primary: `#1a1a1a`
- Text Secondary: `#6b6b6b`
- Text Light: `#f8f6f1`
- White: `#ffffff`

**Typography:**
- Headings: `Playfair Display` (serif), fallback: Georgia, serif
  - Hero: 72px / 600 weight / letter-spacing: 0.02em
  - H2 Section: 48px / 500 weight
  - H3 Card: 28px / 500 weight
  - Body: 16px / 400 weight
- Body: `Raleway` (sans-serif), fallback: Arial, sans-serif
  - Body Large: 18px
  - Body Standard: 16px
  - Caption: 14px / letter-spacing: 0.1em / uppercase

**Spacing System:**
- XS: 8px
- SM: 16px
- MD: 24px
- LG: 48px
- XL: 80px
- XXL: 120px

**Visual Effects:**
- Box shadows: `0 20px 60px rgba(0,0,0,0.15)` for cards
- Card hover lift: translateY(-8px) with enhanced shadow
- Gold gradient overlay: linear-gradient(135deg, #c9a962, #8b7355)
- Subtle grain texture overlay on hero (CSS noise pattern)
- Smooth scroll behavior: scroll-behavior: smooth
- Transition timing: 0.4s cubic-bezier(0.4, 0, 0.2, 1)

### Components

**Navigation Bar:**
- Logo: "ÉLYSIAN" in Playfair Display, spaced letters
- Nav links: Purchases, Estates, Journal, Contact
- CTA button: "Schedule Viewing" with gold border
- States: Transparent (on hero) → Solid white with shadow (on scroll)

**Hero Section:**
- Full-viewport background image of luxury interior
- Dark gradient overlay (bottom 60%)
- Centered headline + subheadline + CTA button
- Scroll indicator (animated chevron)

**Visual Storytelling Cards:**
- Horizontal scroll container with snap points
- 4 cards representing story chapters
- Each card: Large image (70% width), title, narrative text
- Chapter indicator dots at bottom

**Property Gallery Cards:**
- Aspect ratio: 4:5 (portrait) and 1:1 (square)
- Image fills card, overlay on hover
- Overlay reveals: property name, location, price range, "View Estate" link
- Subtle zoom effect on image hover

**Contact Form:**
- Fields: Full Name, Email Address, Phone Number, Property Interest (dropdown), Message
- Labels above inputs
- Gold underline focus state
- Submit button: Solid gold background, dark text
- Validation: Red border + message for invalid fields

**FAQ Accordion:**
- Question bar: Bold text with plus/minus icon
- Answer panel: Slides open with smooth animation
- Active state: Gold left border

**Footer:**
- 3-column layout: Brand info, Quick links, Contact details
- Gold accent line at top
- Social icons: Instagram, LinkedIn, Pinterest

---

## 3. Functionality Specification

### Core Features

**1. Fixed Navigation with Scroll State Change**
- Nav starts transparent over hero
- After scrolling 100px, nav becomes solid white with shadow
- Smooth transition between states

**2. Smooth Scroll Navigation**
- Click nav links scrolls to corresponding sections
- Active link highlights based on scroll position

**3. Visual Storytelling Horizontal Scroll**
- Mouse wheel scrolls horizontally through story cards
- Drag gesture support
- Keyboard navigation (arrow keys)
- Progress dots show current position

**4. Property Gallery Hover Effects**
- Image zoom on hover (scale 1.05)
- Overlay slides up from bottom
- "View Estate" link appears

**5. Contact Form Validation**
- Required fields: Name, Email, Phone, Message
- Email format validation (regex)
- Phone number format: accepts various formats
- Submit button disabled until valid
- Success message on submission

**6. FAQ Accordion**
- Click to expand/collapse
- Multiple can be open simultaneously
- Smooth height animation
- Gold indicator on active question

**7. Scroll-triggered Animations**
- Sections fade in when scrolled into view
- Staggered animation for gallery items
- Uses Intersection Observer API

### User Interactions and Flows

1. **Hero CTA** → Scrolls to contact form
2. **Nav "Contact"** → Scrolls to contact form
3. **Gallery "View Estate"** → Opens modal (simplified: links to #contact)
4. **Form Submit** → Validates → Shows success message
5. **FAQ Click** → Toggles answer visibility

### Edge Cases

- Form submission with empty fields: Show validation messages
- Invalid email format: Show specific error
- FAQ click while another is open: Allow multiple open
- Window resize during horizontal scroll: Reset scroll position

---

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Navigation is transparent on hero load
- [ ] Navigation becomes solid white after scrolling past hero
- [ ] Hero section fills viewport with dramatic property image
- [ ] Gold accent color is used consistently for CTAs and highlights
- [ ] Typography hierarchy is clear (serif headings, sans body)
- [ ] Property cards have hover overlay effect
- [ ] FAQ answers animate smoothly when toggling
- [ ] Footer displays all three columns correctly

### Functional Checkpoints
- [ ] All navigation links scroll to correct sections
- [ ] Contact form validates all required fields
- [ ] Form shows success message after valid submission
- [ ] FAQ accordion expands/collapses on click
- [ ] Gallery images zoom on hover
- [ ] Page scrolls smoothly between sections
- [ ] Responsive layout adapts correctly at all breakpoints

### Technical Checkpoints
- [ ] Single index.html file with inline CSS and JS
- [ ] No external dependencies except Google Fonts CDN
- [ ] All images use reliable Unsplash URLs
- [ ] No console errors on page load
- [ ] All interactive elements have hover/focus states