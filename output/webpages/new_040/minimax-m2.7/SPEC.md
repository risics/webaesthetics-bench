# Logistics Anomaly Warning Monitoring System - Specification

## 1. Project Overview

**Project Name:** Logistics Anomaly Warning Monitor
**Project Type:** Single-page Dashboard (index.html)
**Core Functionality:** Real-time monitoring and management of logistics exceptions with alert statistics, trend analysis, and work order management
**Target Users:** Logistics operations team, warehouse managers, dispatch supervisors

---

## 2. UI/UX Specification

### Layout Structure

**Overall Layout:**
- Fixed header with system title and current time
- Main content area with 2-column responsive grid
- Left column (60%): Statistics cards, charts, and trend analysis
- Right column (40%): Work order list and controls
- Full-width footer with system status

**Responsive Breakpoints:**
- Desktop: > 1200px (full 2-column layout)
- Tablet: 768px - 1200px (stacked single column)
- Mobile: < 768px (condensed cards, horizontal scroll for table)

### Visual Design

**Color Palette:**
- Primary Background: `#0a0e19` (deep navy)
- Secondary Background: `#111827` (card background)
- Tertiary Background: `#1f2937` (elevated elements)
- Primary Accent: `#00d4aa` (teal/cyan - main highlight)
- Secondary Accent: `#f59e0b` (amber - warnings)
- Danger Accent: `#ef4444` (red - critical alerts)
- Info Accent: `#3b82f6` (blue - informational)
- Text Primary: `#f9fafb` (near white)
- Text Secondary: `#9ca3af` (muted gray)
- Text Muted: `#6b7280` (dimmed)
- Border Color: `#374151` (subtle borders)

**Typography:**
- Font Family: `'Inter', -apple-system, BlinkMacSystemFont, sans-serif`
- Headings:
  - H1: 28px, font-weight 700
  - H2: 20px, font-weight 600
  - H3: 16px, font-weight 600
- Body: 14px, font-weight 400
- Small/Labels: 12px, font-weight 500
- Monospace (for IDs/codes): `'JetBrains Mono', monospace`

**Spacing System:**
- Base unit: 4px
- Card padding: 24px
- Card gap: 16px
- Section gap: 24px
- Inner element gap: 12px

**Visual Effects:**
- Cards: `box-shadow: 0 4px 24px rgba(0, 0, 0, 0.3)`
- Hover states: subtle glow with accent color at 20% opacity
- Transitions: 200ms ease-out for all interactive elements
- Status indicators: pulsing glow animation for critical items
- Chart animations: 600ms ease-out on initial load

### Components

**1. Header Bar**
- System logo/icon on left
- Title: "物流异常预警监控系统"
- Real-time clock display (HH:MM:SS format, updates every second)
- User avatar placeholder with notification badge

**2. Statistics Cards Row (4 cards)**
- Total Alerts (today): Number + trend arrow + percentage change
- Critical Alerts: Red accent, count of critical-level alerts
- Pending Processing: Amber accent, count of unresolved work orders
- Resolution Rate: Teal accent, percentage of resolved vs total

**3. Charts Section**
- Left Chart: Donut/Pie chart for anomaly type distribution
  - Types: Delivery Delay, Damage, Loss, Signature Missing, Address Error, System Timeout
  - Interactive legend with hover highlights
- Right Chart: Area/Line chart for 7-day trend
  - X-axis: Last 7 days
  - Y-axis: Alert count
  - Stacked by severity level

**4. Work Order List Panel**
- Panel header with:
  - Title: "异常工单列表"
  - Total count badge
  - Batch action buttons (when items selected)
- Filter bar:
  - Search input (by order ID, tracking number)
  - Status dropdown (All, Pending, Processing, Resolved, Closed)
  - Severity dropdown (All, Critical, High, Medium, Low)
  - Type dropdown (All types)
  - Date range picker (from - to)
- Sort controls:
  - Sort by: Date, Severity, Status
  - Sort order: Ascending/Descending toggle

**5. Work Order Table**
- Columns: Checkbox, Order ID, Type, Severity, Status, Created Time, Assignee, Actions
- Row hover highlight
- Click to expand row details (inline expansion)
- Batch select with select-all checkbox
- Action buttons: View, Assign, Resolve, Close

**6. Batch Action Bar (appears when items selected)**
- Selected count display
- Actions: Batch Assign, Batch Resolve, Batch Export
- Clear selection button

**7. Footer Status Bar**
- System status indicator (Online/Degraded/Offline)
- Last sync timestamp
- Total system alerts processed count

---

## 3. Functionality Specification

### Core Features

