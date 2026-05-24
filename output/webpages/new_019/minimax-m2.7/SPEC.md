# Project Milestone Management System - Specification

## 1. Project Overview

- **Project Name**: Milestone Manager
- **Type**: Single-page Web Application (SPA)
- **Core Functionality**: A Gantt chart-based milestone management interface for tracking project progress with timeline visualization, filtering, and CRUD operations
- **Target Users**: Project managers and team leads who need to track project milestones

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────────┐
│  HEADER (Logo + Title + Add Milestone Button)               │
├─────────────────────────────────────────────────────────────┤
│  TOOLBAR (Date Range + Status Filter + Search)               │
├─────────────────────────────────────────────────────────────┤
│  GANTT TIMELINE (Horizontal Scrollable)                      │
│  ├─ Month/Week Headers                                      │
│  ├─ Today Marker                                            │
│  └─ Milestone Bars (draggable, color-coded by status)       │
├─────────────────────────────────────────────────────────────┤
│  MILESTONE LIST (Cards/Tables with details)                  │
│  ├─ Title, Date, Status, Progress, Actions                  │
│  └─ Pagination                                              │
└─────────────────────────────────────────────────────────────┘
```

### Responsive Breakpoints
- Desktop: ≥1200px (Full Gantt + List view)
- Tablet: 768px-1199px (Collapsible Gantt, Card list)
- Mobile: <768px (List only, simplified timeline)

### Visual Design

**Color Palette**
- Primary: `#1a1a2e` (Deep Navy)
- Secondary: `#16213e` (Dark Blue)
- Accent: `#e94560` (Coral Red)
- Success: `#00d9a5` (Mint Green)
- Warning: `#ffc857` (Amber)
- Pending: `#6c757d` (Gray)
- At Risk: `#ff6b6b` (Soft Red)
- Background: `#0f0f1a` (Near Black)
- Surface: `#1a1a2e` (Card Background)
- Text Primary: `#ffffff`
- Text Secondary: `#a0a0b0`

**Milestone Status Colors**
- Completed: `#00d9a5` (Mint Green)
- In Progress: `#4361ee` (Royal Blue)
- Pending: `#6c757d` (Gray)
- At Risk: `#ff6b6b` (Soft Red)
- Delayed: `#ffc857` (Amber)

**Typography**
- Font Family: `'Inter', 'Segoe UI', system-ui, sans-serif`
- Headings:
  - H1: 28px, 700 weight
  - H2: 22px, 600 weight
  - H3: 18px, 600 weight
- Body: 14px, 400 weight
- Small: 12px, 400 weight

**Spacing System**
- Base unit: 8px
- Margins: 16px, 24px, 32px
- Padding: 8px, 12px, 16px, 24px
- Border radius: 6px (small), 12px (medium), 20px (large)

**Visual Effects**
- Card shadows: `0 4px 20px rgba(0,0,0,0.3)`
- Hover glow: `0 0 20px rgba(233,69,96,0.3)`
- Gradient accents: `linear-gradient(135deg, #e94560 0%, #16213e 100%)`
- Transitions: `all 0.3s cubic-bezier(0.4, 0, 0.2, 1)`

### Components

**Header**
- Logo: Geometric shape icon (diamond/crystal)
- Title: "Milestone Manager"
- Add button: Coral red with plus icon, hover scale 1.05

**Toolbar**
- Date range selector: Two date inputs with calendar icon
- Status filter: Multi-select dropdown (All, Completed, In Progress, Pending, At Risk)
- Search input: With magnifying glass icon, real-time filtering

**Gantt Chart**
- Time scale: Weeks/Months toggle
- Grid lines: Subtle `#2a2a3e` vertical lines
- Today line: Vertical red dashed line with label
- Milestone bars:
  - Height: 40px
  - Border radius: 20px
  - Show title, date, progress percentage
  - Hover: Expand with shadow glow
  - Click: Open edit modal
- Connecting lines: Bezier curves between dependent milestones

