# Multi-Step Registration Page Specification

## 1. Project Overview

- **Project Name**: StepRegister
- **Type**: Single-page web application (registration form)
- **Core Functionality**: A multi-step user registration system with real-time validation, email verification, and step-by-step progression
- **Target Users**: New users who want to create an account

## 2. UI/UX Specification

### Layout Structure

- **Container**: Centered card layout, max-width 520px, floating on subtle gradient background
- **Header**: Progress indicator showing current step (1-4)
- **Content Area**: Dynamic form content based on current step
- **Footer**: Navigation buttons (Previous/Next/Submit)

### Visual Design

**Color Palette**:
- Background: `#0f0f1a` (deep navy black)
- Card Background: `#1a1a2e` (dark navy)
- Primary Accent: `#e94560` (vibrant coral red)
- Secondary Accent: `#0f3460` (deep blue)
- Success: `#00d9a5` (mint green)
- Error: `#ff6b6b` (soft red)
- Text Primary: `#ffffff`
- Text Secondary: `#a0a0b0`
- Input Background: `#252540`
- Input Border: `#3a3a5c`
- Input Focus Border: `#e94560`

**Typography**:
- Font Family: `'Outfit', sans-serif` (Google Fonts)
- Headings: 28px bold
- Subheadings: 14px medium
- Body: 16px regular
- Input Labels: 13px medium, uppercase, letter-spacing 1px
- Error Messages: 12px regular

**Spacing System**:
- Card Padding: 48px
- Section Gap: 32px
- Input Gap: 20px
- Button Gap: 16px

**Visual Effects**:
- Card: `box-shadow: 0 25px 50px rgba(0, 0, 0, 0.5), 0 0 100px rgba(233, 69, 96, 0.1)`
- Inputs: `transition: all 0.3s ease`
- Buttons: `transform: translateY(0)`, hover `translateY(-2px)`
- Step transitions: Slide animation with fade (0.4s ease)
- Floating particles in background (CSS only)

### Components

**Progress Indicator**:
- 4 circular nodes connected by lines
- Active node: Filled with primary accent, pulsing glow
- Completed node: Filled with success color, checkmark icon
- Inactive node: Border only, dimmed

**Input Fields**:
- Height: 52px
- Border-radius: 12px
- Floating labels that animate on focus
- Icon prefix for each input
- Validation states: normal, valid (green border + checkmark), error (red border + message)

**Buttons**:
- Primary (Next/Submit): Full width, 52px height, primary accent background, hover glow effect
- Secondary (Previous): Ghost style, transparent with border
- Disabled: 50% opacity, no hover effects

**Verification Code Input**:
- 6 separate digit boxes (60px × 60px each)
- Auto-focus to next box on input
- Paste support for full code

**Success Screen**:
- Animated checkmark with confetti effect
- Welcome message with username
- "Go to Login" button

## 3. Functionality Specification

### Steps

**Step 1 - Account Credentials**:
- Email address (required, valid email format)
- Password (required, min 8 chars, must include uppercase, lowercase, number)
- Confirm password (must match)

**Step 2 - Personal Information**:
- Username (required, 3-20 chars, alphanumeric + underscore)
- Full name (required, 2-50 chars)
- Phone number (optional, valid phone format)

**Step 3 - Email Verification**:
- 6-digit verification code
- "Send Code" button with 60-second countdown timer
- Code expires after 10 minutes
- Auto-verify on complete input

**Step 4 - Confirmation**:
- Summary of entered information (email, username, name)
- Terms of service checkbox (required)
- Submit registration button

### Validation Rules

**Email**:
- Regex: `^[^\s@]+@[^\s@]+\.[^\s@]+$`
- Real-time validation on blur and change

**Password**:
- Min 8 characters
- At least 1 uppercase letter
- At least 1 lowercase letter
- At least 1 number
- Strength indicator (weak/medium/strong)

**Confirm Password**:
- Must match password exactly

**Username**:
- 3-20 characters
- Only alphanumeric and underscore
- Must be unique (simulated check)

**Full Name**:
- 2-50 characters
- Letters, spaces, hyphens, apostrophes only

**Phone** (optional):
- International format support

### User Interactions

- Tab navigation between fields
- Enter key advances to next field/step
- Click on step indicator to navigate (if previous steps valid)
- Real-time validation feedback
- Shake animation on invalid submit

### Data Handling

- Form data stored in memory object
- No actual backend (simulated verification)
- Verification code generated randomly (6 digits)
- Success state after all validations pass

### Edge Cases

- Prevent navigation to step 3 without valid steps 1-2
- Disable "Send Code" during countdown
- Handle paste events for verification code
- Clear errors on field modification
- Maintain form data when going back

## 4. Acceptance Criteria

- [ ] Progress indicator shows correct step and allows navigation to completed steps
- [ ] All validation rules work correctly with appropriate error messages
- [ ] Password strength indicator updates in real-time
- [ ] Verification code countdown timer works (60 seconds)
- [ ] Step transitions are smooth with animations
- [ ] All buttons have proper hover/active states
- [ ] Success screen displays with animation after registration
- [ ] Form is fully responsive on mobile devices
- [ ] All inputs have proper focus states and accessibility
- [ ] No console errors
