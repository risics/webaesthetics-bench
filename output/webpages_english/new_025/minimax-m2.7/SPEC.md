# Server Monitoring Dashboard - Specification

## 1. Project Overview
- **Project name**: Server Monitoring Dashboard
- **Type**: Single-page web dashboard (vanilla HTML/CSS/JS)
- **Core functionality**: Real-time server status monitoring with CPU/memory charts, alert list, and response time heatmap
- **Target users**: DevOps engineers and system administrators monitoring server infrastructure

## 2. UI/UX Specification

### Layout Structure
- **Header**: Fixed top bar (60px height) with logo, title, current time, and connection status indicator
- **Main Grid**: 2-column layout on large screens
  - Left column (60%): Server status cards, CPU/Memory charts
  - Right column (40%): Alert list, Response time heatmap
- **Responsive breakpoints**:
  - >= 1400px: Full 2-column layout
  - < 1400px: Single column stack
- **Gap between cards**: 20px
- **Card padding**: 24px

### Visual Design

#### Color Palette
- **Background**: #0a0e17 (deep space black)
- **Card background**: #111827 (dark slate)
- **Card border**: #1f2937 (muted border)
- **Primary accent**: #00d4aa (cyber teal)
- **Secondary accent**: #6366f1 (electric indigo)
- **Warning**: #f59e0b (amber)
- **Danger**: #ef4444 (red)
- **Success**: #22c55e (green)
- **Text primary**: #f9fafb (near white)
- **Text secondary**: #9ca3af (cool gray)
- **Text muted**: #6b7280 (darker gray)

#### Typography
- **Font family**: 'JetBrains Mono' for data/metrics, 'Inter' for labels/text
- **Header title**: 20px, weight 600
- **Card titles**: 14px, weight 600, uppercase, letter-spacing 1px
- **Metric values**: 32px, weight 700
- **Body text**: 13px, weight 400
- **Small labels**: 11px, weight 500

#### Spacing System
- **Card border-radius**: 12px
- **Card shadow**: 0 4px 24px rgba(0, 0, 0, 0.4)
- **Inner element spacing**: 16px
- **Chart height**: 200px for line charts, 240px for heatmap

### Components

#### Server Status Cards (4 servers)
- Server name and IP address
- Status indicator dot (animated pulse for online)
- Uptime display
- Quick stats: CPU %, Memory %, Disk %
- Each card has subtle gradient border on hover

#### CPU Usage Chart (Line Chart)
- Smooth curved line with gradient fill below
- Y-axis: 0-100%
- X-axis: Last 20 data points (simulated real-time)
- Animated line drawing on load
- Current value tooltip on hover

#### Memory Usage Chart (Area Chart)
- Similar styling to CPU chart
- Different color (indigo instead of teal)
- Shows used/total GB in legend

#### Alert List
- Scrollable list (max 6 visible items)
- Each alert shows:
  - Severity icon (critical/warning/info)
  - Server name
  - Alert message
  - Timestamp (relative: "2m ago")
- Color-coded left border by severity
- New alerts animate in from top

#### Response Time Heatmap
- Grid of colored cells
- X-axis: Time (last 24 hours, 1-hour buckets)
- Y-axis: Server names
- Cell color: green (<100ms) -> yellow (<300ms) -> red (>300ms)
- Tooltip showing exact response time on hover

### Animations
- Pulse animation on online status indicators
- Smooth chart line transitions (1s ease)
- Fade-in for new alerts
- Subtle glow effect on critical alerts
- Card hover: slight scale (1.01) and border glow

## 3. Functionality Specification

### Core Features

#### Real-time Data Simulation
- Simulate 4 servers with IDs: web-01, web-02, api-01, db-01
- Update interval: 2 seconds
- Data range randomization within realistic bounds

#### Server Status
- Each server has: status (online/warning/offline), uptime, CPU, memory, disk, response_time
- Status changes probabilistically (5% chance of warning, 1% chance of offline per cycle)

#### CPU Chart
- Rolling window of 20 data points
- Each server gets one line (4 lines total)
- Color-coded per server

#### Memory Chart
- Shows percentage used per server
- Different visual style from CPU

#### Alert System
- Generate alerts when:
  - CPU > 90% (critical)
  - Memory > 85% (warning)
  - Response time > 500ms (critical)
  - Server goes offline (critical)
- Keep last 20 alerts
- Auto-dismiss resolved alerts after 5 minutes

#### Response Time Heatmap
- 24-hour window, 1-hour buckets
- 4 servers (rows) x 24 hours (columns)
- Color scale based on response time thresholds

### Data Handling
- All data generated client-side (no backend)
- Historical data stored in arrays
- Chart.js library for charts via CDN

### Edge Cases
- Handle window resize for chart responsiveness
- Clamp values to valid ranges
- Handle missing/null server data gracefully

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with specified color palette applied
- [ ] All 4 server cards visible with status indicators
- [ ] CPU chart shows smooth lines with gradient fill
- [ ] Memory chart displays correctly
- [ ] Alert list scrolls and shows color-coded entries
- [ ] Heatmap displays 24x4 grid with color gradient
- [ ] All text uses specified fonts
- [ ] Cards have proper shadows and rounded corners

### Functional Checkpoints
- [ ] Data updates every 2 seconds
- [ ] Status indicators animate (pulse)
- [ ] Charts update smoothly without flicker
- [ ] New alerts appear with animation
- [ ] Connection status indicator shows "Connected"
- [ ] Current time displays in header
- [ ] Responsive layout works at different widths

### Performance
- [ ] No console errors
- [ ] Smooth animations (60fps target)
- [ ] No memory leaks from chart updates
