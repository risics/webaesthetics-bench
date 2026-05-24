# Project Management System - Gantt Chart

## 1. Project Overview
- **Project Name**: Gantt Chart Management Page
- **Type**: Single-page web application (vanilla HTML/CSS/JS)
- **Core Functionality**: Interactive Gantt chart with task tree, drag-to-resize/move bars, dependency lines, and milestone markers
- **Target Users**: Project managers and team members

## 2. UI/UX Specification

### Layout Structure
- **Header**: Fixed top bar with title and view controls
- **Main Content**: Split view
  - Left panel (35%): Task tree list with hierarchy
  - Right panel (65%): Gantt chart timeline view
- **Synchronized scrolling**: Both panels scroll together vertically

### Visual Design

#### Color Palette
- **Background**: `#0a0e14` (deep navy black)
- **Surface**: `#1a1f2e` (dark slate)
- **Surface Elevated**: `#252b3b` (lighter slate)
- **Primary**: `#00d9ff` (cyan)
- **Secondary**: `#7c3aed` (violet)
- **Accent**: `#f59e0b` (amber)
- **Success**: `#10b981` (emerald)
- **Danger**: `#ef4444` (red)
- **Text Primary**: `#e2e8f0`
- **Text Secondary**: `#94a3b8`
- **Border**: `#334155`

#### Typography
- **Font Family**: 'JetBrains Mono', monospace for data; 'Inter', sans-serif for UI
- **Header**: 18px, weight 600
- **Body**: 13px, weight 400
- **Small**: 11px, weight 400

#### Spacing
- Base unit: 8px
- Panel padding: 16px
- Row height: 40px
- Timeline cell width: 40px (day)

#### Visual Effects
- Box shadows: `0 4px 20px rgba(0, 0, 0, 0.4)`
- Border radius: 6px for cards, 4px for buttons
- Transitions: 200ms ease for interactions
- Glow effect on hover: `0 0 20px rgba(0, 217, 255, 0.3)`

### Components

#### Task Tree (Left Panel)
- Expandable/collapsible rows with chevron icons
- Indentation: 20px per level
- Checkbox for task completion
- Task name with type icon (task/milestone/phase)
- Progress percentage bar

#### Gantt Chart (Right Panel)
- Timeline header with date markers (days)
- Today marker: vertical red dashed line
- Task bars: rounded rectangles with gradient fill
- Milestone: diamond shape
- Dependency arrows: curved SVG lines with arrowheads
- Grid lines: subtle vertical lines for each day

#### Task Bar States
- Default: gradient fill with task color
- Hover: brighter with glow, cursor pointer
- Dragging: 50% opacity, scale 1.02
- Selected: bright border

## 3. Functionality Specification

### Core Features

#### Task Tree Display
- Hierarchical list with unlimited nesting
- Click chevron to expand/collapse children
- Visual indent for hierarchy
- Show task name, assignee avatar placeholder, progress

#### Gantt Bar Dragging
- **Horizontal drag**: Move task start/end dates
- **Left edge drag**: Adjust start date
- **Right edge drag**: Adjust end date
- Visual feedback during drag (ghost bar)
- Snap to day boundaries
- Prevent invalid ranges (end before start)

#### Task Dependencies
- Click dependency icon on task to enter link mode
- Click second task to create dependency
- Dependency types: Finish-to-Start (FS)
- Render as curved arrows between bars
- Delete dependency by clicking the arrow

#### Milestone Markers
- Diamond shape in chart
- Zero-duration task
- Special color (amber/gold)
- Tooltip showing milestone details

### User Interactions
- Hover on task bar: Show tooltip with dates and details
- Click task bar: Select and show details panel
- Double-click task name: Inline edit
- Right-click: Context menu (edit, delete, add subtask)
- Scroll: Synchronized between panels

### Data Structure
```javascript
{
  id: string,
  name: string,
  startDate: Date,
  endDate: Date,
  progress: 0-100,
  isMilestone: boolean,
  isCollapsed: boolean,
  dependencies: string[], // IDs of dependent tasks
  children: Task[]
}
```

## 4. Acceptance Criteria

1. Task tree displays with proper indentation and expand/collapse
2. Gantt bars render at correct positions based on dates
3. Dragging bar edges changes dates visually
4. Dependency arrows render between linked tasks
5. Milestones display as diamond shapes
6. Today line shows current date position
7. Synchronized scrolling between panels
8. All interactions feel smooth (< 100ms response)
9. Works on Chrome/Firefox/Safari
10. No console errors
