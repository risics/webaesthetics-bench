# Zero Trust Security Tool - Marketing Landing Page Specification

## 1. Project Overview

**Project Name:** ShieldGuard - Zero Trust Security CLI Tool
**Type:** Marketing Landing Page (Single Page Application)
**Core Functionality:** Convert visitors via email capture, showcase security features, demonstrate CLI usage, present pricing tiers
**Target Users:** DevOps engineers, security professionals, CTOs, and IT decision-makers

---

## 2. UI/UX Specification

### Layout Structure

**Header/Navigation**
- Fixed top navigation bar (height: 64px)
- Logo on left (ShieldGuard text + shield icon)
- Nav links: Features, CLI Demo, Pricing, Docs
- CTA button: "Get Started Free"
- Mobile: Hamburger menu at 768px breakpoint

**Hero Section**
- Full viewport height minus header
- Two-column layout: Left (headline + subtext + email form), Right (abstract security visualization)
- Background: Dark gradient with subtle grid pattern overlay

**Features Section**
- Section padding: 120px vertical
- 3-column grid for feature cards (2-column tablet, 1-column mobile)
- 6 feature cards total

**CLI Demo Section**
- Split layout: Left side explanation, right side terminal window
- Terminal window with realistic CLI interface
- Syntax highlighted code blocks
- Interactive tab switching for different commands

**Pricing Section**
- 3-tier pricing cards (Starter, Pro, Enterprise)
- Middle card (Pro) highlighted as "Most Popular"
- Feature comparison list in each card
- Toggle for monthly/annual billing

**Footer**
- Multi-column layout with links
- Newsletter signup
- Social media icons
- Copyright and legal links

### Responsive Breakpoints
- Desktop: 1200px+
- Tablet: 768px - 1199px
- Mobile: < 768px

### Visual Design

**Color Palette**
- Primary: `#0A0F1C` (Deep Navy - main background)
- Secondary: `#141B2D` (Card backgrounds)
- Accent Primary: `#00D4FF` (Cyan - primary actions, highlights)
- Accent Secondary: `#7C3AED` (Purple - secondary highlights)
- Accent Tertiary: `#10B981` (Emerald - success states)
- Text Primary: `#F8FAFC` (White)
- Text Secondary: `#94A3B8` (Muted gray)
- Border: `#1E293B` (Subtle borders)
- Error: `#EF4444` (Red)

**Typography**
- Font Family: `"JetBrains Mono", "Fira Code", monospace` for headings/code
- Font Family: `"Inter", -apple-system, sans-serif` for body text
- Heading 1: 56px/64px (desktop), 36px/44px (mobile)
- Heading 2: 40px/48px (desktop), 28px/36px (mobile)
- Heading 3: 24px/32px
- Body: 16px/24px
- Small: 14px/20px
- Code: 14px/22px

**Spacing System**
- Base unit: 4px
- XS: 8px, SM: 16px, MD: 24px, LG: 32px, XL: 48px, 2XL: 64px, 3XL: 96px, 4XL: 128px

**Visual Effects**
- Card shadows: `0 4px 24px rgba(0, 0, 0, 0.4)`
- Glow effects on accent elements: `0 0 40px rgba(0, 212, 255, 0.15)`
- Gradient overlays: Linear gradients at 135deg
- Subtle noise texture overlay on backgrounds
- Animated gradient borders on hover states
- Glassmorphism effect on cards: `backdrop-filter: blur(12px); background: rgba(20, 27, 45, 0.8)`

### Components

**Navigation**
- Default: Transparent background
- Scrolled: Glassmorphism background
- Links: Hover underline animation (cyan accent)
- CTA Button: Filled cyan with glow on hover

**Email Capture Form**
- Input field: Dark background, cyan border on focus
- Submit button: Cyan background, scale 1.02 on hover
- Success state: Green checkmark + "Welcome aboard!" message
- Error state: Red border + error message below

**Feature Cards**
- Icon at top (48px, cyan color)
- Title (H3)
- Description paragraph
- Hover: Subtle lift (translateY -4px) + glow border

**CLI Terminal**
- Window chrome: Three dots (red, yellow, green)
- Tab bar for command categories
- Code area with syntax highlighting
- Prompt character: `>` in cyan
- Output text in gray/white

**Pricing Cards**
- Header with plan name + price
- Feature list with checkmarks
- CTA button
- Popular badge on middle card
- Hover: Border glow animation

