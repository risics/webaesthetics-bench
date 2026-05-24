# Gantt Chart Milestone Management Page Specification

## 1. Project Overview

**Project Name:** Milestone Gantt Manager
**Type:** Single-page web application (vanilla HTML/CSS/JS)
**Core Functionality:** A Gantt chart interface for visualizing, managing, and tracking project milestones with timeline view, filtering, and CRUD operations.
**Target Users:** Project managers and team leads tracking milestone progress

---

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────────┐
│  HEADER: Logo + Title + Add Milestone Button                 │
├─────────────────────────────────────────────────────────────┤
│  TOOLBAR: Filters + Search + Progress Summary                │
├─────────────────────────────────────────────────────────────┤
│  Gantt Chart Area                                           │
│  ┌─────────┬──────────────────────────────────────────────┤
│  │ List    │ Timeline (scrollable horizontal)              │
│  │ Panel   │                                              │
│  │         │ ████████░░░░░░░░░░░░ Milestone bars          │
│  │ Name    │ ░░░░███████░░░░░░░░░░░                      │
│  │ Status  │ ░░░░░░░░░░░████████████░░░                  │
│  └─────────┴──────────────────────────────────────────────┤
├─────────────────────────────────────────────────────────────┤
│  FOOTER: Stats + Legend                                     │
└─────────────────────────────────────────────────────────────┘
```

- **Header:** Fixed top, 64px height
- **Toolbar:** Fixed below header, 56px height
- **Gantt Chart:** Flex container with fixed left panel (280px) and scrollable timeline
- **Footer:** 48px height, stats display

### Responsive Breakpoints

- **Desktop (≥1200px):** Full layout with expanded timeline
- **Tablet (768px-1199px):** Compact toolbar, narrower list panel (220px)
- **Mobile (<768px):** Stacked layout, timeline condensed

### Visual Design

**Color Palette:**
- Primary Background: `#0f0f0f` (deep charcoal)
- Secondary Background: `#1a1a1a` (card surfaces)
- Tertiary Background: `#252525` (hover states)
- Accent Primary: `#ff6b35` (orange - primary actions)
- Accent Secondary: `#00d4aa` (teal - success/completed)
- Warning: `#ffd93d` (yellow - in-progress)
- Danger: `#ff4757` (red - overdue/critical)
- Text Primary: `#ffffff`
- Text Secondary: `#888888`
- Border: `#333333`
- Timeline Grid: `#2a2a2a`

**Milestone Status Colors:**
- Not Started: `#555555` (gray)
- In Progress: `#ffd93d` (yellow)
- Completed: `#00d4aa` (teal)
- Overdue: `#ff4757` (red)
- On Hold: `#a855f7` (purple)

**Typography:**
- Font Family: `'JetBrains Mono', monospace` for numbers/dates, `'Outfit', sans-serif` for UI text
- Heading Large: 24px, weight 700
- Heading Medium: 18px, weight 600
- Body: 14px, weight 400
- Small/Caption: 12px, weight 400

**Spacing System:**
- Base unit: 8px
- Margins: 8, 16, 24, 32, 48px
- Padding: 8, 12, 16, 24px
- Border radius: 4px (small), 8px (medium), 12px (large)

**Visual Effects:**
- Card shadows: `0 4px 24px rgba(0,0,0,0.4)`
- Hover glow on buttons: `0 0 20px rgba(255,107,53,0.3)`
- Milestone bar animation: subtle pulse for active milestones
- Smooth transitions: 200ms ease-out

### Components

**Milestone List Item:**
- Left color indicator bar (4px width)
- Milestone name (truncated with ellipsis)
- Status badge
- Date range
- Progress percentage
- Edit/Delete icons on hover

**Gantt Bar:**
- Rounded rectangle with status-based color
- Progress fill overlay (darker shade)
- Tooltip on hover showing details
- Draggable edges for date adjustment (visual only)

**Status Filter Pills:**
- Pill-shaped buttons with count badges
- Active state: filled with accent color
- Inactive: outlined with border

**Add/Edit Modal:**
- Centered overlay with backdrop blur
- Form fields: Name, Start Date, End Date, Status, Progress, Description
- Save/Cancel buttons
- Form validation with inline error messages

**Progress Bar:**
- Horizontal bar showing overall project progress
- Animated fill based on weighted average of milestones

---

## 3. Functionality Specification

### Core Features

