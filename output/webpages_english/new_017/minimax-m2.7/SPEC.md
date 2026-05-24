# Gantt Chart Management Page Specification

## 1. Project Overview
- **Project Name**: Gantt Chart Manager
- **Type**: Single-page web application (SPA)
- **Core Functionality**: Interactive Gantt chart for project management with hierarchical tasks, drag-and-drop scheduling, dependencies, and milestones
- **Target Users**: Project managers and team members

## 2. UI/UX Specification

### Layout Structure
- **Header**: Fixed top bar with title and action buttons (80px height)
- **Main Content**: Split-panel layout
  - Left Panel (300px width): Hierarchical task list with tree structure
  - Right Panel (flex): Gantt chart timeline with scrollable area
- **Responsive**: Minimum width 1024px, horizontal scroll for Gantt area

### Visual Design

#### Color Palette
- **Background**: `#0f0f0f` (deep charcoal)
- **Panel Background**: `#1a1a1a` (dark gray)
- **Task List BG**: `#141414` (near black)
- **Primary Accent**: `#ff6b35` (warm orange)
- **Secondary Accent**: `#00d4aa` (teal/mint)
- **Milestone Color**: `#ffd700` (gold)
- **Dependency Lines**: `#4a9eff` (bright blue)
- **Text Primary**: `#f0f0f0` (off-white)
- **Text Secondary**: `#888888` (medium gray)
- **Border Color**: `#2a2a2a` (subtle dark border)
- **Hover State**: `#252525` (lighter dark)
- **Selected State**: `rgba(255, 107, 53, 0.15)` (transparent orange)

#### Typography
- **Font Family**: `'JetBrains Mono', 'Fira Code', monospace` for headers
- **Body Font**: `'Inter', -apple-system, sans-serif`
- **Header Size**: 14px (bold, uppercase, letter-spacing: 2px)
- **Task Name**: 13px (medium weight)
- **Task Details**: 11px (regular, secondary color)
- **Timeline Labels**: 10px

#### Spacing System
- **Base Unit**: 8px
- **Panel Padding**: 16px
- **Task Row Height**: 40px
- **Task Indent**: 24px per level
- **Gantt Bar Height**: 24px
- **Gantt Row Height**: 40px

#### Visual Effects
- **Box Shadows**: `0 2px 8px rgba(0,0,0,0.3)` for floating elements
- **Gantt Bar Border Radius**: 4px
- **Transitions**: 150ms ease-out for hover states
- **Dependency Lines**: 2px stroke with arrow markers

### Components

#### Header Bar
- Title: "GANTT CHART" in monospace font
- Add Task button (+ icon)
- View toggles (day/week/month scale)

#### Task List Panel (Left)
- Search/filter input
- Tree structure with expand/collapse arrows (▶/▼)
- Task row with:
  - Expand/collapse toggle icon
  - Task type icon (task/milestone)
  - Task name
  - Task duration display
- Indentation based on hierarchy level

#### Gantt Chart Panel (Right)
- Timeline header with date markers (adjusts to zoom level)
- Grid lines (vertical for days, subtle horizontal for rows)
- Today marker (vertical red dashed line)
- Task bars:
  - Rounded rectangles for tasks
  - Diamond shape for milestones
  - Color-coded by task category
- Dependency arrows (curved lines with arrows)
- Drag handles on bar edges for resize
- Draggable bars for moving

#### Task Bar States
- **Default**: Solid fill with category color
- **Hover**: Slight brightness increase, cursor pointer
- **Dragging**: 80% opacity, drop shadow
- **Dependency Arrow**: Blue curved line with arrowhead

## 3. Functionality Specification

### Core Features

#### Hierarchical Task Display
- Support 3 levels of nesting (Task > Subtask > Sub-subtask)
- Expand/collapse toggle for parent tasks
- Visual indentation for hierarchy
- Task count badge for parent tasks
- Persist expand/collapse state

#### Gantt Bar Drag-and-Drop
- **Move**: Drag entire bar left/right to change start date
- **Resize**: Drag left/right edge to change duration
- Visual feedback during drag (ghost element)
- Snap to day boundaries
- Update task dates in real-time
- Linked task list update

#### Task Dependencies
- Visual arrow lines connecting related tasks
- Finish-to-Start dependency type
- Arrow starts from end of predecessor bar
- Arrow ends at start of successor bar
- Curved bezier path for aesthetics

#### Milestone Markers
- Diamond-shaped nodes
- Gold color (#ffd700)
- Zero duration display
- Distinct from regular task bars

#### Timeline Controls
- Zoom levels: Day (detailed), Week (default), Month (overview)
- Scroll horizontally through timeline
- Today indicator line
- Date range auto-calculated from tasks

### Data Model
```javascript
Task {
  id: string,
  name: string,
  startDate: Date,
  duration: number (days),
  isMilestone: boolean,
  parentId: string | null,
  dependencies: string[] (task IDs),
  color: string,
  expanded: boolean
}
```

### User Interactions
1. Click expand/collapse icon → Toggle children visibility
2. Click and drag task bar → Move task (update start date)
3. Click and drag bar edge → Resize task (update duration)
4. Click "Add Task" → Open inline form or modal
5. Scroll on Gantt → Navigate timeline
6. Zoom toggle → Change timeline scale

### Edge Cases
- Tasks without dates: Default to today
- Circular dependencies: Prevent and warn
- Very long task names: Truncate with ellipsis
- Overlapping tasks: Stack vertically
- Empty project state: Show placeholder message

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme renders correctly with specified colors
- [ ] Task list shows hierarchical indentation
- [ ] Expand/collapse icons toggle properly
- [ ] Gantt bars display with correct colors
- [ ] Milestones show as diamonds
- [ ] Dependency arrows render with arrows
- [ ] Today line visible and positioned correctly
- [ ] Hover states work on interactive elements

### Functional Checkpoints
- [ ] Drag task bar left/right changes dates
- [ ] Drag bar edge changes duration
- [ ] Expand/collapse shows/hides child tasks
- [ ] Both panels scroll together vertically
- [ ] Timeline zoom changes scale
- [ ] Task list updates when Gantt modified
- [ ] Dependencies update when tasks move