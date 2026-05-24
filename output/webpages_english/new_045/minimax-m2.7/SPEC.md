# Expense Reimbursement Management System - Specification

## 1. Project Overview
- **Project Name**: ExpenseFlow
- **Type**: Single-page web application (SPA)
- **Core Functionality**: Employee expense reimbursement application with dynamic line items, file uploads, approval workflow visualization, and draft persistence
- **Target Users**: Employees submitting expenses, managers approving requests

## 2. UI/UX Specification

### Layout Structure
- **Header**: Fixed top bar with logo, title "ExpenseFlow", and user info
- **Main Content**: Two-column layout on desktop
  - Left column (60%): Application form with expense line items
  - Right column (40%): Approval workflow visualization
- **Footer**: Minimal footer with save draft / submit buttons
- **Responsive**: Single column on mobile (<768px)

### Visual Design
- **Color Palette**:
  - Primary: `#1a1a2e` (deep navy)
  - Secondary: `#16213e` (dark blue)
  - Accent: `#0f3460` (medium blue)
  - Highlight: `#e94560` (coral red)
  - Success: `#00d9a5` (mint green)
  - Warning: `#f39c12` (amber)
  - Background: `#f8f9fc` (light gray)
  - Card Background: `#ffffff`
  - Text Primary: `#1a1a2e`
  - Text Secondary: `#6c757d`

- **Typography**:
  - Headings: 'Outfit', sans-serif (weights: 600, 700)
  - Body: 'DM Sans', sans-serif (weights: 400, 500)
  - Monospace (amounts): 'JetBrains Mono', monospace

- **Spacing System**: Base 8px, scale: 8, 16, 24, 32, 48, 64px
- **Border Radius**: Cards: 12px, Inputs: 8px, Buttons: 8px
- **Shadows**:
  - Card: `0 4px 20px rgba(26, 26, 46, 0.08)`
  - Hover: `0 8px 30px rgba(26, 26, 46, 0.12)`
  - Node glow: `0 0 20px rgba(0, 217, 165, 0.3)`

### Components

#### Header
- Logo icon (SVG wallet/money icon)
- App title "ExpenseFlow" in Outfit font
- User avatar circle with initials

#### Application Form Card
- Section title "Expense Application"
- Reference number field (auto-generated, read-only)
- Department dropdown
- Purpose/description textarea
- Date applied (auto-filled, read-only)

#### Expense Line Items Table
- Columns: Description, Category, Amount, Receipt, Action
- "Add Line Item" button with + icon
- Each row has:
  - Description: text input
  - Category: dropdown (Travel, Meals, Supplies, Equipment, Software, Training, Other)
  - Amount: number input with $ prefix
  - Receipt: file upload button (shows filename when uploaded)
  - Delete button (trash icon)
- Minimum 1 row always present
- Total amount display at bottom

#### File Upload Area
- Dashed border dropzone
- "Drag & drop or click to upload" text
- Accepted formats: JPG, PNG, PDF
- Multiple file support
- File list with remove buttons

#### Approval Workflow Visualization
- Vertical timeline with connected nodes
- Nodes: Draft → Submitted → Manager Review → Finance Review → Approved/Rejected
- Each node shows:
  - Status icon (circle with checkmark/clock/X)
  - Node title
  - Timestamp (or "Pending" if not reached)
- Current node highlighted with glow effect
- Lines connecting nodes (dashed for pending, solid for completed)

#### Action Buttons
- "Save Draft" button (secondary style)
- "Submit Application" button (primary style)
- Buttons fixed at bottom of form

### States
- **Draft**: Default state, editable, workflow shows "Draft" active
- **Submitted**: Locked form, workflow advances
- **Hover**: Subtle lift and shadow increase
- **Focus**: Accent border on inputs
- **Disabled**: Reduced opacity (0.6), no interactions

## 3. Functionality Specification

### Core Features

#### Expense Line Items
- Add new row on "Add Line Item" click
- Delete row with confirmation for rows with data
- Auto-calculate total when amounts change
- Validation: Description required, Amount > 0

#### File Upload
- Click or drag-drop to upload
- Preview for images, filename display for PDF
- Store files in localStorage as base64 (for demo)
- Max 5MB per file, max 10 files total

#### Draft Saving
- Auto-save every 30 seconds
- Manual "Save Draft" button
- Persist to localStorage:
  - All form fields
  - Line items array
  - Uploaded files (base64)
  - Workflow status
- Load draft on page open if exists

#### Application Submission
- Validate all required fields
- Show confirmation modal
- Update workflow status to "Submitted"
- Lock form after submission

#### Approval Workflow Visualization
- Animated progression on state change
- Node states: pending (gray), active (highlight), completed (success), rejected (red)
- Pulse animation on active node
- Sequential reveal animation on submission

### User Interactions
- Tab navigation through form fields
- Enter key adds new line item (when in Amount field)
- Escape key cancels file upload dialog
- Click outside modal closes it

### Data Structure
```javascript
{
  referenceNumber: "EXP-2026-XXXX",
  department: "",
  purpose: "",
  dateApplied: "YYYY-MM-DD",
  lineItems: [
    { id, description, category, amount, receiptFile }
  ],
  attachments: [
    { id, name, type, data (base64) }
  ],
  status: "draft|submitted|approved|rejected",
  workflowHistory: [
    { node, timestamp, notes }
  ],
  lastSaved: timestamp
}
```

### Edge Cases
- Empty line items: Prevent submission, show validation error
- Invalid amount: Show error, exclude from total
- File too large: Show error toast
- No department selected: Show validation error
- Draft exists on load: Prompt to continue or start fresh

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Header displays logo, title, and user info
- [ ] Form card has proper shadows and rounded corners
- [ ] Color scheme matches spec (deep navy, coral highlight)
- [ ] Typography uses Outfit/DM Sans/JetBrains Mono
- [ ] Workflow nodes show proper states with animations
- [ ] File upload zone has dashed border and hover state
- [ ] Buttons have proper hover/focus states

### Functional Checkpoints
- [ ] Can add/remove expense line items dynamically
- [ ] Total updates automatically when amounts change
- [ ] File upload works via click and drag-drop
- [ ] Draft persists across browser refresh
- [ ] Submission shows confirmation and locks form
- [ ] Workflow visualization updates on state change
- [ ] Validation prevents submission with errors
- [ ] Responsive layout works on mobile

### Technical Checkpoints
- [ ] Single HTML file with inline CSS and JS
- [ ] No build tools or npm required
- [ ] localStorage used for persistence
- [ ] No console errors
- [ ] All external resources load (Google Fonts CDN)