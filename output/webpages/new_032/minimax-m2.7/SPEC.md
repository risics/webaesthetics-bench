# Budget Execution Rate Monitoring Dashboard

## Project Overview
- **Project Name**: Budget Execution Dashboard
- **Type**: Single-page interactive dashboard (SPA)
- **Core Functionality**: Real-time budget monitoring and management with execution rate tracking across departments
- **Target Users**: Finance managers, department heads, and executives

## UI/UX Specification

### Layout Structure
- **Header**: Company logo area, dashboard title, current date/time
- **Main Grid**: 2x2 responsive grid layout
  - Top-left: KPI summary cards (4 metrics)
  - Top-right: Department comparison bar chart
  - Bottom-left: Monthly trend line chart
  - Bottom-right: Budget data table with edit capability
- **Sidebar**: Navigation/filter panel (collapsible)
- **Footer**: Last sync timestamp, version info

### Responsive Breakpoints
- Desktop: > 1200px (full 2x2 grid)
- Tablet: 768px - 1200px (2-column stacked)
- Mobile: < 768px (single column stack)

### Visual Design

#### Color Palette
- Primary: `#1a1a2e` (deep navy)
- Secondary: `#16213e` (dark blue)
- Accent: `#e94560` (coral red)
- Success: `#4ade80` (green)
- Warning: `#fbbf24` (amber)
- Background: `#0f0f1a` (near black)
- Card Background: `#1e1e30` (dark card)
- Text Primary: `#f1f5f9` (off-white)
- Text Secondary: `#94a3b8` (slate gray)
- Border: `#2d2d44` (subtle border)

#### Typography
- Font Family: 'Inter', system-ui, sans-serif
- Headings: 600 weight
  - H1: 28px, H2: 22px, H3: 18px
- Body: 400 weight, 14px
- Data/Numbers: 'JetBrains Mono', monospace, 14px
- Small text: 12px

#### Spacing System
- Base unit: 8px
- Card padding: 24px
- Gap between cards: 24px
- Section margins: 32px

#### Visual Effects
- Card shadow: `0 4px 24px rgba(0,0,0,0.4)`
- Hover transitions: 0.2s ease
- Progress bars: animated gradient fill
- Chart animations: 0.6s ease-out on load
- Glow effect on accent elements: `0 0 20px rgba(233,69,96,0.3)`

### Components

#### KPI Cards (4 total)
- Total Budget (with currency symbol)
- Total Spent
- Overall Execution Rate (percentage with circular progress)
- Remaining Budget
- States: default, hover (slight lift), loading (pulse animation)

#### Department Bar Chart
- Horizontal bar chart
- Bars show execution rate with color coding:
  - Green: 80-100%
  - Amber: 50-79%
  - Red: <50%
- Hover: tooltip with exact values
- Click: filter data table to that department

#### Monthly Trend Chart
- Dual-line chart (Budget vs Actual)
- Area fill under actual line
- Interactive legend to toggle lines
- Hover: crosshair with values
- X-axis: months, Y-axis: amounts

#### Budget Data Table
- Columns: Department, Budget, Spent, Execution Rate, Status, Actions
- Editable cells (double-click to edit)
- Inline edit with validation
- Save/Cancel buttons per row
- Status badges: On Track (green), At Risk (amber), Over Budget (red)
- Pagination: 10 rows per page

#### Edit Modal
- Form fields: Department, Budget, Spent, Month
- Validation on all fields
- Save and Cancel buttons
- Confirmation before saving

## Functionality Specification

### Core Features
1. **KPI Dashboard**: Display total budget, spent, execution rate, remaining
2. **Department Comparison**: Visual bar chart comparing all departments
3. **Trend Analysis**: Line chart showing budget vs actual over 6 months
4. **Data Editing**: Edit budget/spent values with immediate chart updates
5. **Auto-sync**: Simulated sync updates every 30 seconds
6. **Export**: Export data as CSV

### User Interactions
- Click KPI card: Highlight corresponding chart section
- Hover chart elements: Show detailed tooltips
- Double-click table cell: Enter edit mode
- Submit edit: Validate and update all related visualizations
- Filter dropdown: Filter by department

### Data Handling
- Mock data stored in JavaScript arrays
- All operations client-side (no backend)
- State management via vanilla JS
- Chart updates via library (Chart.js via CDN)

### Edge Cases
- Zero budget: Show "N/A" for execution rate
- Negative values: Prevent via validation
- Empty departments: Show placeholder message
- Large numbers: Format with thousand separators

## Acceptance Criteria
1. Dashboard loads with 4 KPI cards showing correct totals
2. Bar chart displays all 6 departments with correct execution rates
3. Line chart shows 6 months of budget vs actual data
4. Data table is editable and validates input
5. All edits immediately reflect in charts and KPIs
6. Charts animate on initial load
7. Responsive layout works on tablet/mobile
8. No console errors on load or interaction
