# Budget Execution Rate Monitoring Dashboard

## Project Overview
- **Project name**: Budget Execution Monitor
- **Type**: Interactive dashboard (single-page web application)
- **Core functionality**: Real-time visualization and editing of budget execution rates across departments with synchronized chart updates
- **Target users**: Finance teams and budget managers

## UI/UX Specification

### Layout Structure
- **Header**: Full-width top bar with dashboard title and last updated timestamp
- **Main Grid**: 2-column layout
  - Left column (60%): Main charts area
  - Right column (40%): Data editor panel
- **Overview Section**: Company-wide KPI cards above the grid
- **Responsive breakpoints**:
  - Desktop (>1200px): Full 2-column layout
  - Tablet (768-1200px): Stacked single column
  - Mobile (<768px): Single column with compact cards

### Visual Design

**Color Palette**
- Background: `#0a0e17` (deep navy black)
- Card background: `#131b2e` (dark slate)
- Card border: `#1e2a45` (muted blue border)
- Primary accent: `#00d4aa` (bright teal)
- Secondary accent: `#7c5cff` (electric purple)
- Warning: `#ffb347` (amber)
- Danger: `#ff6b6b` (coral red)
- Text primary: `#e8edf5` (off-white)
- Text secondary: `#8892a6` (muted gray-blue)
- Text muted: `#4a5568` (dark gray)

**Chart Colors**
- Budgeted (area fill): `rgba(124, 92, 255, 0.3)` with `#7c5cff` border
- Actual (area fill): `rgba(0, 212, 170, 0.3)` with `#00d4aa` border
- Department bars: Gradient from `#7c5cff` to `#00d4aa` based on execution rate

**Typography**
- Font family: `'Inter', sans-serif` (via Google Fonts)
- Headings:
  - H1: 28px, weight 700, letter-spacing -0.5px
  - H2: 20px, weight 600
  - H3: 16px, weight 600
- Body: 14px, weight 400
- Small/labels: 12px, weight 500, uppercase, letter-spacing 0.5px
- Monospace numbers: `'JetBrains Mono', monospace`

**Spacing System**
- Base unit: 8px
- Card padding: 24px
- Section gap: 24px
- Element gap: 16px
- Border radius: 12px (cards), 8px (inputs/buttons)

**Visual Effects**
- Card shadow: `0 4px 24px rgba(0, 0, 0, 0.4)`
- Glow effect on hover: `box-shadow: 0 0 20px rgba(0, 212, 170, 0.2)`
- Smooth transitions: 300ms ease-out for all interactive elements
- Subtle gradient overlays on chart areas

### Components

**KPI Cards (Overview)**
- 4 cards in a row: Total Budget, Total Spent, Overall Execution Rate, Projected Surplus/Deficit
- Large number display with label below
- Progress ring indicator for execution rate
- States: default, hover (glow effect)

**Department Comparison Chart**
- Horizontal bar chart
- Each row: Department name | Budget bar | Actual bar | Execution rate %
- Bars colored by execution rate (green >80%, amber 50-80%, red <50%)
- Hover state: Highlight row, show tooltip

**Monthly Trend Chart**
- Dual-line area chart
- X-axis: Months (Jan-Dec)
- Y-axis: Dollar amounts
- Two datasets: Budgeted (purple) and Actual (teal)
- Interactive tooltips on hover
- Legend below chart

**Data Editor Panel**
- Accordion-style sections for each department
- Inline editable fields for:
  - Department name
  - Budget amount
  - Monthly actuals (12 month inputs)
- Save button per department
- Auto-sync on change with visual feedback

**Interactive Elements**
- Buttons: Filled primary (teal), outlined secondary
- Inputs: Dark background with subtle border, focus glow
- Hover effects on all clickable elements
- Toast notifications for save confirmations

## Functionality Specification

### Core Features

1. **Company-Wide Overview**
   - Calculate and display total budget (sum of all departments)
   - Calculate and display total actual spending
   - Show overall execution rate percentage
   - Display projected year-end surplus/deficit

2. **Department Comparison**
   - List all departments with their budget, actual, and rate
   - Sort by execution rate (ascending/descending)
   - Visual indicator (color-coded) of health status
   - Click to expand and edit department data

3. **Monthly Trend Visualization**
   - 12-month timeline showing budgeted vs actual
   - Cumulative budget line (expected pace)
   - Cumulative actual line (real pace)
   - Variance highlighting

4. **Data Editing**
   - Edit department names
   - Edit budget allocations
   - Edit monthly actual expenditures
   - Real-time chart synchronization on edit
   - LocalStorage persistence

### User Interactions
- Click department row to edit its data
- Tab through monthly inputs efficiently
- Hover charts for detailed tooltips
- Click column headers to sort

### Data Handling
- Initial data loaded from embedded JSON
- All changes stored in memory and LocalStorage
- Real-time recalculation on any data change
- Formatted currency display (USD with commas)

### Edge Cases
- Division by zero when actual = 0 and budget = 0
- Negative values allowed for adjustments
- Empty department names default to "Department N"
- Maximum value: 999,999,999,999

## Acceptance Criteria

1. Dashboard loads with all 4 KPI cards showing correct totals
2. Department comparison chart shows all departments with accurate bars
3. Monthly trend chart displays 12 months of data correctly
4. Editing any budget value immediately updates all affected charts
5. All numbers display with proper formatting (commas, currency symbols)
6. LocalStorage saves data and persists across page reloads
7. No console errors on load or interaction
8. Responsive layout works on all specified breakpoints
9. All animations are smooth (60fps)
10. Color-coded execution rates clearly indicate status (green/amber/red)