**1. Milestone Timeline Visualization**
- Horizontal Gantt chart with time scale (days/weeks/months)
- Today marker line (vertical red dashed line)
- Auto-scale time range based on earliest start to latest end date
- Zoom controls: Day, Week, Month views
- Scroll sync between list and timeline panels

**2. Milestone List Management**
- Display all milestones in left panel
- Sort by: Start Date, End Date, Name, Status, Progress
- Inline editing of milestone name (double-click)
- Delete with confirmation

**3. Status Filtering**
- Filter pills: All, Not Started, In Progress, Completed, Overdue, On Hold
- Multi-select filter support
- Real-time filtered view update
- Search by milestone name

**4. Progress Tracking**
- Overall project progress bar in toolbar
- Individual milestone progress (0-100%)
- Visual progress fill on Gantt bars
- Stats: X of Y milestones completed, Z overdue

**5. Add/Edit Milestones**
- Modal form for creating new milestones
- Fields: Name (required), Start Date (required), End Date (required), Status, Progress %, Description
- Date validation: End date must be >= Start date
- Progress auto-sets based on status (Completed = 100%)
- Edit existing milestone by clicking edit icon
- Delete with confirmation dialog

### User Interactions

- Click "Add Milestone" → Opens modal form
- Click milestone row → Highlight corresponding Gantt bar
- Hover Gantt bar → Show tooltip with full details
- Click edit icon → Open pre-filled modal
- Click delete icon → Show confirmation dialog
- Click filter pill → Toggle filter state
- Click timeline zoom → Change time scale
- Horizontal scroll → Sync both panels
- Drag Gantt bar (visual enhancement) → Show resize cursors

### Data Handling

- LocalStorage persistence for milestone data
- Sample data seeded on first load
- Export data as JSON (optional feature)

### Edge Cases

- Empty state: Show "No milestones yet" with CTA
- All filtered out: Show "No milestones match filters"
- Date overlap: Allow any arrangement
- Past end dates: Automatically mark as "Overdue" if not completed
- Very long names: Truncate with ellipsis, full name in tooltip
- Large number of milestones: Virtual scrolling consideration

---

## 4. Acceptance Criteria

### Visual Checkpoints

- [ ] Dark theme with orange accent buttons
- [ ] Gantt bars display with correct status colors
- [ ] Today marker line visible and positioned correctly
- [ ] Progress bars fill proportionally
- [ ] Modal has backdrop blur effect
- [ ] Hover states work on all interactive elements
- [ ] Responsive layout works on tablet/mobile
- [ ] Status filter pills show correct counts

### Functional Checkpoints

- [ ] Add new milestone saves to localStorage and updates view
- [ ] Edit milestone preserves changes after page refresh
- [ ] Delete milestone removes from localStorage and view
- [ ] Status filter correctly shows/hides milestones
- [ ] Search filters milestones by name
- [ ] Progress bar calculates weighted average
- [ ] Dates sort correctly in Gantt view
- [ ] Today marker updates based on current date
- [ ] Form validation prevents invalid data
- [ ] Empty states display appropriately

### Sample Data (10 milestones)

1. "Project Kickoff" - Jan 15, 2025 - Jan 17, 2025 - Completed
2. "Requirements Gathering" - Jan 18, 2025 - Jan 31, 2025 - Completed
3. "Design Phase" - Feb 1, 2025 - Feb 28, 2025 - In Progress (65%)
4. "Backend API Development" - Feb 15, 2025 - Mar 15, 2025 - In Progress (40%)
5. "Frontend Implementation" - Mar 1, 2025 - Apr 15, 2025 - Not Started (0%)
6. "Integration Testing" - Apr 10, 2025 - Apr 30, 2025 - Not Started (0%)
7. "User Acceptance Testing" - May 1, 2025 - May 15, 2025 - Not Started (0%)
8. "Performance Optimization" - May 10, 2025 - May 25, 2025 - On Hold (0%)
9. "Documentation" - May 20, 2025 - Jun 5, 2025 - Not Started (0%)
10. "Project Launch" - Jun 6, 2025 - Jun 10, 2025 - Not Started (0%)

---

## 5. Technical Implementation

- Single HTML file with inline CSS and JavaScript
- No external dependencies except CDN fonts
- Google Fonts: Outfit (UI text), JetBrains Mono (dates/numbers)
- Date handling with native JavaScript Date API
- localStorage for data persistence
- CSS Grid for Gantt chart layout
- CSS Flexbox for component layouts
- CSS Custom Properties for theming
- No external libraries (pure vanilla JS)