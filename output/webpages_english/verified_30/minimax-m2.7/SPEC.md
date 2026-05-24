# VastAPI Buyer - GPU Resource Management Page

## Project Overview
- **Project name**: VastAPI Buyer Dashboard
- **Type**: Single-page web application (dashboard)
- **Core functionality**: A comprehensive GPU resource management interface for discovering, provisioning, and managing GPU compute instances on the VastAPI marketplace
- **Target users**: Developers and businesses looking to rent GPU compute resources

## UI/UX Specification

### Layout Structure
- **Header**: Fixed top navigation bar with logo and user menu
- **Main Content Area**: Four main sections accessible via tabs
  - **Offers Tab**: Search and filter available GPU compute pricing
  - **Create Tab**: Instance creation and configuration wizard
  - **Instances Tab**: List of running/managed instances
  - **Logs Tab**: Runtime logs viewer
- **Sidebar**: Quick stats panel showing resource usage summary
- **Footer**: Minimal footer with status indicators

### Responsive Breakpoints
- Desktop: > 1200px (full sidebar + content)
- Tablet: 768px - 1200px (collapsible sidebar)
- Mobile: < 768px (stacked layout, hamburger menu)

### Visual Design

#### Color Palette
- **Primary Background**: #0a0e17 (deep space black)
- **Secondary Background**: #111827 (card backgrounds)
- **Tertiary Background**: #1f2937 (elevated elements)
- **Primary Accent**: #10b981 (emerald green - GPU active state)
- **Secondary Accent**: #3b82f6 (blue - interactive elements)
- **Warning Accent**: #f59e0b (amber - pending/caution)
- **Error Accent**: #ef4444 (red - errors/stop actions)
- **Text Primary**: #f9fafb (near white)
- **Text Secondary**: #9ca3af (muted gray)
- **Border Color**: #374151 (subtle borders)

#### Typography
- **Font Family**: 'Inter', system-ui, -apple-system, sans-serif
- **Headings**:
  - H1: 28px, font-weight 700
  - H2: 22px, font-weight 600
  - H3: 18px, font-weight 600
- **Body**: 14px, font-weight 400
- **Small/Labels**: 12px, font-weight 500
- **Monospace (logs)**: 'JetBrains Mono', 'Fira Code', monospace

#### Spacing System
- Base unit: 4px
- Margins: 8px, 16px, 24px, 32px
- Padding: 8px, 12px, 16px, 24px
- Card border-radius: 12px
- Button border-radius: 8px
- Input border-radius: 6px

#### Visual Effects
- Cards: box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3), 0 2px 4px -2px rgba(0, 0, 0, 0.2)
- Hover transitions: 150ms ease-out
- Focus rings: 2px solid #3b82f6 with 2px offset
- Subtle glow effect on active GPUs: 0 0 20px rgba(16, 185, 129, 0.3)

### Components

#### Navigation Tabs
- Horizontal tab bar below header
- States: default (text-secondary), hover (text-primary + underline), active (text-primary + accent underline)

#### Offer Cards
- Display: GPU model, price/hour, memory, compute units, location
- States: default, hover (lift + border glow), selected (accent border)
- Actions: "Select" button

#### Filter Panel
- Collapsible sidebar filters
- GPU Type dropdown
- Price range slider
- Min memory filter
- Location/Region multi-select
- Sort by dropdown

#### Instance Creation Form
- Multi-step wizard with progress indicator
- Fields: GPU type selection, instance count, duration, region, machine specs
- Validation states on inputs

#### Instance Table
- Columns: Name, GPU Type, Status, Region, Created, Actions
- Status badges: Running (green), Stopped (gray), Error (red)
- Row actions: Start/Stop, Delete, View Logs
- Pagination controls

#### Log Viewer
- Monospace font log display
- Auto-scroll toggle
- Filter by log level (info, warning, error)
- Clear logs button
- Timestamp + message format

#### Buttons
- Primary: bg-emerald-500, white text
- Secondary: bg-gray-700, white text
- Danger: bg-red-600, white text
- Ghost: transparent, border on hover
- States: hover (brightness 110%), active (scale 98%), disabled (opacity 50%)

#### Form Inputs
- Dark background (#1f2937)
- Border: #374151
- Focus: border-emerald-500 + ring
- Error: border-red-500

## Functionality Specification

### Core Features

#### 1. Offer Search & Filter
- Real-time search by GPU name/model
- Filters:
  - GPU Manufacturer (NVIDIA, AMD)
  - GPU Model (A100, H100, RTX 4090, etc.)
  - Price range: $0.01 - $10.00/hr
  - Min memory: 8GB - 80GB
  - Region/location
- Sort options: Price (low/high), Memory, Popularity
- Display total matching offers count
- Results update without page reload

#### 2. Instance Creation
- Step 1: Select GPU offer from filtered results
- Step 2: Configure instance
  - Instance name (auto-generated default)
  - Number of instances (1-10)
  - Duration (1h, 6h, 12h, 24h, 7d)
  - Auto-renew toggle
- Step 3: Review & Confirm
- Success confirmation with instance ID

#### 3. Instance Management
- View all instances in sortable table
- Actions per instance:
  - Start (for stopped instances)
  - Stop (for running instances)
  - Restart
  - Delete (with confirmation modal)
  - View Logs (opens logs tab filtered to that instance)
- Bulk actions: Stop all, Delete all stopped
- Real-time status polling (simulated every 5s)

#### 4. Runtime Logs
- Display logs in reverse chronological order
- Each log entry: timestamp, level, instance name, message
- Log levels: INFO (blue), WARN (amber), ERROR (red), DEBUG (gray)
- Filter by:
  - Instance (dropdown)
  - Log level (checkboxes)
  - Search text
- Auto-scroll to bottom (toggleable)
- Clear logs button
- Export logs (download as .txt)

### User Interactions
- Tab navigation switches content without page reload
- Filters apply immediately with smooth result transition
- Form validation shows inline errors
- Confirmation dialogs for destructive actions
- Keyboard navigation support (Tab, Enter, Escape)

### Data Handling
- All data stored in memory (JavaScript state)
- No backend calls (simulated data)
- LocalStorage for persisting user preferences (theme, last filters)

### Edge Cases
- Empty search results: Show "No offers found" message with reset filters CTA
- Instance deletion: Require explicit confirmation
- Log overflow: Limit to 1000 entries, FIFO
- Form validation: Required field indicators, format validation

## Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with emerald accents applied consistently
- [ ] All tabs navigate correctly with visual feedback
- [ ] Offer cards display all required information
- [ ] Filter panel collapses/expands smoothly
- [ ] Instance table sorts and paginates correctly
- [ ] Log viewer shows formatted entries with colors
- [ ] Responsive layout works on mobile
- [ ] All hover/active states visible

### Functional Checkpoints
- [ ] Search filters offers in real-time
- [ ] All filter combinations work correctly
- [ ] Instance creation wizard completes successfully
- [ ] Instance status updates reflect in table
- [ ] Logs display for selected instance
- [ ] Log filtering works correctly
- [ ] Confirmation modals appear for delete actions
- [ ] Auto-scroll toggles correctly in log viewer