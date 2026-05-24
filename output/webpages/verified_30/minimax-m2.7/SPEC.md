# VastAPI Buyer - GPU Resource Management Page

## Project Overview
- **Project Name**: VastAPI Buyer GPU Manager
- **Type**: Single-page web application (SPA)
- **Core Functionality**: A comprehensive dashboard for managing GPU compute resources, including marketplace browsing, instance orchestration, and operational monitoring
- **Target Users**: AI/ML engineers, researchers, and developers who rent GPU instances from Vast.ai or similar GPU marketplaces

## UI/UX Specification

### Layout Structure
- **Header**: Fixed top navigation with logo, search bar, and user menu
- **Sidebar**: Collapsible left navigation (200px width) with section links
- **Main Content Area**: Fluid content area with padding
- **Grid Layout**: 12-column responsive grid system

### Breakpoints
- Desktop: > 1200px (full sidebar)
- Tablet: 768px - 1199px (collapsed sidebar)
- Mobile: < 768px (hidden sidebar, hamburger menu)

### Visual Design

#### Color Palette
- **Background Primary**: `#0a0a0f` (deep space black)
- **Background Secondary**: `#12121a` (card surfaces)
- **Background Tertiary**: `#1a1a24` (elevated elements)
- **Accent Primary**: `#00d4ff` (cyan glow - actions, highlights)
- **Accent Secondary**: `#7c3aed` (violet - secondary actions)
- **Accent Success**: `#10b981` (emerald - running/success states)
- **Accent Warning**: `#f59e0b` (amber - pending states)
- **Accent Danger**: `#ef4444` (red - errors, stop actions)
- **Text Primary**: `#f0f0f5` (headings, important text)
- **Text Secondary**: `#8888a0` (body text, labels)
- **Text Muted**: `#55556a` (placeholders, hints)
- **Border**: `#2a2a3a` (subtle borders)
- **Glow Effect**: `0 0 20px rgba(0, 212, 255, 0.3)` (accent glow)

#### Typography
- **Font Family**: `'JetBrains Mono', 'Fira Code', monospace` for data/numbers
- **Font Family Secondary**: `'Inter', -apple-system, sans-serif` for UI text
- **Heading XL**: 28px, weight 700
- **Heading L**: 22px, weight 600
- **Heading M**: 18px, weight 600
- **Body**: 14px, weight 400
- **Small**: 12px, weight 400
- **Code/Data**: 13px, monospace

#### Spacing System
- Base unit: 4px
- XS: 4px | S: 8px | M: 16px | L: 24px | XL: 32px | XXL: 48px

#### Visual Effects
- Card shadows: `0 4px 24px rgba(0, 0, 0, 0.4)`
- Hover transitions: 200ms ease-out
- Border radius: 8px (cards), 6px (buttons), 4px (inputs)
- Gradient accents: linear-gradient(135deg, #00d4ff 0%, #7c3aed 100%)
- Animated pulse for active instances

### Components

#### 1. Navigation Sidebar
- Logo at top with glow effect
- Nav items with icons and labels
- Active state: cyan left border + background highlight
- Hover: subtle background shift
- Collapse button at bottom

#### 2. Search & Filter Panel (Marketplace Tab)
- Search input with icon (placeholder: "Search GPUs by name, provider, location...")
- Filter chips: GPU Type, Price Range, Memory, Provider
- Sort dropdown: Price, Rating, Availability
- Grid/List view toggle
- Results count badge

#### 3. GPU Offer Cards
- Provider avatar and name
- GPU model name (large, prominent)
- Specs grid: VRAM, Price/hr, CUDA cores, Bandwidth
- Location flag + datacenter
- Rating stars
- "Deploy" CTA button
- Hover: elevate + border glow

#### 4. Instance Configuration Modal
- Step indicator (1. Select GPU → 2. Configure → 3. Launch)
- Form fields: Instance name, Duration, Max price, SSH key selection
- Image/Docker selection dropdown
- Environment variables input
- Volume mounting
- Summary panel on right
- Launch button with confirmation

#### 5. Running Instances Table
- Columns: Name, GPU, Status, IP Address, Price/hr, Uptime, Actions
- Status badges: Running (green pulse), Stopping (amber), Error (red)
- Action buttons: Console, Logs, Stop, Restart
- Row hover highlight
- Pagination controls

#### 6. Log Viewer Panel
- Full-width terminal-style display
- Monospace font with syntax highlighting
- Color-coded log levels (INFO: cyan, WARN: amber, ERROR: red)
- Auto-scroll toggle
- Search/filter within logs
- Download logs button
- Clear button
- Timestamp toggle

#### 7. Stats Dashboard Cards
- Total instances count
- Total cost (24h)
- Active GPU hours
- Utilization percentage
- Each with sparkline mini-chart

## Functionality Specification

### Core Features

#### Tab 1: Marketplace (Search & Filter)
- Display grid of available GPU offers (mock data)
- Real-time search filtering by text
- Multi-select filters: GPU model, price range slider, memory type, region
- Sort by: Price (low/high), Rating, Popularity, CUDA score
- "Deploy" opens configuration modal
- Infinite scroll or pagination (20 items per page)

#### Tab 2: Instances (Create & Manage)
- Create new instance button → opens wizard modal
- Table view of all instances (running, stopped, error)
- Bulk actions: Stop all, Delete selected
- Individual actions: Start, Stop, Restart, View Logs, Console
- Real-time status updates (simulated)
- Cost tracking per instance

#### Tab 3: Logs (Runtime Logs)
- Select instance from dropdown to view logs
- Terminal-emulation display with ANSI colors
- Log level filters (ALL, INFO, WARN, ERROR)
- Keyword search within logs
- Auto-refresh toggle (live tail mode)
- Export logs as .log file

#### Tab 4: Dashboard (Overview)
- 4 stat cards with animated counters
- Recent activity feed
- Cost projection chart (last 7 days)
- Quick actions: Create Instance, View Marketplace

### User Interactions
- Sidebar navigation switches tabs without page reload
- All modals have backdrop blur + escape key to close
- Form validation with inline error messages
- Toast notifications for actions (success/error)
- Keyboard shortcuts: Esc to close, Enter to confirm

### Data Handling
- All data is mock/simulated (no backend)
- LocalStorage for persisting user preferences (theme, sidebar state)
- Instance state managed in memory (resets on refresh)

### Edge Cases
- Empty search results: Show "No GPUs found" illustration
- Instance limit reached: Show upgrade prompt
- Log loading: Show skeleton/spinner
- Network error simulation: Retry button

## Acceptance Criteria

1. ✅ Page loads with dark theme, no white flash
2. ✅ Sidebar navigation switches between 4 tabs smoothly
3. ✅ Marketplace shows 12+ GPU offer cards with realistic data
4. ✅ Search filters cards in real-time as user types
5. ✅ Price range filter updates results correctly
6. ✅ "Deploy" button opens instance configuration modal
7. ✅ Instance wizard has 3 steps with validation
8. ✅ Running instances table displays with status badges
9. ✅ Log viewer shows styled terminal output
10. ✅ Dashboard displays 4 stat cards with values
11. ✅ All hover states and transitions work
12. ✅ No console errors on any interaction
13. ✅ Responsive layout works on tablet width
14. ✅ All buttons have click handlers (even if mock)
