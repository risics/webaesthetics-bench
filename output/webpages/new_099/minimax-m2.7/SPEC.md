# Password Strength Checker & Generator - Specification

## 1. Project Overview

- **Project Name**: SecurePass Tool
- **Type**: Single-page web application (SPA)
- **Core Functionality**: A password utility toolkit featuring real-time strength analysis, characteristic validation, random password generation, and clipboard integration
- **Target Users**: Security-conscious users who need to evaluate and generate secure passwords

## 2. UI/UX Specification

### Layout Structure

- **Container**: Centered card layout, max-width 600px
- **Sections**:
  1. Header with title and subtitle
  2. Tab navigation (Checker / Generator)
  3. Password input area with visibility toggle
  4. Strength meter with animated bar
  5. Characteristic checklist
  6. Generated password display with copy button (in Generator tab)
  7. Options panel for password generation

### Responsive Breakpoints
- Mobile: < 480px (full-width with padding)
- Desktop: 480px+ (centered card)

### Visual Design

**Color Palette**:
- Background: `#0a0a0f` (deep space black)
- Card Background: `#12121a` (dark charcoal)
- Card Border: `#1e1e2e` (subtle border)
- Primary Accent: `#00ff88` (neon green)
- Secondary Accent: `#00d4ff` (electric cyan)
- Warning: `#ffaa00` (amber)
- Danger: `#ff4466` (coral red)
- Text Primary: `#e8e8f0` (off-white)
- Text Secondary: `#8888aa` (muted lavender)
- Strength Bar Colors:
  - Weak: `#ff4466`
  - Fair: `#ffaa00`
  - Good: `#00d4ff`
  - Strong: `#00ff88`

**Typography**:
- Font Family: `'JetBrains Mono', 'Fira Code', 'SF Mono', monospace`
- Title: 28px, weight 700
- Subtitle: 14px, weight 400
- Body: 14px, weight 400
- Labels: 12px, weight 500, uppercase, letter-spacing 1px

**Spacing System**:
- Card padding: 32px
- Section gap: 24px
- Element gap: 16px
- Inner padding: 12px

**Visual Effects**:
- Card: `box-shadow: 0 8px 32px rgba(0, 255, 136, 0.1)`
- Glow effect on strength bar (intensity matches strength)
- Smooth transitions: 0.3s ease for all interactive elements
- Strength bar animation: width transition 0.4s cubic-bezier(0.4, 0, 0.2, 1)

### Components

**Password Input**:
- Large monospace input field
- Eye icon toggle for visibility
- Clear button (X icon) when has content
- Focus state: green glow border

**Strength Meter**:
- Height: 8px, border-radius 4px
- Animated fill based on score
- Glow effect matching current strength color

**Characteristic Checklist**:
- Grid layout, 2 columns
- Each item: icon + label
- States: unchecked (muted), checked (accent color with checkmark)
- Criteria:
  - Minimum 8 characters
  - Contains uppercase letter (A-Z)
  - Contains lowercase letter (a-z)
  - Contains number (0-9)
  - Contains special character (!@#$%^&*...)
  - No repeated characters (3+ consecutive)

**Generator Tab Additional**:
- Password display field (read-only, styled)
- Copy button with success feedback
- Regenerate button
- Length slider (8-64 characters)
- Toggle options: Uppercase, Lowercase, Numbers, Symbols

**Copy Button States**:
- Default: Copy icon
- Hover: Scale 1.05, brighter
- Success: Checkmark icon, green, 1.5s then revert

## 3. Functionality Specification

### Password Strength Checker

**Scoring Algorithm** (0-100 points):
- Length scoring:
  - 8-11 chars: +10 points
  - 12-15 chars: +20 points
  - 16-19 chars: +30 points
  - 20+ chars: +40 points
- Character variety:
  - Uppercase: +15 points
  - Lowercase: +15 points
  - Numbers: +15 points
  - Symbols: +20 points
- Bonus:
  - Mixed case variations: +5 points
  - Contains numbers and symbols: +5 points

**Strength Levels**:
- 0-25: Weak (red) - "Weak - Easily guessed"
- 26-50: Fair (amber) - "Fair - Could be stronger"
- 51-75: Good (cyan) - "Good - Reasonable security"
- 76-100: Strong (green) - "Strong - Excellent security"

**Validation Rules** (for checklist):
- Min 8 characters
- Has uppercase (A-Z)
- Has lowercase (a-z)
- Has number (0-9)
- Has symbol (!@#$%^&*()_+-=[]{}|;:,.<>?)
- No 3+ consecutive repeated characters

### Password Generator

**Generation Options**:
- Length: 8-64 (default: 16)
- Include uppercase: default ON
- Include lowercase: default ON
- Include numbers: default ON
- Include symbols: default ON

**Generation Logic**:
- Use crypto.getRandomValues() for secure randomness
- Ensure at least one character from each enabled category
- Shuffle using Fisher-Yates algorithm
- Fill remaining length with random chars from enabled sets

### Copy Functionality
- Use Clipboard API (navigator.clipboard.writeText)
- Show success indicator for 1.5 seconds
- Fallback to execCommand for older browsers

### Tab Switching
- Smooth transition between Checker and Generator tabs
- Preserve state when switching (password input, generated password)

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with neon green/cyan accents renders correctly
- [ ] Password input has visible toggle and clear buttons
- [ ] Strength meter animates smoothly on input
- [ ] Checklist items toggle with animation
- [ ] Copy button shows success state feedback
- [ ] Tab switching is smooth with no flicker
- [ ] Generator length slider works and shows current value

### Functional Checkpoints
- [ ] Real-time strength calculation updates as user types
- [ ] All 6 checklist items correctly validate
- [ ] Generated password meets selected criteria
- [ ] Copy to clipboard works in modern browsers
- [ ] Tab state preserved when switching
- [ ] Password visibility toggle works
- [ ] Clear button resets input and strength display

### Edge Cases
- [ ] Empty input shows no strength bar
- [ ] Very long passwords (>64 chars) still render correctly
- [ ] All special symbols are accepted
- [ ] Mobile touch interactions work properly
