# Ticket Management System - Kanban Board

## 1. Project Overview

- **Project Name**: TicketFlow - 工单管理系统
- **Type**: Single-page web application (vanilla HTML/CSS/JS)
- **Core Functionality**: A kanban-style ticket management board with filtering, drag-and-drop status transitions, and detailed ticket viewing
- **Target Users**: Support teams, IT departments, customer service representatives

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────────┐
│  Header (Logo + Title)                                       │
├─────────────────────────────────────────────────────────────┤
│  Filter Bar (Search + Priority + Assignee + Date Range)     │
├─────────────────────────────────────────────────────────────┤
│  Kanban Board (Scrollable Horizontal)                        │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐│
│  │ 待处理   │ │ 处理中  │ │ 待审核  │ │ 已完成  │ │ 已关闭  ││
│  │ (Backlog│ │ (In Prog│ │ (Review │ │ (Done)  │ │ (Closed││
│  ├─────────┤ ├─────────┤ ├─────────┤ ├─────────┤ ├─────────┤│
│  │ Ticket  │ │ Ticket  │ │ Ticket  │ │ Ticket  │ │ Ticket  ││
│  │ Card    │ │ Card    │ │ Card    │ │ Card    │ │ Card    ││
│  │         │ │         │ │         │ │         │ │         ││
│  │ ...     │ │ ...     │ │ ...     │ │ ...     │ │ ...     ││
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘│
└─────────────────────────────────────────────────────────────┘
```

- **Responsive Breakpoints**:
  - Desktop: > 1200px (5 columns visible)
  - Tablet: 768px - 1200px (3 columns visible, horizontal scroll)
  - Mobile: < 768px (1 column visible, tab navigation)

### Visual Design

**Color Palette**:
- Primary Background: `#0f0f0f` (near black)
- Secondary Background: `#1a1a1a` (card background)
- Tertiary Background: `#252525` (column background)
- Primary Accent: `#6366f1` (indigo)
- Secondary Accent: `#22d3ee` (cyan)
- Success: `#10b981` (emerald)
- Warning: `#f59e0b` (amber)
- Danger: `#ef4444` (red)
- Text Primary: `#f5f5f5`
- Text Secondary: `#a3a3a3`
- Text Muted: `#737373`
- Border: `#2a2a2a`

**Priority Colors**:
- Critical: `#ef4444` (red)
- High: `#f59e0b` (amber)
- Medium: `#3b82f6` (blue)
- Low: `#6b7280` (gray)

**Status Column Headers**:
- Backlog (待处理): `#6b7280` (gray)
- In Progress (处理中): `#3b82f6` (blue)
- Review (待审核): `#a855f7` (purple)
- Done (已完成): `#10b981` (green)
- Closed (已关闭): `#525252` (dark gray)

**Typography**:
- Font Family: `"Inter", "SF Pro Display", -apple-system, sans-serif`
- Header: 24px, font-weight 700
- Subheader: 18px, font-weight 600
- Body: 14px, font-weight 400
- Caption: 12px, font-weight 400
- Ticket ID: 12px, font-weight 500, monospace

**Spacing System**:
- Base unit: 4px
- xs: 4px, sm: 8px, md: 16px, lg: 24px, xl: 32px
- Card padding: 16px
- Column gap: 16px
- Card margin: 12px

**Visual Effects**:
- Card shadow: `0 4px 6px -1px rgba(0,0,0,0.3), 0 2px 4px -2px rgba(0,0,0,0.2)`
- Card hover shadow: `0 20px 25px -5px rgba(0,0,0,0.4), 0 8px 10px -6px rgba(0,0,0,0.3)`
- Drag shadow: `0 25px 50px -12px rgba(0,0,0,0.5)`
- Border radius: 12px (cards), 8px (buttons), 6px (inputs)
- Transitions: 200ms ease-out

### Components

**Filter Bar**:
- Search input with magnifying glass icon (left-aligned)
- Priority dropdown (Critical/High/Medium/Low/All)
- Assignee dropdown (team members list)
- Date range picker (from-to dates)
- Clear filters button
- Active filter count badge

**Ticket Card**:
- Ticket ID badge (top-left, monospace)
- Priority indicator (colored left border 4px)
- Title (max 2 lines, ellipsis overflow)
- Description preview (max 2 lines, muted color)
- Assignee avatar + name (bottom-left)
- Due date badge (bottom-right, warning color if overdue)
- Tags (small pills, max 3 visible)
- Created date (caption, muted)
- Hover: slight lift (translateY -2px) + enhanced shadow
- Dragging: rotate 3deg + drag shadow

**Status Column**:
- Header with status name + ticket count badge
- Colored top border (4px matching status color)
- Scrollable ticket list area
- Drop zone highlight when dragging over (dashed border, background tint)

**Ticket Detail Modal**:
- Full-screen overlay with centered modal
- Header: Ticket ID + Status badge + Close button
- Title (editable in future, display only now)
- Priority selector
- Assignee selector
- Due date display
- Created/Updated timestamps
- Full description
- Activity log section
- Close button at bottom

## 3. Functionality Specification

### Core Features

**Multi-Condition Filtering**:
1. Text search (searches ticket ID, title, description)
2. Priority filter (single select: All, Critical, High, Medium, Low)
3. Assignee filter (single select: All, or specific team member)
4. Date range filter (created date between from and to)
5. Filters combine with AND logic
6. Real-time filtering as user types/selects
7. "Clear all" button resets all filters
8. Active filter count displayed

**Kanban Board Display**:
1. Five columns: Backlog, In Progress, Review, Done, Closed
2. Each column shows tickets matching its status
3. Column header shows status name and ticket count
4. Columns are horizontally scrollable on smaller screens
5. Tickets within columns are vertically scrollable

**Drag and Drop**:
1. Cards can be dragged between columns
2. Visual feedback during drag (card lifts, shadow, slight rotation)
3. Drop zone highlights when card hovers over column
4. Status automatically updates on drop
5. Smooth animation when card moves to new column
6. Data persists in localStorage

**Ticket Detail View**:
1. Click on card opens detail modal
2. Modal shows all ticket information
3. Click outside or X button closes modal
4. Escape key closes modal
5. Body scroll locked when modal open

### User Interactions

1. **Filter tickets**: Type in search / select dropdown / pick dates
2. **Drag ticket**: Mouse down on card → drag → drop in new column
3. **View details**: Click on card → modal opens
4. **Close modal**: Click X, click outside, or press Escape
5. **Clear filters**: Click "Clear filters" button

### Data Structure

```javascript
Ticket {
  id: string,          // "TKT-0001"
  title: string,
  description: string,
  status: string,      // "backlog" | "in_progress" | "review" | "done" | "closed"
  priority: string,    // "critical" | "high" | "medium" | "low"
  assignee: string,    // team member name
  tags: string[],
  createdAt: Date,
  updatedAt: Date,
  dueDate: Date | null,
  activities: Activity[]
}

Activity {
  id: string,
  type: string,        // "status_change" | "comment" | "assignment"
  description: string,
  timestamp: Date,
  user: string
}
```

### Sample Data (15+ tickets)
- Variety of statuses, priorities, assignees
- Realistic titles and descriptions
- Mix of overdue, due soon, and no due date tickets

### Edge Cases
- Empty column: Show "No tickets" message with muted styling
- No filter results: Show "No matching tickets" message
- Drag to same column: No change, smooth return animation
- Very long title: Truncate with ellipsis
- Many tags: Show max 3, indicate more with "+N"

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with indigo accents renders correctly
- [ ] All 5 status columns display with correct colors
- [ ] Ticket cards show ID, title, priority, assignee, due date
- [ ] Filter bar has search, priority dropdown, assignee dropdown, date pickers
- [ ] Cards lift and shadow on hover
- [ ] Dragging card shows rotation and enhanced shadow
- [ ] Drop zones highlight when card hovers over
- [ ] Modal opens centered with overlay

### Functional Checkpoints
- [ ] Search filters tickets by ID, title, description (case-insensitive)
- [ ] Priority filter shows only matching tickets
- [ ] Assignee filter shows only assigned tickets
- [ ] Date range filters by created date
- [ ] Multiple filters combine with AND logic
- [ ] Clear filters resets all conditions
- [ ] Drag and drop changes ticket status
- [ ] Status change persists after page refresh (localStorage)
- [ ] Clicking card opens detail modal
- [ ] Modal closes on X, outside click, or Escape
- [ ] Empty states show appropriate messages
