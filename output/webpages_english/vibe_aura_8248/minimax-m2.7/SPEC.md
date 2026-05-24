# Zero-Trust Security Tool - Marketing Landing Page Specification

## 1. Project Overview

**Project Name:** CipherGuard
**Type:** Marketing Landing Page (Single HTML file)
**Core Functionality:** Lead generation and conversion for a zero-trust network security tool
**Target Users:** DevOps engineers, security professionals, and IT decision-makers

## 2. UI/UX Specification

### Layout Structure

- **Header:** Fixed navigation with logo, nav links, and CTA button
- **Hero Section:** Full-viewport height with headline, subheadline, email capture form, and hero visual
- **Features Section:** Three-column grid showcasing key capabilities
- **CLI Demo Section:** Split layout with code terminal on left, feature explanation on right
- **Pricing Section:** Three-tier comparison cards with feature lists
- **CTA Section:** Final conversion section with email capture
- **Footer:** Minimal footer with links and copyright

### Responsive Breakpoints
- Mobile: < 768px (single column, stacked layout)
- Tablet: 768px - 1024px (two-column grids)
- Desktop: > 1024px (full layout)

### Visual Design

**Color Palette:**
- Primary: `#0D1117` (deep charcoal - backgrounds)
- Secondary: `#161B22` (elevated surfaces)
- Accent: `#58A6FF` (electric blue - CTAs and highlights)
- Success: `#3FB950` (green - checkmarks, positive)
- Warning: `#D29922` (amber - badges)
- Text Primary: `#F0F6FC` (near white)
- Text Secondary: `#8B949E` (muted gray)
- Border: `#30363D` (subtle borders)

**Typography:**
- Headings: "JetBrains Mono", monospace (tech/security feel)
- Body: "Inter", sans-serif
- Font Sizes:
  - H1: 3.5rem (hero), 2.5rem (sections)
  - H2: 1.75rem
  - H3: 1.25rem
  - Body: 1rem
  - Small: 0.875rem

**Spacing System:**
- Section padding: 100px vertical
- Container max-width: 1200px
- Grid gap: 32px
- Element spacing: 8px base unit

**Visual Effects:**
- Subtle gradient overlays on hero
- Glow effect on accent elements (box-shadow with accent color)
- Card hover: lift effect with shadow increase
- Smooth transitions: 300ms ease

### Components

**Navigation:**
- Logo (text-based with icon)
- Nav links: Features, CLI Demo, Pricing
- CTA button: "Get Started" (accent color)

**Email Capture Form:**
- Input field with placeholder "Enter your work email"
- Submit button with arrow icon
- Success/error state messaging

**Feature Cards:**
- Icon (SVG, 48px)
- Title
- Description
- Hover: subtle glow and lift

**CLI Terminal:**
- Dark terminal window with title bar
- Mock terminal output with syntax highlighting
- Typing animation for demo effect

**Pricing Cards:**
- Tier name and price
- Feature checklist with checkmarks
- CTA button
- Popular tier highlighted with accent border

## 3. Functionality Specification

### Core Features

1. **Email Capture & CTA Conversion**
   - Form validation (email format check)
   - Success message on submission
   - Error styling for invalid input
   - All CTAs scroll to email form

2. **Feature Highlights**
   - 6 key features displayed in card grid
   - Icons with descriptions
   - Hover interactions

3. **CLI Code Demonstration**
   - Animated terminal showing installation and basic commands
   - Typing effect on scroll into view
   - Syntax-highlighted output

4. **Pricing Comparison**
   - Three tiers: Starter, Pro (featured), Enterprise
   - Price display with feature lists
   - "Most Popular" badge on Pro tier
   - CTA buttons for each tier

### User Interactions
- Smooth scroll navigation
- Form validation feedback
- Terminal typing animation (triggered once on scroll)
- Card hover effects

### Edge Cases
- Email validation with feedback
- Empty state handling for form
- Mobile touch interactions

## 4. Content

### Hero
- Headline: "Secure Every Connection. Zero Trust."
- Subheadline: "CipherGuard verifies every user, device, and request across your infrastructure. Modern security for the distributed enterprise."

### Features
1. **Microsegmentation** - Isolate workloads with fine-grained policy controls
2. **Identity Verification** - Multi-factor authentication for every access attempt
3. **Encrypted Tunneling** - WireGuard-based VPN with automatic key rotation
4. **Threat Detection** - AI-powered anomaly detection and real-time alerts
5. **Audit Logging** - Immutable logs for compliance and forensics
6. **API First** - RESTful APIs for seamless integration

### CLI Demo
```
$ cipherguard init --org acme-corp
✓ Organization configured

$ cipherguard connect --device laptop-001
✓ Secure tunnel established
   Endpoint: 10.0.0.1:51820
   Protocol: WireGuard

$ cipherguard policy list
┌─────────────────────────────────────┐
│  WORKLOADS     │  STATUS  │  TIER   │
├─────────────────────────────────────┤
│  db-primary    │  ●       │  gold  │
│  api-server    │  ●       │  silver│
│  worker-1      │  ●       │  bronze│
└─────────────────────────────────────┘
```

### Pricing
- **Starter:** Free - 5 devices, basic features
- **Pro:** $29/mo - Unlimited devices, advanced features, priority support
- **Enterprise:** Custom - SLA, dedicated support, on-prem deployment

## 5. Acceptance Criteria

- [ ] Page loads without errors
- [ ] All navigation links scroll smoothly to sections
- [ ] Email form validates input and shows feedback
- [ ] CLI demo types out when scrolled into view
- [ ] Pricing cards display correctly with "Most Popular" on Pro
- [ ] Responsive layout works on mobile (single column)
- [ ] Hover effects work on interactive elements
- [ ] No external dependencies except CDN fonts