# 物流运输管理系统 - 路线追踪地图页面规格说明书

## 1. Project Overview

**Project Name**: 物流路线追踪系统 (Logistics Route Tracking System)
**Project Type**: Single-page web application (HTML/CSS/JS)
**Core Functionality**: A comprehensive logistics tracking interface that allows users to search waybills, visualize route status on interactive maps, view node details, and switch between different map views.
**Target Users**: Logistics managers, warehouse operators, customer service representatives, and end customers tracking shipments.

---

## 2. UI/UX Specification

### 2.1 Layout Structure

**Overall Layout**: Full viewport height with three main sections
- **Header Bar** (height: 64px): Logo, navigation tabs, user info
- **Main Content Area** (flexible):
  - **Left Panel** (width: 380px, collapsible): Waybill search + list
  - **Map Container** (flexible): Interactive map with route visualization
  - **Right Panel** (width: 320px, collapsible): Node detail information
- **Footer Bar** (height: 48px): Status bar with system info

**Responsive Breakpoints**:
- Desktop: > 1200px (full three-column layout)
- Tablet: 768px - 1200px (hide right panel by default)
- Mobile: < 768px (single column, panels as overlays)

### 2.2 Visual Design

**Color Palette**:
- Primary: `#1a73e8` (Blue - main actions, active states)
- Secondary: `#34a853` (Green - success, delivered)
- Accent: `#ea4335` (Red - alerts, delays)
- Warning: `#fbbc04` (Yellow - in-transit, pending)
- Background Primary: `#f8fafc` (Light gray)
- Background Secondary: `#ffffff` (White)
- Background Dark: `#1e293b` (Dark slate - header/footer)
- Text Primary: `#1e293b`
- Text Secondary: `#64748b`
- Text Light: `#ffffff`
- Border: `#e2e8f0`

**Typography**:
- Font Family: `"Inter", "PingFang SC", "Microsoft YaHei", sans-serif`
- Headings:
  - H1: 28px, weight 700
  - H2: 22px, weight 600
  - H3: 18px, weight 600
- Body: 14px, weight 400
- Small/Caption: 12px, weight 400
- Monospace (tracking numbers): `"JetBrains Mono", "Consolas", monospace`

**Spacing System**:
- Base unit: 4px
- XS: 4px, S: 8px, M: 16px, L: 24px, XL: 32px, XXL: 48px
- Card padding: 16px
- Section gap: 24px

**Visual Effects**:
- Card shadows: `0 1px 3px rgba(0,0,0,0.1), 0 1px 2px rgba(0,0,0,0.06)`
- Elevated shadows: `0 10px 15px -3px rgba(0,0,0,0.1), 0 4px 6px -2px rgba(0,0,0,0.05)`
- Border radius: 8px (cards), 6px (buttons), 4px (inputs)
- Transitions: 200ms ease-out for interactions

### 2.3 Components

**Header Bar**:
- Logo (left): Icon + "LogiTrack" text
- Navigation Tabs: "路线追踪", "运单管理", "数据分析"
- User Area: Avatar + dropdown menu

**Search Panel (Left)**:
- Search input with icon, placeholder: "输入运单号/收货人/手机号搜索"
- Filter dropdowns: Status, Date Range
- Waybill List:
  - Card-based items showing: tracking number, status badge, origin → destination, ETA
  - Hover: elevated shadow, subtle scale
  - Selected: left border accent (primary blue)

**Map Container (Center)**:
- Full interactive map using Leaflet.js
- Map tiles: CartoDB Voyager (default), Satellite, Terrain
- Route polylines with animated dashes
- Custom markers for nodes:
  - Warehouse: square icon, blue
  - Distribution Center: circle icon, orange
  - Delivery Point: triangle icon, green
  - Current Location: pulsing red dot

**Node Detail Panel (Right)**:
- Node card showing:
  - Node name and type
  - Arrival/Departure times
  - Status with timeline
  - Package count
  - Expandable details

**Status Badges**:
- Pending: Gray background, dark text
- Picked Up: Blue background, white text
- In Transit: Yellow background, dark text
- Out for Delivery: Orange background, white text
- Delivered: Green background, white text
- Exception/Delay: Red background, white text

**Buttons**:
- Primary: Blue background, white text, hover darken 10%
- Secondary: White background, blue border/text
- Ghost: Transparent, text only
- Icon buttons: 40px square, rounded

---

## 3. Functionality Specification

