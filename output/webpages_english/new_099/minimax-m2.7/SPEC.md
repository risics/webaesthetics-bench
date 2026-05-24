# Cryptographic Toolkit - Password Strength Checker & Generator

## Project Overview
- **Project name**: Password Fortress
- **Type**: Single-page web application (SPA)
- **Core functionality**: Real-time password strength analysis, characteristic validation, secure password generation, and clipboard integration
- **Target users**: Security-conscious users, developers, IT professionals who need to evaluate and generate strong passwords

## UI/UX Specification

### Layout Structure
- **Container**: Centered max-width 900px container with generous padding
- **Header**: Full-width hero section with gradient mesh background, toolkit branding
- **Main Sections**:
  1. Password Input Section (dominant, top area)
  2. Strength Meter Section (visual bar with percentage)
  3. Characteristic Validation Grid (checkbox matrix)
  4. Password Generator Section (configurable options)
  5. Action Bar (copy button, regenerate)
- **Responsive Breakpoints**:
  - Mobile: < 640px (single column, stacked layout)
  - Tablet: 640px - 1024px (two-column grid for characteristics)
  - Desktop: > 1024px (full layout, side-by-side panels)

### Visual Design

#### Color Palette
- **Background**: `#0a0e17` (deep space black)
- **Surface**: `#111827` (carbon gray)
- **Surface Elevated**: `#1f2937` (slate)
- **Border**: `#374151` (zinc-700)
- **Text Primary**: `#f9fafb` (zinc-50)
- **Text Secondary**: `#9ca3af` (zinc-400)
- **Accent Cyan**: `#06b6d4` (cyan-500)
- **Accent Purple**: `#8b5cf6` (violet-500)
- **Strength Weak**: `#ef4444` (red-500)
- **Strength Fair**: `#f97316` (orange-500)
- **Strength Good**: `#eab308` (yellow-500)
- **Strength Strong**: `#22c55e` (green-500)
- **Strength Excellent**: `#06b6d4` (cyan-500) with glow effect

#### Typography
- **Font Family**: `"JetBrains Mono", "Fira Code", "Consolas", monospace`
- **Heading**: 2.5rem, weight 700, letter-spacing -0.02em
- **Subheading**: 1.25rem, weight 600
- **Body**: 0.95rem, weight 400
- **Monospace Input**: 1.5rem for password display, letter-spacing 0.05em

#### Spacing System
- **Base unit**: 4px
- **Component padding**: 24px (6 units)
- **Section gaps**: 32px (8 units)
- **Grid gaps**: 16px (4 units)
- **Border radius**: 12px for cards, 8px for inputs, 6px for buttons

#### Visual Effects
- **Card shadows**: `0 4px 24px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.05)`
- **Glow effects**: Strength meter has animated pulse glow when strong/excellent
- **Gradient accents**: Purple-to-cyan diagonal gradient on borders and highlights
- **Background mesh**: Animated gradient mesh in header (subtle movement)
- **Transitions**: All interactive elements have 200ms ease-out transitions

### Components

#### Password Input Field
- Large monospace input with obscured text by default (toggle visibility)
- Eye icon button to show/hide password
- Clear button when password is present
- Animated border glow based on strength
- States: empty (neutral), typing (animated border), strong (glow effect)

#### Strength Meter Bar
- Horizontal bar with 4 segments (weak/fair/good/strong/excellent)
- Fill animation with liquid-like effect
- Percentage display with animated counter
- Label text changes: "WEAK" → "FAIR" → "GOOD" → "STRONG" → "EXCELLENT"
- Character count and bit strength display

#### Characteristic Validation Grid
- 3x3 grid of criteria indicators
- Each indicator: icon + label + status icon (check/x)
- Criteria:
  1. Minimum 8 characters
  2. Contains uppercase letters
  3. Contains lowercase letters
  4. Contains numbers
  5. Contains special characters (!@#$%^&*)
  6. No common patterns (123, abc, qwerty)
  7. No sequential characters
  8. No repeated characters (3+ times)
  9. Entropy > 50 bits

#### Password Generator Panel
- Length slider (8-64 characters) with numeric display
- Toggles for: Uppercase, Lowercase, Numbers, Symbols
- Preset buttons: "PIN Code" (6 numeric), "Phrase" (4 words), "Random" (all types)
- Generate button with dice icon
- Generated password display field (separate from checker)

#### Copy Button
- Large prominent button
- Shows "Copied!" state for 2 seconds with checkmark
- Falls back to select-all fallback for older browsers

## Functionality Specification

### Core Features

#### 1. Real-time Password Strength Detection
- Analyze password on every keystroke (debounced 100ms)
- Calculate entropy based on character pool and length
- Assign overall score: 0-20 WEAK, 21-40 FAIR, 41-60 GOOD, 61-80 STRONG, 81-100 EXCELLENT
- Update UI immediately with smooth animations

#### 2. Password Characteristic Validation
- Check 9 distinct characteristics
- Display validation status with icons (✓ green, ✗ red)
- Calculate "strength profile" - which aspects are strong/weak
- Provide specific feedback messages

#### 3. Password Generation
- Cryptographically secure random generation (crypto.getRandomValues)
- Configurable character sets
- Real-time preview as options change
- One-click regenerate
- Length: 8-64 characters

#### 4. Clipboard Integration
- Copy to clipboard using modern API
- Visual feedback on success
- Fallback for older browsers
- Clear visual confirmation

### User Interactions and Flows
1. User types password → real-time strength update → characteristic checks light up
2. User adjusts generator settings → password updates automatically
3. User clicks generate → new password created → can copy
4. User clicks copy → password in clipboard → confirmation shown

### Data Handling
- All processing client-side (no data transmitted)
- No storage or persistence (session only)
- Passwords never logged or stored

### Edge Cases
- Empty password: Show neutral state, all indicators off
- Very long passwords (>128 chars): Cap entropy calculation
- Paste very long password: Truncate display, show "too long" warning
- Copy failure: Show error message, suggest manual select

## Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with cyan/purple accent gradient is visible
- [ ] Password input is large and prominent with monospace font
- [ ] Strength meter bar animates smoothly
- [ ] Characteristic grid shows 9 items with icons
- [ ] Generator section has visible length slider
- [ ] Copy button shows success state
- [ ] Responsive layout works on mobile

### Functional Checkpoints
- [ ] Typing password updates strength in real-time
- [ ] All 9 characteristics correctly identify pass/fail
- [ ] Generated password matches selected options
- [ ] Copy button places password in clipboard
- [ ] Toggle visibility works for both input fields
- [ ] Length slider updates generated password
- [ ] Presets generate appropriate passwords (PIN: 6 digits, Phrase: 4 words)

### Technical Checkpoints
- [ ] Single index.html file with all CSS/JS inline
- [ ] No external dependencies except CDN
- [ ] No build tools or package managers used
- [ ] Works in modern browsers (Chrome, Firefox, Safari, Edge)