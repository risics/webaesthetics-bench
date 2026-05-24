# Contract Signing Page Specification

## Project Overview
- **Project name**: E-Contract Signing System
- **Type**: Single-page web application (index.html)
- **Core functionality**: Multi-step contract signing workflow with terms reading, key info review, signature capture, and stamp confirmation
- **Target users**: Individuals signing legal/financial contracts electronically

## UI/UX Specification

### Layout Structure
- **Container**: Centered card layout, max-width 900px, full viewport height
- **Header**: Fixed top bar with contract title and step indicator
- **Main content**: Step-specific content area
- **Footer**: Navigation buttons (Previous/Next/Submit)

### Visual Design

#### Color Palette
- **Primary**: `#1a1a2e` (deep navy) - headers, primary buttons
- **Secondary**: `#16213e` (dark blue) - sidebar, accents
- **Accent**: `#e94560` (coral red) - highlights, active states, progress
- **Background**: `#f8f9fa` (off-white) - page background
- **Card Background**: `#ffffff` (white)
- **Text Primary**: `#1a1a2e` (deep navy)
- **Text Secondary**: `#6c757d` (gray)
- **Success**: `#28a745` (green)
- **Border**: `#dee2e6` (light gray)

#### Typography
- **Font Family**: 'Noto Sans SC' for Latin, fallback to system sans-serif
- **Headings**: 24px (h1), 20px (h2), 16px (h3)
- **Body**: 14px
- **Small**: 12px
- **Line height**: 1.6

#### Spacing System
- **Base unit**: 8px
- **Card padding**: 32px
- **Section margin**: 24px
- **Element gap**: 16px
- **Button padding**: 12px 24px

### Components

#### Step Indicator
- Horizontal step bar with 4 steps
- States: completed (checkmark, green), active (accent color, pulsing), pending (gray)
- Step labels: "Terms", "Details", "Sign", "Confirm"

#### Terms Reading Section (Step 1)
- Scrollable contract text container (400px height)
- Progress bar showing read progress
- Checkbox for "I have read and agree to the terms"
- Minimum scroll requirement (100%) before checkbox enabled

#### Key Information Section (Step 2)
- Form fields: Party A (read-only), Party B (editable), Contract Title (read-only), Amount (editable), Date (date picker)
- Editable fields have subtle border highlight on focus
- Validation indicators

#### Signature Section (Step 3)
- Canvas area (500px × 200px) with dotted border
- "Clear" button to reset signature
- Touch/mouse drawing support
- Smooth bezier curve rendering

#### Stamp Confirmation Section (Step 4)
- Preview of all entered data
- Stamp/seal graphic placeholder
- Large "Sign & Submit" button
- Confirmation modal on submit

## Functionality Specification

### Core Features

#### Step 1: Terms Reading
- Display contract terms in scrollable container
- Track scroll position and calculate percentage
- Progress bar fills as user scrolls
- Checkbox disabled until 100% scroll
- "Next" button disabled until checkbox checked

#### Step 2: Key Information Review
- Display contract metadata (title, parties, amount, date)
- Party B name and amount fields are editable
- Date picker for contract date
- Real-time validation
- "Previous" and "Next" buttons

#### Step 3: Signature Capture
- HTML5 Canvas for signature drawing
- Mouse/touch event handling with smooth lines
- Clear button resets canvas
- Signature required before proceeding
- Line width: 2px, color: #1a1a2e

#### Step 4: Stamp & Submit
- Summary display of all contract info
- Animated stamp effect
- Submit button triggers confirmation modal
- "Confirm Submission" action

### User Interactions
- Step navigation via header dots or prev/next buttons
- Form validation before step advancement
- Canvas drawing with pressure-sensitive appearance
- Modal confirmation on final submit

### Edge Cases
- Prevent advancing without completing requirements
- Preserve signature when going back from step 3
- Handle touch devices properly
- Empty canvas validation

## Acceptance Criteria
1. Step indicator shows correct current step and allows navigation to completed steps only
2. Terms scroll progress updates in real-time
3. "I agree" checkbox stays disabled until terms fully read
4. Editable fields in step 2 accept input and validate
5. Signature canvas draws smooth lines with mouse and touch
6. Clear button erases signature completely
7. Step 4 shows accurate summary of all entered data
8. Submit button triggers confirmation modal
9. All 4 steps are navigable with proper validation
10. No external dependencies beyond Google Fonts