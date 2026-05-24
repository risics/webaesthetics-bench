# VOGUE NOIR — Fashion E-Commerce Landing Page

## 1. Project Overview

**Project Name:** VOGUE NOIR
**Type:** Fashion E-Commerce Landing Page
**Core Functionality:** A sophisticated, editorial-style landing page showcasing high-end fashion with immersive visuals, product highlights, brand storytelling, and community engagement.
**Target Users:** Fashion-conscious consumers seeking premium, contemporary clothing

---

## 2. UI/UX Specification

### Layout Structure

**Page Sections (top to bottom):**
1. **Navigation Bar** — Fixed, transparent → solid on scroll (60px height)
2. **Hero Section** — Full viewport height, cinematic split layout
3. **Product Highlights** — 3-column asymmetric grid (min 800px height)
4. **Brand Story** — Split layout with large typography (min 600px height)
5. **Community Subscription** — Centered CTA with decorative elements (min 400px height)
6. **Footer** — Minimal, 2-column layout (200px height)

**Responsive Breakpoints:**
- Desktop: 1200px+
- Tablet: 768px - 1199px
- Mobile: < 768px

### Visual Design

**Color Palette:**
- Primary: `#0D0D0D` (Rich Black)
- Secondary: `#F5F0EB` (Warm Cream)
- Accent: `#C9A96E` (Antique Gold)
- Text Primary: `#1A1A1A` (Soft Black)
- Text Secondary: `#6B6B6B` (Warm Gray)
- Overlay: `rgba(13, 13, 13, 0.4)`

**Typography:**
- Headings: `Playfair Display` (serif), weights 400/700
- Body: `Cormorant Garamond` (serif), weights 300/400/500
- UI Elements: `Montserrat` (sans-serif), weights 300/400/500
- Hero Title: 80px desktop / 48px mobile
- Section Titles: 56px desktop / 36px mobile
- Body: 18px desktop / 16px mobile
- Caption: 14px

**Spacing System:**
- Section padding: 120px vertical (desktop), 60px (mobile)
- Grid gap: 40px
- Component margins: 24px base

**Visual Effects:**
- Hero: Subtle parallax on background (translateY at 0.3x scroll speed)
- Images: 0.3s ease-out hover scale (1.0 → 1.05)
- Buttons: Background color transition 0.4s ease
- Navigation: Background opacity transition on scroll 0.3s
- Section reveals: Fade-in + translateY(40px → 0) on scroll intersection

### Components

**Navigation:**
- Logo (left): "VOGUE NOIR" in Playfair Display, letter-spacing 8px
- Nav links (center): SHOP, COLLECTIONS, ABOUT, JOURNAL
- CTA (right): "CART (0)" text link
- States: Default transparent, scrolled solid cream background

**Hero Section:**
- Left panel (40%): Large editorial image with subtle Ken Burns effect
- Right panel (60%): Stacked text with seasonal tagline
- Text hierarchy: Pre-title (caps, gold), Main title (black, large), Subtitle (gray), CTA button

**Product Cards:**
- Aspect ratio: 3:4 portrait
- Hover: Image scale 1.05, overlay fade with "VIEW" text
- Info: Product name, price, category tag
- 3 products in asymmetric grid (large left, stacked right)

**Brand Story:**
- Large pull quote with decorative quotation marks
- Side image with overlapping text block
- Founding year badge

**Subscription Section:**
- Email input + submit button inline
- Success state animation
- Decorative corner elements

**Footer:**
- Left: Brand name + tagline
- Right: Social icons (Instagram, Pinterest, Twitter)
- Bottom bar: Copyright

---

## 3. Functionality Specification

### Core Features

1. **Sticky Navigation**
   - Detect scroll position > 50px
   - Add solid background and subtle shadow
   - Smooth transition between states

2. **Hero Parallax**
   - Background image moves at 0.3x scroll speed
   - Text remains fixed relative to viewport

3. **Product Hover Interaction**
   - Scale image on hover
   - Reveal "VIEW PRODUCT" overlay
   - Cursor changes to pointer

4. **Scroll Reveal Animations**
   - Each section fades in when 20% visible
   - Staggered animation for child elements (100ms delay between items)
   - Trigger once, don't repeat

5. **Email Subscription**
   - Validate email format on submit
   - Show success message with animation
   - Prevent double submission

6. **Smooth Scroll**
   - Nav links scroll smoothly to sections
   - Offset for fixed nav height

### User Interactions

- Click nav links → Smooth scroll to section
- Hover products → Reveal overlay with view option
- Submit email → Validate and show confirmation
- Scroll page → Parallax + reveal animations + nav state change

### Edge Cases

- Empty email: Show inline error message
- Invalid email format: Show format error
- Mobile menu: Hamburger icon (not implemented in v1, links stack)

---

## 4. Acceptance Criteria

- [ ] Navigation becomes solid on scroll past 50px
- [ ] Hero image has subtle parallax effect
- [ ] Three product cards display with hover effects
- [ ] Brand story section has decorative typography
- [ ] Email subscription validates and shows success state
- [ ] All sections animate on scroll into view
- [ ] Page is fully responsive at all breakpoints
- [ ] All fonts load correctly from Google Fonts
- [ ] No console errors on load or interaction
- [ ] All external resources (images) are valid URLs
