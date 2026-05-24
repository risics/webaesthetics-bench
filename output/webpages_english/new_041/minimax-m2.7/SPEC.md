# Multi-Step Registration Page Specification

## 1. Project Overview

- **Project Name**: Multi-Step Registration Form
- **Project Type**: Single-page web application (HTML/CSS/JS)
- **Core Functionality**: A stepped registration wizard with real-time validation, email verification, and confirmation
- **Target Users**: New users signing up for a service

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────┐
│                    Header                        │
│              (Logo + Progress Steps)            │
├─────────────────────────────────────────────────┤
│                                                  │
│              Form Content Area                   │
│         (Step-specific content here)             │
│                                                  │
├─────────────────────────────────────────────────┤
│                    Footer                        │
│              (Navigation Buttons)               │
└─────────────────────────────────────────────────┘
```

- **Container Max Width**: 520px
- **Container Padding**: 48px
- **Background**: Linear gradient from #0f0c29 to #302b63 to #24243e
- **Overall Style**: Dark, modern, glass-morphism effect

### Visual Design

#### Color Palette
- **Primary**: `#6366f1` (Indigo - buttons, active states)
- **Primary Hover**: `#4f46e5`
- **Secondary**: `#22d3ee` (Cyan - accents, step indicators)
- **Success**: `#10b981` (Emerald - verification success)
- **Error**: `#ef4444` (Red - validation errors)
- **Background**: `#0f0c29` → `#302b63` → `#24243e` (Deep purple gradient)
- **Card Background**: `rgba(255, 255, 255, 0.08)` with blur
- **Text Primary**: `#f8fafc` (Slate 50)
- **Text Secondary**: `#94a3b8` (Slate 400)
- **Border**: `rgba(255, 255, 255, 0.1)`
- **Input Background**: `rgba(255, 255, 255, 0.05)`
- **Input Focus Border**: `#6366f1`

#### Typography
- **Font Family**: 'Inter', sans-serif (Google Fonts)
- **Heading (Step Title)**: 28px, weight 700, color #f8fafc
- **Subheading**: 14px, weight 400, color #94a3b8
- **Labels**: 14px, weight 500, color #f8fafc
- **Input Text**: 16px, weight 400, color #f8fafc
- **Button Text**: 14px, weight 600, uppercase tracking 0.5px
- **Error Text**: 12px, weight 500

#### Spacing System
- **Section Spacing**: 32px
- **Field Gap**: 24px
- **Element Gap**: 12px
- **Card Padding**: 40px
- **Border Radius (Card)**: 24px
- **Border Radius (Input)**: 12px
- **Border Radius (Button)**: 12px

#### Visual Effects
- **Card**: `backdrop-filter: blur(20px)`, `border: 1px solid rgba(255,255,255,0.1)`
- **Input Focus**: `box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.3)`
- **Button Hover**: `transform: translateY(-2px)`, `box-shadow: 0 8px 25px rgba(99, 102, 241, 0.4)`
- **Transitions**: All 300ms cubic-bezier(0.4, 0, 0.2, 1)
- **Step Indicator Animation**: Scale pulse on activation

### Components

#### Step Progress Indicator
- Horizontal bar with 4 step circles
- States: completed (checkmark + cyan fill), active (pulsing indigo border), upcoming (gray border)
- Step labels below: Account → Email → Verify → Complete
- Connecting lines between steps

#### Input Fields
- Height: 52px
- Padding: 0 16px
- States: default, focused (indigo glow), valid (green checkmark icon), error (red border + message)
- Left icon for each input (user, mail, lock icons)
- Password field has show/hide toggle

#### Verification Code Input
- 6 separate boxes, 56px × 56px each
- Auto-focus to next box on entry
- Paste support for full code
- Resend code timer (60 seconds)

#### Buttons
- **Primary (Next/Verify)**: Full width, 52px height, indigo background
- **Secondary (Back)**: Transparent with border, 52px height
- **Resend Code**: Text button, cyan color

#### Success Animation
- Large checkmark circle with confetti burst
- Scale-in animation with bounce easing

## 3. Functionality Specification

### Steps Overview

#### Step 1: Account Information
- **Fields**:
  - Full Name (text, required, min 2 chars)
  - Email (email, required, valid format)
  - Password (password, required, min 8 chars, complexity: upper+lower+number)
  - Confirm Password (password, required, must match)
- **Validation**: Real-time on blur, re-validate on input after first error
- **Icons**: User, Mail, Lock, Lock (for confirm)

#### Step 2: Email Verification
- **Display**: Shows entered email (masked: j***@gmail.com)
- **Code Input**: 6 digit verification code
- **Timer**: 60 second countdown to resend
- **Resend**: Updates timer, shows "Code resent" feedback
- **Validation**: Must be exactly 6 digits

#### Step 3: Personal Details
- **Fields**:
  - Phone Number (tel, optional, format validation)
  - Date of Birth (date, optional, must be 18+)
  - Country (select, optional, populated list)
- **Validation**: Real-time, all optional but must be valid if filled

#### Step 4: Registration Complete
- **Success Message**: "Welcome to the club, [Name]!"
- **Subtext**: "Your account has been created successfully."
- **Animation**: Checkmark with confetti
- **CTA Button**: "Go to Dashboard" (disabled, shows "Creating account..." initially)

### User Interactions and Flows

1. **Step Progression**:
   - Click "Next" → Validate current step → If valid, advance
   - Click "Back" → Go to previous step (preserve data)
   - Click step indicator → Only if step already completed (navigation)

2. **Field Validation Flow**:
   - On blur: Validate field, show error/success
   - On input (if error shown): Re-validate
   - On step change: Validate all fields before proceeding

3. **Verification Code Flow**:
   - On step 2: "Send Code" button initiates 60s timer
   - Auto-generate mock code (for demo: always "123456")
   - On paste: Fill all 6 boxes
   - On 6 digits entered: Auto-verify

4. **Completion Flow**:
   - Show success state
   - After 2 seconds, enable "Go to Dashboard" button

### Data Handling
- All data stored in JavaScript object
- No actual backend (mock verification)
- Data persists across step navigation
- Passwords not stored (just validated)

### Edge Cases
- **Empty step submit**: Show all errors, scroll to first error
- **Invalid email format**: Specific error message
- **Password mismatch**: "Passwords do not match"
- **Password too weak**: "Must contain uppercase, lowercase, and number"
- **Expired timer**: "Code expired. Resend to get new code."
- **Wrong verification code**: "Invalid code. Please try again."
- **Step navigation with errors**: Prevent advance

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark gradient background with glass-morphism card
- [ ] 4 step indicators visible and properly styled
- [ ] Smooth transitions between steps (slide animation)
- [ ] All input fields have icons and proper focus states
- [ ] Error messages appear below fields with red styling
- [ ] Success checkmarks appear when fields are valid
- [ ] Verification code boxes are evenly spaced and auto-focus
- [ ] Final success screen shows animated checkmark with confetti

### Functional Checkpoints
- [ ] Cannot proceed to next step without filling required fields
- [ ] Email format is validated (e.g., must have @ and domain)
- [ ] Password shows specific errors for missing uppercase/lowercase/number
- [ ] Password confirmation must match
- [ ] Verification code accepts only digits
- [ ] Resend code button is disabled during timer countdown
- [ ] Back button preserves all entered data
- [ ] Confetti animation plays on final step
- [ ] All buttons have hover/active states

### Technical Checkpoints
- [ ] Single HTML file with inline CSS and JS
- [ ] No external dependencies except Google Fonts
- [ ] Responsive down to 375px width
- [ ] No console errors
- [ ] Smooth 60fps animations