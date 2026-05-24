# Event Registration & Ticket Purchase System - Specification

## 1. Project Overview

**Project Name:** NexEvent - Event Registration Portal
**Project Type:** Single-page web application (HTML/CSS/JS)
**Core Functionality:** A comprehensive event registration and ticket purchasing platform featuring event details display, multi-tier ticket selection, real-time order summary, attendee information collection, and a complete payment flow.
**Target Users:** Event attendees looking to register and purchase tickets for events

---

## 2. UI/UX Specification

### Layout Structure

**Page Sections:**
1. **Hero Section** - Full-width event banner with gradient overlay
2. **Event Info Section** - Event details (title, date, venue, description)
3. **Main Content Grid** - Two-column layout (60/40 split)
   - Left: Ticket Selection & Attendee Form
   - Right: Order Summary (sticky sidebar)
4. **Footer** - Minimal footer with links

**Responsive Breakpoints:**
- Desktop: > 1024px (two-column layout)
- Tablet: 768px - 1024px (stacked layout, sidebar becomes expandable)
- Mobile: < 768px (single column, floating order summary toggle)

### Visual Design

**Color Palette:**
- Primary: `#1a1a2e` (Deep navy - main backgrounds)
- Secondary: `#16213e` (Dark blue - cards/sections)
- Accent: `#e94560` (Vibrant coral-red - CTAs, highlights)
- Accent Secondary: `#0f3460` (Royal blue - secondary elements)
- Success: `#00d9a5` (Mint green - success states)
- Warning: `#ffc93c` (Amber - warnings)
- Error: `#ff6b6b` (Soft red - errors)
- Text Primary: `#ffffff`
- Text Secondary: `#a0a0b0`
- Text Muted: `#6c6c7c`
- Border: `rgba(255,255,255,0.1)`

**Typography:**
- Headings: `'Outfit', sans-serif` (weights: 600, 700)
- Body: `'DM Sans', sans-serif` (weights: 400, 500)
- Mono (prices): `'JetBrains Mono', monospace`

**Font Sizes:**
- Hero Title: 3.5rem (56px)
- Section Title: 1.75rem (28px)
- Card Title: 1.25rem (20px)
- Body: 1rem (16px)
- Small: 0.875rem (14px)
- Micro: 0.75rem (12px)

**Spacing System:**
- Base unit: 8px
- XS: 4px, S: 8px, M: 16px, L: 24px, XL: 32px, XXL: 48px

**Visual Effects:**
- Card shadows: `0 8px 32px rgba(0,0,0,0.3)`
- Glow effects on accent elements: `0 0 20px rgba(233,69,96,0.4)`
- Glassmorphism cards: `background: rgba(22,33,62,0.8); backdrop-filter: blur(12px)`
- Gradient overlays: `linear-gradient(135deg, rgba(26,26,46,0.95), rgba(15,52,96,0.9))`
- Smooth transitions: `all 0.3s cubic-bezier(0.4, 0, 0.2, 1)`

### Components

**1. Hero Banner**
- Full-width background image with gradient overlay
- Event category badge (top-left)
- Floating particles animation (subtle)
- Countdown timer to event

**2. Event Info Cards**
- Icon + text pairs for date, time, venue
- Horizontally scrollable on mobile
- Hover: subtle lift effect

**3. Ticket Type Cards**
- Radio-button style selection
- Shows: name, description, price, remaining count
- States: default, hover (border glow), selected (accent border + checkmark), sold-out (grayed)
- Quantity selector (+/- buttons) appears on selection

**4. Attendee Form**
- Collapsible accordion sections (Personal Info → Contact Info → Preferences)
- Floating label inputs
- Field validation with inline error messages
- Progress indicator showing completion

**5. Order Summary Card**
- Sticky positioning on desktop
- Expandable on mobile (floating button trigger)
- Line items with quantity badges
- Subtotal, fees, discount, total breakdown
- Promo code input with apply button
- Prominent "Proceed to Payment" CTA