### 3.1 Core Features

**F1: Waybill Search**
- Real-time search as user types (debounced 300ms)
- Search by: tracking number, recipient name, phone number
- Filter by status: All, Pending, In Transit, Delivered, Exception
- Sort by: Date (newest/oldest), Status
- Results displayed as scrollable list (max 50 items loaded)

**F2: Waybill List Display**
- Each waybill card shows:
  - Tracking number (monospace font)
  - Status badge (color-coded)
  - Route: City A → City B with arrow
  - ETA or delivered time
  - Last update timestamp
- Click to select and show on map
- Visual indicator for selected waybill

**F3: Route Status Visualization**
- Polyline route drawn on map
- Animated dashed line showing direction
- Color-coded segments by status:
  - Completed: Green solid
  - Current: Blue animated
  - Pending: Gray dashed
- Node markers along route
- Vehicle icon showing current position (animated)

**F4: Node Information View**
- Click node marker to show detail panel
- Node details include:
  - Name and type
  - Address
  - Arrival time
  - Departure time (if departed)
  - Processing status
  - Packages processed count
- Timeline view of node history

**F5: Map View Switching**
- Three map styles:
  - Default: Clean vector map (CartoDB Voyager)
  - Satellite: Satellite imagery
  - Terrain: Topographic map
- Zoom controls (+/- buttons)
- Full-screen toggle
- Recenter on selected waybill

### 3.2 User Interactions and Flows

**Flow 1: Search and Track Waybill**
1. User enters tracking number in search box
2. System filters waybill list in real-time
3. User clicks waybill card
4. Map zooms to route, shows polyline and nodes
5. Current location marker pulses

**Flow 2: View Node Details**
1. User clicks node marker on map
2. Right panel slides in with node information
3. Timeline shows node history
4. User can expand for more details

**Flow 3: Change Map View**
1. User clicks map style selector
2. Map transitions to new tile layer
3. Route and markers remain

### 3.3 Data Handling

**Mock Data Structure**:
```javascript
waybill: {
  id: "WB20240315001",
  status: "in_transit",
  sender: { name, phone, address, city },
  receiver: { name, phone, address, city },
  origin: { lat, lng, name },
  destination: { lat, lng, name },
  currentPosition: { lat, lng },
  eta: "2024-03-18 14:00",
  nodes: [
    {
      id: "N001",
      name: "上海分拨中心",
      type: "distribution_center",
      position: { lat, lng },
      arrivalTime: "2024-03-15 08:00",
      departureTime: "2024-03-15 10:00",
      status: "completed",
      packages: 120
    }
  ],
  timeline: [
    { time, status, location, description }
  ]
}
```

### 3.4 Edge Cases

- Empty search results: Show "未找到运单" message with illustration
- No waybill selected: Show all routes faded on map, prompt to select
- Network/map load failure: Show cached data with warning
- Invalid tracking number: Show error state with suggestion
- Very long routes: Auto-zoom to fit entire route

---

## 4. Acceptance Criteria

### 4.1 Success Conditions

- [ ] Page loads without errors in modern browsers
- [ ] Header displays logo and navigation tabs
- [ ] Search input filters waybill list correctly
- [ ] Waybill cards show all required information
- [ ] Selecting a waybill draws route on map
- [ ] Route polylines are color-coded by status
- [ ] Node markers are clickable and show details
- [ ] Right panel slides in with node information
- [ ] Map view can be switched between 3 styles
- [ ] All animations are smooth (60fps target)
- [ ] Responsive layout works at different breakpoints

### 4.2 Visual Checkpoints

1. **Initial Load**: Dark header, light main area, empty search state
2. **Search Results**: Filtered list with matching items highlighted
3. **Waybill Selected**: Card highlighted, route visible, current position marked
4. **Node Selected**: Right panel expanded, node card visible
5. **Map Tiles Changed**: Different visual style applied

### 4.3 Performance Targets

- Initial page load: < 2 seconds
- Search response: < 100ms
- Map interaction: Smooth pan/zoom
- Panel transitions: 200ms duration

---

## 5. Technical Implementation

**External Dependencies** (CDN):
- Leaflet.js v1.9.4 - Interactive maps
- Leaflet CSS
- Inter font (Google Fonts)
- Leaflet.js for map tiles

**No Build Tools**: Single HTML file with inline CSS and JavaScript

**Browser Support**: Chrome, Firefox, Safari, Edge (latest versions)
