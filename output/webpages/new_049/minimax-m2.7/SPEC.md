# Event Registration & Ticketing System Specification

## 1. Project Overview

**Project Name:** EventFlow - 活动报名与票务系统
**Project Type:** Single-page web application (HTML/CSS/JS)
**Core Functionality:** Event registration and ticket purchasing platform with real-time order management
**Target Users:** Event attendees looking to purchase tickets for conferences, workshops, or entertainment events

---

## 2. UI/UX Specification

### Layout Structure

**Page Sections:**
1. **Header** - Fixed navigation bar with logo and event countdown
2. **Hero Section** - Event banner with key highlights
3. **Main Content** - Two-column layout:
   - Left: Event details + Ticket selection
   - Right: Order summary (sticky sidebar)
4. **Buyer Information Form** - Expandable section below ticket selection
5. **Footer** - Minimal footer with event organizer info

**Responsive Breakpoints:**
- Desktop: > 1024px (two-column layout)
- Tablet: 768px - 1024px (stacked layout, sidebar below)
- Mobile: < 768px (single column, compact cards)

### Visual Design

**Color Palette:**
- Primary: `#1a1a2e` (Deep navy - backgrounds)
- Secondary: `#16213e` (Dark blue - cards)
- Accent: `#e94560` (Coral red - CTAs, highlights)
- Accent Secondary: `#0f3460` (Royal blue - secondary buttons)
- Text Primary: `#eaeaea` (Off-white)
- Text Secondary: `#a0a0a0` (Muted gray)
- Success: `#00d26a` (Green - confirmations)
- Warning: `#ffc107` (Amber - alerts)
- Card Background: `#1f1f3a` (Slightly lighter navy)
- Input Background: `#252542` (Form inputs)
- Border: `#3a3a5c` (Subtle borders)

**Typography:**
- Headings: 'Outfit', sans-serif
- Body: 'DM Sans', sans-serif
- Price/Numbers: 'Space Mono', monospace
- Font Sizes:
  - H1: 3rem (48px)
  - H2: 2rem (32px)
  - H3: 1.5rem (24px)
  - Body: 1rem (16px)
  - Small: 0.875rem (14px)
  - Caption: 0.75rem (12px)

**Spacing System:**
- Base unit: 8px
- Section padding: 64px vertical, 32px horizontal
- Card padding: 24px
- Element gap: 16px
- Border radius: 12px (cards), 8px (buttons/inputs)

**Visual Effects:**
- Card shadows: `0 8px 32px rgba(0, 0, 0, 0.3)`
- Hover glow on accent buttons: `0 0 20px rgba(233, 69, 96, 0.4)`
- Gradient overlays on hero: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%)
- Smooth transitions: 0.3s ease for all interactive elements
- Subtle parallax on hero section
- Ticket card hover: lift effect with enhanced shadow

### Components

**1. Event Hero Banner**
- Full-width background image with gradient overlay
- Event title, date, venue, and countdown timer
- Floating particle animation (subtle)

**2. Ticket Cards**
- Ticket type name with icon
- Price per ticket (large, prominent)
- Description of what's included
- Quantity selector (stepper with +/- buttons, max 10)
- Early bird badge for discounted tickets
- States: default, hover (lift + glow), selected (accent border)

**3. Order Summary Sidebar**
- Sticky positioning (top: 100px)
- List of selected tickets with subtotals
- Dynamic total calculation
- Promo code input field
- "Proceed to Payment" button
- Secure payment badges

**4. Buyer Information Form**
- Collapsible accordion sections:
  - Personal Information (name, email, phone)
  - Payment Details (card number, expiry, CVV)
  - Billing Address (optional)
- Real-time validation with visual feedback
- Error states: red border + error message below
- Success states: green checkmark

**5. Payment Button**
- Large, prominent CTA
- Loading state with spinner animation
- Success state with checkmark animation
- Disabled state when form invalid

---

## 3. Functionality Specification

### Core Features

**Event Details Display:**
- Event name, date, time, venue
- Event description with key highlights
- Speaker/artist lineup (if applicable)
- Event schedule/timeline
- Location with embedded map placeholder

**Ticket Selection System:**
- 4 ticket types:
  1. Early Bird Pass - ¥299 (original ¥499, 40% off) - Limited 100
  2. Standard Pass - ¥499
  3. VIP Pass - ¥899 (includes front row, meet & greet)
  4. Group Bundle (6 tickets) - ¥2499 (save ¥495)
- Quantity selector per ticket type
- Maximum 10 tickets per type
- Minimum 1 ticket to proceed
- Real-time stock display (updates dynamically)

**Order Summary:**
- Itemized list of selected tickets
- Quantity × price calculation
- Subtotal per ticket type
- Discount/promo code application
- Tax calculation (6% of subtotal)
- Grand total with currency (¥ CNY)
- Animated number transitions on updates

**Buyer Information Form:**
- Fields:
  - Full Name (required, min 2 characters)
  - Email Address (required, valid email format)
  - Phone Number (required, Chinese mobile format)
  - Company/Organization (optional)
  - Special Requirements/Notes (optional)
- Real-time validation on blur
- Form persistence in localStorage

**Payment Flow:**
- Card number input with auto-formatting (4-digit groups)
- Expiry date input (MM/YY format)
- CVV input (3-4 digits, masked)
- "Pay Now" button with confirmation modal
- Simulated payment processing (2-second delay)
- Success confirmation with booking reference
- Email confirmation message

### User Interactions

1. **Selecting Tickets:**
   - Click ticket card → adds 1 ticket
   - Use +/- steppers to adjust quantity
   - Order summary updates instantly with animation

2. **Applying Promo Code:**
   - Enter code → click "Apply"
   - Valid codes: "EARLYBIRD" (10%), "VIP20" (20%), "GROUP10" (10%)
   - Success: show discount amount
   - Error: shake animation + error message

3. **Form Validation:**
   - Validate on blur
   - Show inline error messages
   - Disable submit until valid

4. **Payment Submission:**
   - Click "Pay Now" → confirmation modal
   - Confirm → loading state → success animation
   - Generate booking reference (format: EVT-XXXXXX)
   - Show success message with details

### Edge Cases

- Sold out tickets: disable selection, show "Sold Out" badge
- Maximum reached: disable + button, show tooltip
- Empty cart: disable payment button, show "Select tickets to continue"
- Form errors: prevent submission, highlight invalid fields
- Network simulation: 2-second fake delay for payment

---

## 4. Acceptance Criteria

### Visual Checkpoints

- [ ] Dark theme with navy/coral color scheme renders correctly
- [ ] Hero section displays with gradient overlay and particles
- [ ] Ticket cards show hover effects (lift + shadow)
- [ ] Quantity steppers work smoothly with +/- buttons
- [ ] Order summary is sticky on desktop
- [ ] Form inputs have proper focus states
- [ ] Error states display red borders and messages
- [ ] Success states show green indicators
- [ ] Loading spinner animates during payment
- [ ] Responsive layout works at all breakpoints

### Functional Checkpoints

- [ ] Ticket quantity updates order summary in real-time
- [ ] Total price calculates correctly (subtotal + tax)
- [ ] Promo codes apply correct discounts
- [ ] Form validates all required fields
- [ ] Payment button enables only when form is valid
- [ ] Confirmation modal appears before payment
- [ ] Booking reference generates after payment
- [ ] Page maintains state after refresh (localStorage)
