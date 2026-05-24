# Server Alarm Management System - Specification

## 1. Project Overview

- **Project Name**: Server Alarm Management Dashboard
- **Type**: Single-page web application (vanilla JS + CSS)
- **Core Functionality**: Comprehensive alarm management interface with real-time statistics, filtering, detailed views with charts, and batch operations
- **Target Users**: System administrators and DevOps engineers monitoring server infrastructure

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────────┐
│ Header: Logo + System Title + Current Time + User Info      │
├─────────────────────────────────────────────────────────────┤
│ Statistics Cards Row (4 cards)                             │
│ [Critical] [Warning] [Info] [Total]                         │
├─────────────────────────────────────────────────────────────┤
│ Filter Bar + Action Buttons                                 │
│ [Search] [Severity▼] [Status▼] [Time Range▼] [Type▼]      │
│ [Refresh] [Export] [Batch Acknowledge] [Batch Resolve]     │
├─────────────────────────────────────────────────────────────┤
│ Alarm Table                                                 │
│ ┌────┬───────┬─────────┬────────┬────────┬────────┬───────┐ │
│ │ ☐  │ ID    │ Title   │ Server │ Severity│ Status │ Time  │ │
│ ├────┼───────┼─────────┼────────┼────────┼────────┼───────┤ │
│ │    │       │         │        │        │        │       │ │
│ └────┴───────┴─────────┴────────┴────────┴────────┴───────┘ │
│ [Pagination]                                                 │
├─────────────────────────────────────────────────────────────┤
│ Alarm Detail Modal (when row clicked)                       │
│ - Overview Tab: Basic info + Description                    │
│ - Metrics Tab: Performance charts (CPU, Memory, Network)     │
│ - Timeline Tab: Event history                               │
└─────────────────────────────────────────────────────────────┘
```

### Responsive Breakpoints
- Desktop: >= 1200px (full layout)
- Tablet: 768px - 1199px (condensed stats, scrollable table)
- Mobile: < 768px (stacked cards, simplified table)

### Visual Design

**Color Palette**
- Primary Background: `#0a0e27` (deep navy)
- Secondary Background: `#13186a` (card background)
- Card Background: `rgba(19, 24, 106, 0.6)` (glassmorphism)
- Primary Accent: `#00d4ff` (cyan glow)
- Success: `#00ff88` (green)
- Warning: `#ffaa00` (amber)
- Critical: `#ff3366` (red)
- Info: `#6366f1` (indigo)
- Text Primary: `#e2e8f0`
- Text Secondary: `#94a3b8`
- Border: `rgba(0, 212, 255, 0.2)`

**Typography**
- Font Family: `'JetBrains Mono', 'Fira Code', monospace` (tech feel)
- Headings: 24px bold, 18px semibold
- Body: 14px regular
- Small/Labels: 12px
- Letter spacing: 0.5px for labels

**Spacing System**
- Base unit: 8px
- Card padding: 24px
- Gap between cards: 16px
- Section margin: 24px

**Visual Effects**
- Cards: `backdrop-filter: blur(20px)` with subtle border glow
- Stat cards: Animated gradient borders on hover
- Buttons: Glow effect on hover, scale 1.02
- Table rows: Highlight glow on hover
- Severity badges: Pulsing animation for critical
- Charts: Gradient fills with animated draw-in

### Components

**Statistics Cards**
- Icon + count + label
- Gradient background based on severity
- Animated counter on load
- Hover: lift with shadow

**Filter Bar**
- Search input with icon
- Dropdown selects with custom styling
- Active filters shown as removable tags
- Clear all button when filters active

**Alarm Table**
- Fixed header, scrollable body
- Row checkbox for batch selection
- Severity badge (colored pill)
- Status badge (outline style)
- Hover highlight
- Click to open detail modal
- Sortable columns (click header)

**Alarm Detail Modal**
- Overlay with blur backdrop
- Tab navigation (Overview/Metrics/Timeline)
- Close button (X) and ESC key
- Overview: Key-value pairs grid
- Metrics: Line charts (Chart.js via CDN)
- Timeline: Vertical event list

**Batch Action Buttons**
- Disabled state when no selection
- Confirmation tooltip on hover
- Loading state during operation
- Success/error toast notification

## 3. Functionality Specification

### Core Features

**1. Statistics Dashboard**
- Display counts: Critical, Warning, Info, Total
- Real-time update simulation (random data)
- Auto-refresh every 30 seconds
- Click card to filter table by that severity

**2. Alarm List & Filtering**
- Columns: Checkbox, ID, Title, Server, Severity, Status, Created Time, Actions
- Filter by:
  - Text search (title, server name)
  - Severity (Critical, Warning, Info)
  - Status (Active, Acknowledged, Resolved)
  - Time range (Last hour, 6h, 24h, 7d, Custom)
  - Type (CPU, Memory, Disk, Network, Service)
- Pagination: 10 items per page, page selector
- Sort by: Time (default desc), Severity, Status

**3. Alarm Detail View**
- Modal popup with tabs
- Overview Tab:
  - Alarm ID, Title, Description
  - Server name, IP address
  - Severity, Status, Created time
  - Acknowledged by, Resolved by (if applicable)
- Metrics Tab:
  - CPU Usage chart (line, last 1 hour)
  - Memory Usage chart (line)
  - Network I/O chart (line)
  - Disk Usage chart (line)
  - Each chart shows threshold line
- Timeline Tab:
  - Alarm created event
  - State changes (acknowledged, resolved)
  - Any actions taken

**4. Batch Operations**
- Select multiple alarms via checkboxes
- "Select All" checkbox in header
- Batch Acknowledge: Change status to Acknowledged
- Batch Resolve: Change status to Resolved
- Confirmation before action
- Toast notification after action
- Refresh list after batch operation

### User Interactions
- Click row to view detail
- Double-click to acknowledge (if not already)
- Right-click context menu (Acknowledge, Resolve, View Details)
- Keyboard: Enter to view detail, Escape to close modal
- Pagination keyboard navigation

### Data Handling
- Mock data generated on page load
- Simulated API calls with delays
- State management in vanilla JS
- LocalStorage for user preferences (sort, filters)

### Edge Cases
- Empty state: "No alarms found" message
- Error state: "Failed to load" with retry button
- Loading state: Skeleton loaders
- Long text: Truncate with tooltip
- Many selected: Show count badge

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with cyan accents renders correctly
- [ ] Statistics cards show animated counts
- [ ] Table displays with proper column alignment
- [ ] Severity badges have correct colors and pulse animation
- [ ] Modal opens with smooth fade-in animation
- [ ] Charts render with gradient fills
- [ ] Responsive layout works on tablet/mobile widths

### Functional Checkpoints
- [ ] Filtering updates table immediately
- [ ] Multiple filters combine with AND logic
- [ ] Pagination works correctly
- [ ] Modal tabs switch without data reload
- [ ] Charts display with realistic mock data
- [ ] Batch selection checkbox works
- [ ] Batch actions update selected items
- [ ] Toast notifications appear on actions
- [ ] Auto-refresh updates statistics

### Performance
- [ ] Initial load < 2 seconds
- [ ] Filter response < 100ms
- [ ] Smooth animations (60fps)