**Buttons**
- Primary: Cyan background, dark text
- Secondary: Transparent with cyan border
- Hover: Scale 1.02 + glow
- Active: Scale 0.98
- Disabled: 50% opacity, no pointer

---

## 3. Functionality Specification

### Core Features

**1. Email Capture & CTA Conversion**
- Email validation (proper format)
- Form submission with visual feedback
- Success: Animated checkmark, message display
- Error: Shake animation, error message
- Store email in localStorage (simulated backend)

**2. Navigation**
- Smooth scroll to sections
- Active section highlighting
- Mobile menu toggle
- Sticky header with background change on scroll

**3. Feature Showcase**
- 6 features with icons and descriptions
- Scroll-triggered fade-in animations
- Hover interactions on cards

**4. CLI Code Demonstration**
- 4 command tabs: Auth, Scan, Policy, Report
- Each tab shows realistic CLI commands
- Syntax highlighting for commands
- Copy-to-clipboard functionality
- Output display for each command

**5. Pricing Section**
- Monthly/Annual toggle (annual shows 20% discount)
- 3 pricing tiers with feature lists
- Popular tier highlighted
- CTA buttons for each tier

### User Interactions and Flows

**Hero Email Signup Flow:**
1. User enters email
2. Click "Get Early Access" or press Enter
3. Validate email format
4. If invalid: Show error with shake animation
5. If valid: Show loading state (500ms), then success state
6. Display "Welcome aboard!" with checkmark

**CLI Demo Interaction:**
1. User clicks tab to switch command category
2. Terminal content updates with smooth transition
3. User can click "Copy" to copy command to clipboard
4. Show "Copied!" toast notification

**Pricing Toggle:**
1. User clicks Monthly/Annual toggle
2. Prices animate (number transition)
3. Annual shows original price struck through

### Edge Cases
- Empty email submission: Show "Email is required" error
- Invalid email: Show "Please enter a valid email" error
- Already subscribed (localStorage check): Show "You're already on the list!"
- Copy to clipboard fails: Show fallback message

---

## 4. Feature List

### Features Section Content
1. **Zero Trust Architecture** - Every request verified, no implicit trust
2. **Real-time Threat Detection** - AI-powered anomaly detection
3. **End-to-end Encryption** - Military-grade AES-256 encryption
4. **Multi-cloud Support** - AWS, Azure, GCP, and hybrid
5. **Compliance Ready** - SOC2, HIPAA, GDPR, PCI-DSS
6. **CLI-first Design** - Full-featured command-line interface

### CLI Demo Commands

**Auth Tab:**
```
shieldguard auth login
shieldguard auth token --expires 24h
shieldguard auth verify --token $TOKEN
```

**Scan Tab:**
```
shieldguard scan --target vault.internal
shieldguard scan --full --report json
shieldguard scan --watch
```

**Policy Tab:**
```
shieldguard policy create --name block-tor
shieldguard policy list
shieldguard policy apply --env production
```

**Report Tab:**
```
shieldguard report generate --period 30d
shieldguard report export --format pdf
shieldguard report schedule --daily 09:00
```

### Pricing Tiers

**Starter (Free)**
- 1 project
- 1,000 scans/month
- Community support
- Basic features

**Pro ($49/mo or $470/yr)**
- 10 projects
- 100,000 scans/month
- Priority support
- Advanced threat detection
- API access

**Enterprise (Custom)**
- Unlimited projects
- Unlimited scans
- Dedicated support
- Custom integrations
- SLA guarantee
- On-premise option

---

## 5. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with cyan/purple accents renders correctly
- [ ] Hero section fills viewport with proper alignment
- [ ] Feature cards display in responsive grid
- [ ] CLI terminal has realistic window chrome
- [ ] Pricing cards show proper hierarchy with highlighted popular tier
- [ ] All fonts load correctly (JetBrains Mono, Inter)
- [ ] Animations are smooth at 60fps
- [ ] Mobile responsive at all breakpoints

### Functional Checkpoints
- [ ] Email form validates and shows success/error states
- [ ] Navigation smooth scrolls to sections
- [ ] CLI tabs switch content correctly
- [ ] Copy button works and shows toast
- [ ] Pricing toggle switches between monthly/annual
- [ ] Mobile hamburger menu opens/closes
- [ ] All hover states work
- [ ] No console errors

### Performance Checkpoints
- [ ] Page loads in under 3 seconds
- [ ] No layout shifts during load
- [ ] Animations don't cause jank
