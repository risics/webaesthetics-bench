# Route Tracking Map Page Specification

## 1. Project Overview

- **Project Name**: Route Tracking Map - Logistics TMS
- **Type**: Single-page web application (index.html)
- **Core Functionality**: A logistics transportation management interface for tracking shipments, visualizing route status on a map, searching waybills, and viewing node information
- **Target Users**: Logistics coordinators, fleet managers, and supply chain operators

## 2. UI/UX Specification

### Layout Structure

- **Container**: Full viewport, no scroll on body
- **Header**: Fixed top bar (height: 64px)
- **Main Content**: Flex row layout below header
  - **Left Panel**: Waybill list sidebar (width: 380px, collapsible)
  - **Center**: Map view (flexible width)
  - **Right Panel**: Node detail sidebar (width: 320px, collapsible)
- **Responsive Breakpoints**:
  - Desktop: ≥1200px (all panels visible)
  - Tablet: 768px-1199px (panels overlay as drawers)
  - Mobile: <768px (bottom sheet for lists, full-screen map)

### Visual Design

**Color Palette**
- Primary: `#1a73e8` (Google Blue)
- Primary Dark: `#1557b0`
- Secondary: `#34a853` (Success Green)
- Accent: `#ea4335` (Alert Red)
- Warning: `#fbbc04` (Amber)
- Background: `#f8f9fa`
- Surface: `#ffffff`
- Border: `#e0e0e0`
- Text Primary: `#202124`
- Text Secondary: `#5f6368`
- Text Disabled: `#9aa0a6`

**Typography**
- Font Family: `'Inter', 'Segoe UI', system-ui, sans-serif`
- Header Title: 20px, font-weight 600
- Section Headers: 16px, font-weight 600
- Body Text: 14px, font-weight 400
- Caption/Meta: 12px, font-weight 400
- Line Height: 1.5

**Spacing System**
- Base unit: 8px
- XS: 4px, S: 8px, M: 16px, L: 24px, XL: 32px
- Card padding: 16px
- Gap between elements: 12px

**Visual Effects**
- Card shadow: `0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.24)`
- Hover shadow: `0 3px 6px rgba(0,0,0,0.15), 0 2px 4px rgba(0,0,0,0.12)`
- Border radius: 8px (cards), 4px (buttons/inputs)
- Transitions: 200ms ease-out

### Components

**Header Bar**
- Logo/title on left
- View toggle buttons (Map/List) center-right
- Collapse sidebar buttons

**Search Bar**
- Full-width input with search icon
- Placeholder: "Search waybill number, destination..."
- Clear button on input
- Filter dropdown for status

**Waybill Card**
- Waybill number (bold, clickable)
- Origin → Destination with arrow icon
- Status badge (colored pill)
- Progress bar showing route completion
- Last update timestamp
- Driver/Vehicle info
- Hover: lift effect with shadow

**Status Badge Colors**
- Pending: `#fbbc04` text on `#fef7e0` bg
- In Transit: `#1a73e8` text on `#e8f0fe` bg
- Delivered: `#34a853` text on `#e6f4ea` bg
- Delayed: `#ea4335` text on `#fce8e6` bg

**Map Markers**
- Origin node: Green circle with dot
- Destination node: Red circle with flag
- Intermediate node: Blue circle
- Current position: Pulsing blue marker with ring animation
- Completed segment: Solid blue line
- Remaining segment: Dashed gray line

**Node Detail Panel**
- Node name header
- Status indicator
- Arrival/Departure times
- Handling instructions
- Contact info
- Adjacent nodes list

**Map Controls**
- Zoom +/- buttons (top-right)
- Fullscreen toggle
- Current location button
- Map type selector (Roadmap/Satellite)

## 3. Functionality Specification

### Core Features

**Waybill Search & List Display**
- Search input with debounce (300ms)
- Filter by status (All/Pending/In Transit/Delayed/Delayed)
- Sort by date, status, or waybill number
- Paginated list (10 items per page)
- Click waybill to show route on map
- Selected waybill highlighted in list

**Route Status Visualization**
- Route polyline drawn on map connecting all nodes
- Color-coded segments (completed=blue, remaining=gray dashed)
- Animated current position marker
- Node markers with status icons
- Click node to show detail panel
- Hover node to show tooltip

**Node Information Viewing**
- Click marker/node to open detail panel
- Shows: node name, type, ETA, status, notes
- Edit notes capability (local state)
- Timeline of events at that node

**Map View Switching**
- Toggle between Map view and List view
- Map view: full interactive map with Leaflet
- List view: condensed table format
- Smooth transition animation

### User Interactions
- Search: type in input → filtered results
- Select waybill: click card → map centers on route
- Click map marker: opens node detail panel
- Toggle sidebars: button clicks collapse/expand
- Zoom map: scroll wheel or +/- buttons
- Pan map: drag

### Data Handling
- Mock data array of waybills
- Each waybill has: id, number, origin, destination, status, nodes[], currentNodeIndex, driver, vehicle, timestamps
- Node has: id, name, lat, lng, type, status, eta, notes
- Local state management (no persistence)

### Edge Cases
- No search results: show empty state message
- Waybill with single node: show just that marker
- All sidebars collapsed: map takes full width
- Mobile: touch-friendly larger tap targets

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Header bar displays with correct styling
- [ ] Search input functional with clear button
- [ ] Waybill cards show all required information
- [ ] Status badges display correct colors
- [ ] Map renders with correct tile layer
- [ ] Markers display at correct positions
- [ ] Route polylines connect all nodes
- [ ] Node detail panel slides in when marker clicked
- [ ] Sidebars collapse/expand smoothly
- [ ] View toggle switches between Map/List modes

### Functional Checkpoints
- [ ] Search filters waybill list in real-time
- [ ] Status filter works correctly
- [ ] Clicking waybill centers map on route
- [ ] Clicking marker opens node detail
- [ ] Zoom controls work
- [ ] Sidebar toggle buttons work
- [ ] Mobile responsive behavior triggers at breakpoint

### Performance
- [ ] Initial load < 2 seconds
- [ ] Search response < 100ms
- [ ] Map pan/zoom smooth (60fps)