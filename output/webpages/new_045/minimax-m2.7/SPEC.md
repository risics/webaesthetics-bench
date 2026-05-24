# Expense Reimbursement Management System - Specification

## 1. Project Overview
- **Project Name**: 费用报销管理系统 (Expense Reimbursement Management System)
- **Type**: Single-page web application (SPA)
- **Core Functionality**: A comprehensive expense claim application and approval workflow interface featuring dynamic expense entry, receipt uploads, visual approval process tracking, and draft management
- **Target Users**: Employees submitting expense claims and managers/approvers reviewing and approving requests

## 2. UI/UX Specification

### Layout Structure
- **Header**: Fixed top navigation bar with logo, page title, and user avatar
- **Main Content**: Two-column layout
  - Left: Expense form and entry section (60% width)
  - Right: Approval workflow visualization panel (40% width)
- **Footer**: Minimal footer with copyright info

### Responsive Breakpoints
- Desktop: >= 1200px (full two-column layout)
- Tablet: 768px - 1199px (stacked layout with collapsible sidebar)
- Mobile: < 768px (single column, full-width sections)

### Visual Design

#### Color Palette
- **Primary**: #1a365d (Deep Navy Blue) - headers, primary buttons
- **Secondary**: #2c5282 (Medium Blue) - secondary elements
- **Accent**: #ed8936 (Warm Orange) - CTAs, highlights, pending status
- **Success**: #38a169 (Green) - approved status, success messages
- **Danger**: #e53e3e (Red) - rejected status, delete actions
- **Background**: #f7fafc (Light Gray-Blue) - page background
- **Card Background**: #ffffff (White) - form cards, panels
- **Text Primary**: #1a202c (Near Black)
- **Text Secondary**: #718096 (Medium Gray)
- **Border**: #e2e8f0 (Light Gray)

#### Typography
- **Font Family**: 'Inter', 'Noto Sans SC', -apple-system, sans-serif
- **Heading 1**: 28px, weight 700
- **Heading 2**: 22px, weight 600
- **Heading 3**: 18px, weight 600
- **Body**: 14px, weight 400
- **Small/Caption**: 12px, weight 400

#### Spacing System
- Base unit: 4px
- Margins: 16px (sm), 24px (md), 32px (lg)
- Padding: 12px (sm), 16px (md), 24px (lg)
- Card border-radius: 12px
- Button border-radius: 8px
- Input border-radius: 6px

#### Visual Effects
- Card shadows: 0 1px 3px rgba(0,0,0,0.08), 0 4px 12px rgba(0,0,0,0.05)
- Hover shadows: 0 4px 16px rgba(0,0,0,0.12)
- Transitions: all 0.2s ease-in-out
- Approval node pulse animation for pending items

### Components

#### Header
- Logo (left): Company icon + "费用报销系统" text
- Title (center): Current page context
- User menu (right): Avatar circle with dropdown

#### Expense Entry Form
- **Basic Info Section**:
  - Claim title (text input)
  - Department (select dropdown)
  - Expense date (date picker)
  - Total amount (calculated, read-only display)

- **Dynamic Expense Items Table**:
  - Columns: Category, Description, Amount, Receipt, Action
  - Add row button (orange accent)
  - Each row has: category select, description input, amount input, file upload zone, delete button
  - Minimum 1 row required

- **Expense Categories**:
  - 差旅费 (Travel)
  - 交通费 (Transportation)
  - 餐饮费 (Meals)
  - 办公用品 (Office Supplies)
  - 通讯费 (Communication)
  - 招待费 (Entertainment)
  - 其他 (Other)

#### File Upload Component
- Drag-and-drop zone with dashed border
- Icon indicator for upload status
- Preview for images (thumbnails)
- File name and size display
- Remove button on hover
- Supported formats: JPG, PNG, PDF (max 5MB each)

#### Approval Workflow Panel
- **Workflow Visualization**:
  - Vertical timeline with connected nodes
  - Each node shows: Approver name, role, status icon, timestamp
  - Status types: pending (orange pulse), approved (green check), rejected (red X), waiting (gray clock)

- **Approval Nodes**:
  1. Submitter (Employee) - auto-approved on submit
  2. Department Manager - first approver
  3. Finance Reviewer - second approver
  4. CFO/Final Approver - final approver

- **Status Messages**:
  - Each node has expandable comments section

#### Action Buttons
- **Primary**: "提交申请" (Submit) - solid orange background
- **Secondary**: "保存草稿" (Save Draft) - outlined style
- **Tertiary**: "取消" (Cancel) - text-only style

#### Draft Indicator
- Shows last saved timestamp
- "草稿" (Draft) badge when in draft state

## 3. Functionality Specification

### Core Features

#### 1. Dynamic Expense Entry
- Add new expense rows dynamically
- Remove expense rows (minimum 1 required)
- Real-time total amount calculation
- Category-based expense classification
- Form validation on submit

#### 2. Receipt File Upload
- Drag-and-drop file upload
- Click-to-browse file selection
- Multiple files per expense item
- File preview for images
- File validation (type, size)
- Visual upload progress indicator

#### 3. Approval Workflow Display
- Visual timeline showing all approval stages
- Current stage highlighted
- Status icons for each node
- Timestamp display for completed stages
- Approver details (name, role, avatar)

#### 4. Draft Management
- Auto-save to localStorage every 30 seconds
- Manual save draft button
- Load draft on page refresh
- Clear draft on successful submission
- Draft status indicator

#### 5. Form Submission
- Full form validation before submit
- Success/error feedback messages
- Confirmation dialog before submit
- Clear form after successful submission

### User Interactions and Flows
1. User fills in basic info → adds expense items → uploads receipts
2. User can save as draft at any point
3. User reviews approval workflow panel
4. User submits application → confirmation → success message

### Data Handling
- All data stored in localStorage for draft persistence
- Form state managed in JavaScript objects
- File uploads handled via FileReader API (base64 encoding for demo)
- No actual backend (simulated approval flow)

### Edge Cases
- Empty form submission prevention
- Required field validation
- File size/type validation
- Minimum expense row requirement
- Draft recovery on page reload

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Header displays correctly with logo and user info
- [ ] Two-column layout renders properly on desktop
- [ ] Color scheme matches specification (navy, orange accent)
- [ ] Typography hierarchy is clear and readable
- [ ] Cards have proper shadows and border-radius

### Functional Checkpoints
- [ ] Can add and remove expense rows dynamically
- [ ] Total amount calculates correctly in real-time
- [ ] File upload works with drag-and-drop and click
- [ ] Approval workflow shows 4 stages with correct statuses
- [ ] Draft save persists data to localStorage
- [ ] Draft loads correctly on page refresh
- [ ] Form validation prevents empty submissions
- [ ] Submit clears form and shows success message
- [ ] All buttons have hover/active states
