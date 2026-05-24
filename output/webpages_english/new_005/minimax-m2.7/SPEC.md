# Employee Records Management Page - Specification

## 1. Project Overview
- **Project name**: HR Employee Records Management System
- **Type**: Single-page web application (vanilla HTML/CSS/JS)
- **Core functionality**: A comprehensive HR management interface allowing hierarchical department filtering, multi-view employee displays, contract monitoring, and employee onboarding
- **Target users**: HR administrators and managers

## 2. UI/UX Specification

### Layout Structure
- **Header**: Fixed top bar (60px height) with logo, system title, and user profile dropdown
- **Sidebar**: Left sidebar (280px width) with department tree hierarchy filter
- **Main Content**: Right content area with:
  - Top toolbar: View toggles, search, filters, and "Add Employee" button
  - Content area: Employee list/card/table views
  - Alerts panel: Contract expiration warnings (collapsible bottom panel)

### Visual Design

#### Color Palette
- **Primary**: `#1a1a2e` (deep navy) - headers, sidebar
- **Secondary**: `#16213e` (dark blue) - cards, panels
- **Accent**: `#e94560` (coral red) - alerts, highlights, CTAs
- **Accent Secondary**: `#0f3460` (medium blue) - hover states
- **Success**: `#00d9a5` (mint green) - active status
- **Warning**: `#ffc107` (amber) - expiring contracts
- **Danger**: `#e94560` (coral) - expired contracts
- **Background**: `#0a0a14` (near black)
- **Surface**: `#1a1a2e` (dark navy)
- **Text Primary**: `#ffffff`
- **Text Secondary**: `#a0a0b0`
- **Border**: `#2a2a4a`

#### Typography
- **Font Family**: 'Inter' for UI, 'JetBrains Mono' for data/numbers
- **Headings**:
  - H1: 28px, 700 weight
  - H2: 22px, 600 weight
  - H3: 18px, 600 weight
- **Body**: 14px, 400 weight
- **Small/Caption**: 12px, 400 weight
- **Monospace data**: 13px, JetBrains Mono

#### Spacing System
- Base unit: 8px
- Margins: 8px, 16px, 24px, 32px
- Padding: 8px, 12px, 16px, 24px
- Border radius: 6px (small), 10px (medium), 16px (large)

#### Visual Effects
- **Shadows**: `0 4px 20px rgba(0,0,0,0.4)` for cards
- **Glow effects**: `0 0 20px rgba(233,69,96,0.3)` for alerts
- **Transitions**: 0.25s ease for hover, 0.3s ease for panel animations
- **Glass effect**: `backdrop-filter: blur(10px)` on overlays

### Components

#### Department Tree (Sidebar)
- Collapsible tree nodes with chevron icons
- Department icons (folder style)
- Employee count badges per department
- Checkbox multi-select for filtering
- "Select All / Clear All" actions
- Search within tree

#### View Toggles
- Three view modes: Grid (card), List, Table
- Toggle button group with active state indicator
- Icons: Grid (square dots), List (horizontal lines), Table (grid)

#### Employee Card (Grid View)
- Avatar (initials-based, colored by department)
- Name and position
- Department badge
- Contract dates (start - end)
- Status indicator (Active/Expiring/Expired)
- Quick action icons (view, edit, delete)

#### Employee Row (List View)
- Compact horizontal layout
- Avatar, name, position inline
- Department, contract end date columns
- Status badge
- Action buttons

#### Employee Table (Table View)
- Sortable column headers
- Full employee data display
- Pagination controls
- Row hover highlight

#### Alert Panel
- Collapsible from bottom
- Header with count indicator
- Alert cards showing:
  - Employee name and avatar
  - Contract expiration date
  - Days remaining
  - Severity indicator (warning/danger)
- "View Details" and "Contact HR" actions

#### New Employee Multi-Step Form
- **Step 1 - Personal Info**: Name, email, phone, DOB, address
- **Step 2 - Employment Info**: Department, position, manager, start date, contract type
- **Step 3 - Contract Details**: Contract duration, salary, probation period, notes
- **Step 4 - Review & Submit**: Summary of all entered data, confirm/submit
- Progress indicator bar showing current step
- Back/Next navigation buttons
- Form validation with inline errors
- Success confirmation modal

