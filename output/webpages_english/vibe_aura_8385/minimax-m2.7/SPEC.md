# MAISON NOIR — Luxury Fashion E-Commerce Landing Page

## 1. Project Overview

- **Project Name**: MAISON NOIR Landing Page
- **Type**: Single-page e-commerce product showcase
- **Core Functionality**: Seasonal hero banner, product grid, sidebar filter panel, newsletter subscription
- **Target Users**: Fashion-conscious consumers seeking premium designer wear

## 2. UI/UX Specification

### Layout Structure

- **Header**: Fixed navigation with logo, nav links, cart icon
- **Hero Section**: Full-viewport seasonal banner with headline, subtext, CTA
- **Main Content**: Two-column layout (sidebar 280px + product grid flexible)
- **Newsletter Section**: Full-width subscription block
- **Footer**: Minimal footer with social links

### Responsive Breakpoints
- Desktop: 1200px+
- Tablet: 768px - 1199px (sidebar collapses to drawer)
- Mobile: <768px (single column, hamburger menu)

### Visual Design

**Color Palette**
- Background: `#0f0f0f` (rich black)
- Surface: `#1a1a1a` (dark charcoal)
- Primary Accent: `#c9a962` (champagne gold)
- Secondary Accent: `#8b7355` (antique bronze)
- Text Primary: `#f5f5f5` (off-white)
- Text Secondary: `#a0a0a0` (muted gray)
- Border: `#2a2a2a` (subtle dark)

**Typography**
- Headings: "Playfair Display", serif (elegant, editorial)
- Body: "Cormorant Garamond", serif (refined, readable)
- UI Elements: "Montserrat", sans-serif (clean, modern)

**Spacing System**
- Base unit: 8px
- Section padding: 80px vertical, 40px horizontal
- Card padding: 24px
- Grid gap: 24px

**Visual Effects**
- Subtle box shadows on cards: `0 4px 20px rgba(0,0,0,0.3)`
- Gold accent borders on hover
- Smooth transitions: 0.4s cubic-bezier(0.4, 0, 0.2, 1)
- Parallax effect on hero background
- Gradient overlays on images

### Components

**Header**
- Logo: "MAISON NOIR" in Playfair Display, letter-spaced
- Nav items with gold underline hover effect
- Cart icon with item count badge

**Hero Banner**
- Full viewport height
- Background: dark gradient with fashion image
- Headline: "AUTUMN/WINTER 2026"
- Subtext: "Discover the new collection"
- CTA button: Gold outlined, fills on hover

**Sidebar Filter Panel**
- Categories: All, Outerwear, Knitwear, Tailoring, Evening, Accessories
- Price Range filter with range slider
- Size checkboxes
- Color swatches
- Brand filter
- "Clear All" reset button

**Product Grid**
- 3 columns on desktop, 2 on tablet, 1 on mobile
- Product cards with image, name, designer, price
- Hover effect: image zoom, quick-add button appears
- Sale badge on discounted items

**Newsletter Section**
- Dark background with gold border-top
- Email input + subscribe button
- Success/error state feedback

**Footer**
- Minimal: copyright, social icons

## 3. Functionality Specification

### User Interactions
- Filter products by category, price, size, color, brand
- Add products to cart (simulated)
- Subscribe to newsletter with validation
- Mobile menu toggle
- Smooth scroll to sections
- Filter sidebar toggle on mobile

### Data Handling
- Products stored in JavaScript array
- Filter state managed in memory
- Newsletter subscription stores email (simulated)

### Edge Cases
- Empty filter results: show "No products found" message
- Invalid email: show error message
- Already subscribed email: show info message
- Mobile filter drawer: close on outside click

## 4. Acceptance Criteria

- [ ] Hero banner displays seasonal collection with parallax effect
- [ ] Product grid shows 9+ products with hover effects
- [ ] Filter panel filters products correctly
- [ ] Newsletter form validates email and shows feedback
- [ ] Mobile responsive with hamburger menu
- [ ] Smooth scroll navigation
- [ ] All animations are smooth (60fps)
- [ ] No console errors