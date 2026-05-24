# Server Monitoring Dashboard - SPEC.md

## 1. Project Overview

- **Project Name**: Server Monitoring Dashboard (服务器监控大屏)
- **Project Type**: Single-page Web Application (HTML/CSS/JS)
- **Core Functionality**: A real-time large-screen monitoring dashboard displaying server health, CPU/memory metrics, alerts, and response time heatmaps
- **Target Users**: DevOps engineers, system administrators, NOC teams

## 2. UI/UX Specification

### Layout Structure

- **Grid System**: CSS Grid with 12-column layout
- **Header**: Full-width top bar with logo, title, and current time
- **Main Content**: 3-column layout for main metrics
- **Responsive**: Optimized for 1920x1080 large screens (primary), scalable down

```
+--------------------------------------------------+
|  HEADER (Logo + Title + Live Clock)              |
+--------------------------------------------------+
|  SERVER STATUS CARDS (4 servers in row)          |
+--------------------------------------------------+
|  CPU CHART    |  MEMORY CHART    |  ALERTS LIST  |
|  (line/area)  |  (line/area)     |  (scrollable) |
+--------------------------------------------------+
|  RESPONSE TIME HEATMAP (full-width grid)        |
+--------------------------------------------------+
```

### Visual Design

**Color Palette**
- Background: `#0a0e27` (deep navy)
- Card Background: `#1a1f3a` (dark blue-gray)
- Primary Accent: `#00d4ff` (cyan)
- Secondary Accent: `#7c3aed` (purple)
- Success: `#10b981` (emerald)
- Warning: `#f59e0b` (amber)
- Danger: `#ef4444` (red)
- Text Primary: `#e2e8f0` (light gray)
- Text Secondary: `#94a3b8` (muted gray)

**Typography**
- Font Family: `'JetBrains Mono', 'Fira Code', monospace` for data; `'Inter', sans-serif` for labels
- Title: 32px bold
- Card Headers: 18px semibold
- Data Values: 28px bold
- Labels: 14px regular

**Spacing System**
- Card Padding: 24px
- Grid Gap: 20px
- Section Margin: 24px

**Visual Effects**
- Cards: `box-shadow: 0 4px 20px rgba(0, 212, 255, 0.1)`
- Glow effects on critical alerts
- Subtle gradient overlays on charts
- Pulse animation on live indicators

### Components

1. **Header Bar**
   - Logo (inline SVG pulse icon)
   - Dashboard title
   - Live digital clock (HH:MM:SS format, updates every second)
   - Connection status indicator (green dot with pulse)

2. **Server Status Cards** (x4)
   - Server name and IP
   - Status indicator (Online/Warning/Offline)
   - CPU usage bar
   - Memory usage bar
   - Uptime display
   - States: normal (cyan border), warning (amber border), critical (red border)

3. **CPU Usage Chart**
   - Line/area chart showing last 60 data points
   - Y-axis: 0-100%
   - X-axis: time (last 5 minutes, 5-second intervals)
   - Gradient fill under line
   - Current value display in corner

4. **Memory Usage Chart**
   - Same style as CPU chart
   - Different color (purple gradient)

5. **Alert List**
   - Scrollable list (max 8 visible items)
   - Each alert shows: severity icon, message, timestamp
   - Color-coded by severity (critical/warning/info)
   - Timestamp in relative format ("2 min ago")

6. **Response Time Heatmap**
   - Grid of servers (rows) x time periods (columns)
   - Cell colors based on response time:
     - < 100ms: `#10b981` (green)
     - 100-300ms: `#f59e0b` (amber)
     - 300-500ms: `#ef4444` (red)
     - > 500ms: `#7f1d1d` (dark red)
   - Hover tooltip showing exact ms value

## 3. Functionality Specification

### Core Features

1. **Real-time Data Simulation**
   - Simulated server metrics updating every 2 seconds
   - Random fluctuation within realistic bounds
   - Occasional alert generation

2. **Server Status Cards**
   - Display 4 servers: web-01, web-02, db-01, cache-01
   - Real-time CPU and memory percentage
   - Status derived from current metrics

3. **CPU Chart**
   - Rolling 60-point data series
   - Smooth animation on new data
   - Auto-scaling Y-axis with fixed 0-100%

4. **Memory Chart**
   - Same behavior as CPU chart
   - Independent data series

5. **Alert System**
   - Auto-generate alerts when thresholds exceeded
   - CPU > 85%: Warning alert
   - CPU > 95%: Critical alert
   - Memory > 90%: Warning alert
   - Server offline detection
   - Alerts fade from red → amber → green over time

6. **Heatmap**
   - 4 servers x 12 time periods
   - Color intensity based on response time
   - Updates every 10 seconds

### Data Handling
- All data generated client-side (simulated)
- No persistence required
- Smooth transitions between data states

### Edge Cases
- Handle single server offline scenario
- Prevent alert list overflow (max 50 items, FIFO)
- Graceful degradation if chart library fails

## 4. Acceptance Criteria

- [ ] Dashboard loads without errors
- [ ] Header displays correct time updating in real-time
- [ ] All 4 server cards display with live metrics
- [ ] CPU chart updates smoothly every 2 seconds
- [ ] Memory chart updates smoothly every 2 seconds
- [ ] Alerts appear when thresholds exceeded
- [ ] Heatmap renders with correct color coding
- [ ] Hover states work on all interactive elements
- [ ] No console errors
- [ ] Visual design matches dark theme specification