**Milestone Cards**
- Border-left: 4px status color
- Show: Title, date range, status badge, progress bar, action buttons
- Hover: Lift with shadow, reveal action buttons

**Modals**
- Add/Edit milestone form
- Fields: Title, Description, Start Date, End Date, Status, Progress (0-100%), Color
- Delete confirmation with warning

**Progress Bar**
- Height: 6px
- Background: `#2a2a3e`
- Fill: Status color with gradient shine
- Animated fill on load

## 3. Functionality Specification

### Core Features

**Milestone Timeline Visualization**
- Horizontal Gantt chart with time scale
- Milestones displayed as horizontal bars on timeline
- Bar position = start date to end date
- Color-coded by status
- Progress shown as filled portion of bar
- Today marker line
- Zoom: Week view / Month view

**Milestone List Management**
- Sortable table/card view
- Columns: Title, Start Date, End Date, Status, Progress, Actions
- Row hover effects
- Edit/Delete action buttons
- Quick status toggle

**Status Filtering**
- Filter by single or multiple statuses
- Visual filter chips showing active filters
- Clear all filters option
- Real-time update of both timeline and list

**Progress Tracking**
- Overall project progress (weighted average of milestones)
- Individual milestone progress (0-100%)
- Progress bar visualizations
- Completion percentage display

**Add/Edit Milestone**
- Modal form with validation
- Fields:
  - Title (required, max 100 chars)
  - Description (optional, max 500 chars)
  - Start Date (required)
  - End Date (required, must be >= start date)
  - Status (dropdown: Pending, In Progress, Completed, At Risk)
  - Progress (slider 0-100%)
  - Color (optional, defaults based on status)
- Form validation with inline error messages

**Delete Milestone**
- Confirmation modal
- Soft delete with undo option (toast notification)

### User Interactions
- Click timeline milestone → Open edit modal
- Click list milestone → Highlight in timeline
- Drag milestone bar → Reschedule (change dates)
- Filter change → Animate list/timeline update
- Add milestone → Modal appears with focus on title

### Data Handling
- Local storage for persistence
- Sample data on first load
- JSON data structure for milestones

### Edge Cases
- Empty state: "No milestones yet" with illustration
- No matching filters: "No milestones match your filters"
- Date validation: End date before start date
- Progress validation: 0-100 range
- Long titles: Truncate with ellipsis, show full on hover

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with coral red accents renders correctly
- [ ] Gantt timeline shows proper time scale with grid lines
- [ ] Today marker visible and correctly positioned
- [ ] Milestone bars display with correct colors per status
- [ ] Progress bars animate on load
- [ ] Modals appear centered with backdrop blur
- [ ] Responsive layout works at all breakpoints

### Functional Checkpoints
- [ ] Can add new milestone with all fields
- [ ] Can edit existing milestone
- [ ] Can delete milestone with confirmation
- [ ] Status filter updates both timeline and list
- [ ] Search filters milestones by title
- [ ] Data persists in localStorage
- [ ] Timeline scrolling works horizontally
- [ ] Date range filter works correctly

### Sample Data
```javascript
[
  { id: 1, title: "Project Kickoff", startDate: "2026-03-01", endDate: "2026-03-05", status: "completed", progress: 100 },
  { id: 2, title: "Requirements Analysis", startDate: "2026-03-06", endDate: "2026-03-15", status: "completed", progress: 100 },
  { id: 3, title: "Design Phase", startDate: "2026-03-16", endDate: "2026-04-10", status: "in-progress", progress: 65 },
  { id: 4, title: "Development Sprint 1", startDate: "2026-04-01", endDate: "2026-04-25", status: "pending", progress: 0 },
  { id: 5, title: "Testing Phase", startDate: "2026-04-26", endDate: "2026-05-15", status: "pending", progress: 0 },
  { id: 6, title: "Deployment", startDate: "2026-05-16", endDate: "2026-05-30", status: "at-risk", progress: 20 }
]
```