**6. Payment Modal**
- Full-screen overlay with centered card
- Card type detection icons (Visa, MC, Amex)
- Card number formatting (XXXX XXXX XXXX XXXX)
- Expiry date formatting (MM/YY)
- CVV tooltip on hover
- Processing spinner animation
- Success/failure states

**7. Confirmation Screen**
- Animated checkmark
- Order details recap
- "Add to Calendar" button
- "Download Ticket" button (simulated)

---

## 3. Functionality Specification

### Core Features

**F1. Event Details Display**
- Event title, description, date/time, venue
- Organizer information
- Event category/tags
- Remaining capacity indicator

**F2. Ticket Type Selection**
- Minimum 3 ticket tiers (e.g., General Admission, VIP, Premium)
- Each tier shows: name, description, price, perks list, availability
- Real-time "X remaining" counter
- Sold-out state with waitlist option

**F3. Quantity Management**
- Per-ticket-type quantity selector (0-10 per type)
- Increment/decrement buttons with long-press acceleration
- Maximum per transaction limit (20 total)
- Minimum purchase requirement (1 ticket)

**F4. Real-time Order Summary**
- Updates instantly on any selection change
- Shows all selected items with individual subtotals
- Service fee calculation (10% of subtotal)
- Discount code application
- Tax calculation (8.5%)
- Grand total with currency formatting

**F5. Attendee Information Form**
- Fields: First Name, Last Name, Email, Phone, Company (optional), Dietary Restrictions (dropdown)
- Per-attendee form (for multi-ticket purchases)
- Real-time field validation (email format, phone format, required fields)
- Error highlighting with helpful messages

**F6. Payment Flow**
- Card number input with auto-formatting
- Expiry date input (MM/YY auto-slash)
- CVV input (3-4 digits)
- Cardholder name
- "Remember this card" checkbox (UI only)
- Processing state with spinner
- Success confirmation with order number
- Error handling for invalid cards

**F7. Promo/Discount Codes**
- Text input for code entry
- "Apply" button
- Valid codes: "EARLYBIRD" (15% off), "VIP20" (20% off), "FRIENDS" ($10 off)
- Invalid code error message
- Discount shown in order summary

### User Interactions & Flows

1. **Landing** → View event details
2. **Select Ticket** → Card becomes selected, quantity controls appear
3. **Adjust Quantity** → Order summary updates in real-time
4. **Fill Attendee Form** → Progress indicator updates
5. **Apply Promo** → Discount reflected in summary
6. **Click Checkout** → Payment modal opens
7. **Enter Payment** → Card validation happens on blur
8. **Submit Payment** → Processing animation → Success/Error
9. **Confirmation** → Order details displayed

### Data Handling
- All data stored in JavaScript state objects
- No persistence (single-session application)
- Order numbers generated randomly (ORD-XXXXXX)
- Timestamps in ISO format

### Edge Cases
- Zero tickets selected: Checkout button disabled
- Invalid promo code: Error message, no discount applied
- Expired card: Error message on submit
- Network simulation: 2-second processing delay
- Sold out tickets: Grayed out, cannot select

---

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Hero section displays with gradient overlay and event image
- [ ] Event info shows date, time, venue with icons
- [ ] Ticket cards display with proper styling and hover states
- [ ] Selected ticket shows accent border and checkmark
- [ ] Quantity selectors appear for selected tickets
- [ ] Order summary updates immediately on any change
- [ ] Form inputs have floating labels and validation states
- [ ] Payment modal appears with smooth animation
- [ ] Success confirmation shows with animated checkmark
- [ ] Responsive layout works on mobile (single column)

### Functional Checkpoints
- [ ] Cannot proceed without selecting at least 1 ticket
- [ ] Cannot exceed maximum ticket limit
- [ ] Promo codes work correctly (EARLYBIRD, VIP20, FRIENDS)
- [ ] Invalid promo code shows error message
- [ ] Email validation works (must be valid format)
- [ ] Phone validation works (must be 10+ digits)
- [ ] Payment processing shows loading state
- [ ] Success state shows order number
- [ ] Form cannot submit with errors
- [ ] All buttons have hover/active states

### Performance
- [ ] Page loads within 3 seconds
- [ ] Animations are smooth (60fps)
- [ ] No console errors