**F1. Alert Statistics Display**
- Real-time counter animations on load
- Trend indicators comparing to previous day
- Color-coded severity levels
- Auto-refresh every 30 seconds (simulated)

**F2. Anomaly Type Distribution Chart**
- Interactive donut chart
- Click on segment to filter work order list
- Hover shows exact count and percentage
- Animated draw-in effect on load

**F3. 7-Day Trend Analysis Chart**
- Stacked area chart showing severity breakdown
- Tooltip on hover with exact values
- Responsive axis labels
- Gradient fill under lines

**F4. Work Order List Management**
- Paginated table (15 items per page)
- Inline row expansion for full details
- Status badges with color coding
- Severity indicators (icon + color)

**F5. Filtering & Search**
- Real-time search (debounced 300ms)
- Multi-filter combination (AND logic)
- Clear all filters button
- URL-like filter state in memory

**F6. Sorting**
- Click column header to sort
- Visual indicator for current sort
- Multi-column sort not required
- Default sort: Date descending

**F7. Batch Processing**
- Checkbox selection (individual + select all)
- Batch assign to assignee dropdown
- Batch status update
- Batch export to CSV (simulated)
- Confirmation modal for destructive actions

**F8. Individual Work Order Actions**
- View: Opens detail modal/expanded view
- Assign: Dropdown to select assignee
- Resolve: Mark as resolved with optional note
- Close: Close the work order (requires confirmation)

### Data Structure

```javascript
// Work Order
{
  id: "WO-2024-XXXXX",
  orderId: "ORD-XXXXXXXX",
  trackingNumber: "SF1234567890",
  type: "delivery_delay" | "damage" | "loss" | "signature_missing" | "address_error" | "system_timeout",
  severity: "critical" | "high" | "medium" | "low",
  status: "pending" | "processing" | "resolved" | "closed",
  assignee: string | null,
  customerName: string,
  customerPhone: string,
  address: string,
  description: string,
  createdAt: Date,
  updatedAt: Date,
  resolvedAt: Date | null,
  notes: string[]
}

// Statistics
{
  totalAlerts: number,
  totalAlertsChange: number, // percentage
  criticalAlerts: number,
  pendingProcessing: number,
  resolutionRate: number,
  resolutionRateChange: number
}

// Chart Data - Type Distribution
{
  labels: string[],
  values: number[],
  colors: string[]
}

// Chart Data - Trend
{
  dates: string[],
  critical: number[],
  high: number[],
  medium: number[],
  low: number[]
}
```

### User Interactions & Flows

1. **Page Load:** Fetch/initialize data, animate counters, draw charts
2. **Filter Work Orders:** Select filters → list updates in real-time → URL state updated
3. **Sort Work Orders:** Click column header → re-sort → visual feedback
4. **Select Work Order:** Click checkbox → update selection count → show batch bar
5. **Batch Assign:** Select items → click Assign → select assignee → confirm → update
6. **View Details:** Click row → expand inline → show full information
7. **Chart Interaction:** Hover segments → highlight + tooltip → click to filter

### Edge Cases

- Empty state: Show "No work orders found" message when filters return no results
- Loading state: Skeleton loaders for cards and table
- Error state: Graceful degradation with retry option
- Large dataset: Virtual scrolling not required (pagination sufficient)
- Long text: Truncate with ellipsis, show full on hover

---

## 4. Acceptance Criteria

### Visual Checkpoints

- [ ] Header displays with correct title and live clock
- [ ] All 4 statistics cards visible with correct colors
- [ ] Donut chart renders with 6 color segments
- [ ] 7-day trend chart renders with stacked areas
- [ ] Work order table displays with all columns
- [ ] Filter controls are all functional
- [ ] Sort indicators display correctly
- [ ] Batch action bar appears when items selected

### Functional Checkpoints

- [ ] Clock updates every second
- [ ] Statistics animate on initial load
- [ ] Search filters work orders in real-time
- [ ] All dropdown filters work correctly
- [ ] Table sorting works on all columns
- [ ] Row expansion shows full details
- [ ] Checkbox selection works individually and batch
- [ ] Batch assign updates selected items
- [ ] Chart hover shows tooltips
- [ ] Clicking chart segment filters work orders
- [ ] Empty state shows when no results
- [ ] Status badges show correct colors

### Technical Checkpoints

- [ ] Single index.html file
- [ ] All CSS inline in <style> tag
- [ ] All JavaScript inline in <script> tag
- [ ] No external dependencies except CDN fonts
- [ ] Responsive layout works on mobile/tablet/desktop
- [ ] No console errors
- [ ] Smooth animations (no jank)