#### Modal Overlays
- Add/Edit Employee modal
- Delete confirmation modal
- Employee detail view modal
- Semi-transparent dark backdrop with blur

## 3. Functionality Specification

### Core Features

#### Department Tree Filtering
- Hierarchical department structure (Company > Divisions > Departments)
- Click to expand/collapse nodes
- Multi-select departments with checkboxes
- Filter employees by selected departments in real-time
- Show employee count per department
- "All Departments" default view

#### Multi-View Employee Display
- **Grid View**: Card-based layout, 3-4 cards per row
- **List View**: Compact horizontal rows, 1 per row
- **Table View**: Full data table with sortable columns
- Persist view preference
- Smooth transition animations between views

#### Contract Expiration Alerts
- Automatic detection of contracts expiring within 30 days
- Color-coded severity:
  - Yellow/Amber: 15-30 days remaining
  - Red/Coral: <15 days remaining
  - Already expired: immediate attention
- Alert count badge in header
- Expandable alerts panel
- Click to view employee details or navigate to their record

#### Multi-Step Employee Creation Form
- **Step 1**: Personal Information
  - Full name (required)
  - Email (required, validated)
  - Phone (optional)
  - Date of birth (optional)
  - Address (optional)
- **Step 2**: Employment Information
  - Department selection (dropdown from tree)
  - Position/Title (required)
  - Manager selection (dropdown, filtered by department)
  - Start date (required)
  - Employment type (Full-time/Part-time/Contractor)
- **Step 3**: Contract Details
  - Contract duration (dropdown: 6 months, 1 year, 2 years, Permanent)
  - Salary (required)
  - Probation period (dropdown: None, 1 month, 3 months, 6 months)
  - Notes (optional textarea)
- **Step 4**: Review
  - Display all entered information
  - Edit buttons to jump to specific steps
  - Final submit button
- Progress bar showing step completion
- Form validation before proceeding to next step
- Success message upon submission

### User Interactions
- Click department node: toggle expand/collapse
- Click checkbox: filter by department
- View toggle: switch between grid/list/table
- Search: filter employees by name/email
- Click employee card: open detail modal
- Click "Add Employee": open multi-step form
- Click alert: expand or navigate to employee
- Form navigation: validate and move between steps

### Data Structure
```javascript
Employee {
  id: string,
  firstName: string,
  lastName: string,
  email: string,
  phone: string,
  dob: string,
  address: string,
  departmentId: string,
  position: string,
  managerId: string | null,
  startDate: string,
  contractType: string,
  contractDuration: string,
  salary: number,
  probation: string,
  notes: string,
  status: 'active' | 'expiring' | 'expired'
}
```

### Edge Cases
- Empty department selection: show all employees
- No employees in filtered view: show empty state message
- Contract already expired: show in red, require HR attention
- Form validation errors: inline error messages, prevent progression
- Required fields empty: highlight with red border
- Invalid email format: show validation error
- Future start date validation: prevent past dates for new hires

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme renders correctly with specified color palette
- [ ] Sidebar department tree displays with proper hierarchy
- [ ] All three view modes render correctly (grid/list/table)
- [ ] Alert panel expands/collapses with animation
- [ ] Multi-step form shows progress indicator
- [ ] Modals have proper backdrop blur effect
- [ ] Cards show colored department indicators
- [ ] Status badges display correct colors

### Functional Checkpoints
- [ ] Department tree expands/collapses on click
- [ ] Multi-select filtering updates employee list
- [ ] Search filters employees by name/email
- [ ] View toggle switches between all three views
- [ ] Contract alerts show correct expiration status
- [ ] Form validates required fields before progression
- [ ] New employee form adds to employee list on submit
- [ ] Employee edit/update works correctly
- [ ] Delete employee with confirmation works
- [ ] Employee count updates when filtering