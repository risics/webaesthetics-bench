# Database Query Interface Specification

## Project Overview
- **Project Name**: DB Query Studio
- **Type**: Interactive web-based database management interface
- **Core Functionality**: A feature-rich SQL query interface with tree-based database browsing, multi-tab query management, and result visualization
- **Target Users**: Database administrators, developers, and data analysts

## UI/UX Specification

### Layout Structure

**Main Layout (Grid-based)**
- Left Sidebar (280px fixed): Database tree browser
- Main Content Area (flexible): Tabbed query workspace
- Bottom Panel (collapsible, 300px): Query results table
- Top Header (50px): Application title and global actions

**Responsive Behavior**
- Minimum width: 1024px (optimized for desktop)
- Sidebar collapsible on smaller screens
- Results panel can be toggled

### Visual Design

**Color Palette**
- Background Primary: `#0d1117` (deep navy black)
- Background Secondary: `#161b22` (dark slate)
- Background Tertiary: `#21262d` (elevated surfaces)
- Border Color: `#30363d` (subtle borders)
- Accent Primary: `#58a6ff` (bright blue - links, active states)
- Accent Secondary: `#238636` (green - success, execute)
- Accent Warning: `#d29922` (amber - warnings)
- Accent Error: `#f85149` (red - errors)
- Text Primary: `#e6edf3` (off-white)
- Text Secondary: `#8b949e` (muted gray)
- Text Muted: `#6e7681` (dim gray)

**Typography**
- Font Family (Code): `'JetBrains Mono', 'Fira Code', 'Consolas', monospace`
- Font Family (UI): `'Inter', -apple-system, BlinkMacSystemFont, sans-serif`
- Heading Size: 16px (bold, uppercase tracking)
- Body Size: 14px
- Code Size: 13px
- Small Text: 12px

**Spacing System**
- Base unit: 4px
- XS: 4px, S: 8px, M: 12px, L: 16px, XL: 24px, XXL: 32px
- Panel padding: 16px
- Component gaps: 8px

**Visual Effects**
- Box shadows: `0 4px 12px rgba(0,0,0,0.4)` for elevated elements
- Border radius: 6px (buttons/inputs), 8px (panels), 12px (modals)
- Transitions: 150ms ease-out for interactions
- Tree expand/collapse: smooth 200ms animation

### Components

**1. Header Bar**
- Logo/title on left: "DB Query Studio" with database icon
- Connection status indicator (green dot when "connected")
- Global theme toggle (sun/moon icon) - future enhancement placeholder

**2. Database Tree (Left Sidebar)**
- Collapsible sections with chevron icons
- Database icon at root level
- Folder icons for: Tables, Views, Stored Procedures, Functions
- Table icon: grid pattern
- View icon: eye symbol
- Each item shows name, hover reveals item count badge
- Right-click context menu: New Query, Refresh, Copy Name
- Search/filter input at top of tree

**3. Tab Bar**
- Horizontal scrollable tabs
- Each tab: icon + name + close button
- Active tab: highlighted background, bottom border accent
- Tab states: default, hover, active, modified (dot indicator)
- "+" button to add new tab
- Tab overflow: horizontal scroll with arrow buttons
- Double-click tab to rename

**4. SQL Editor**
- Line numbers gutter (dark background)
- Syntax highlighting for SQL keywords (blue), strings (green), numbers (orange), comments (gray italic)
- Auto-indent on Enter
- Basic autocomplete suggestions (dropdown)
- Keyboard shortcuts display (Ctrl+Enter to execute)
- Toolbar above editor: Execute (green play), Format (indent), Clear, Save

**5. Results Panel**
- Toolbar: Row count, Export CSV, Copy, Toggle wrap
- Sortable column headers (click to sort, arrow indicators)
- Zebra striping on rows
- Resizable columns (drag handle on header borders)
- Pagination controls: First, Prev, Next, Last, Page size selector (25/50/100/500)
- NULL values displayed as italicized "NULL" in purple
- Click row to select, shift+click for multi-select
- Status bar: Execution time, rows returned

**6. Status Bar (Bottom)**
- Left: Connection info
- Center: Last query execution time
- Right: Total rows, current page info

### Animations & Interactions
- Tree node expand/collapse: 200ms height transition
- Tab switch: instant content swap
- Button hover: background color shift 150ms
- Dropdown menus: fade-in 100ms, slide down 50ms
- Results loading: skeleton shimmer effect
- Error shake: 3-cycle horizontal shake

## Functionality Specification

### Core Features

**1. Database Tree Browsing**
- Mock database structure with 3 levels: Database → Schema → Objects
- Expand/collapse nodes with chevron click or double-click
- Icons differentiate object types (table, view, function)
- Click object name to insert into editor
- Context menu on right-click
- Search filter: debounced 300ms, highlights matching text

**2. SQL Editor**
- Multi-line text editing with CodeMirror-like feel (plain textarea with enhancements)
- Line numbers updated dynamically
- SQL syntax highlighting via regex-based coloring
- Execute with Ctrl+Enter or Execute button
- Tab key inserts 2 spaces
- Auto-resize to content (min 200px, max 60vh)

**3. Query Execution**
- Parse SQL to detect SELECT vs other statements
- Simulated execution with realistic delays (200-800ms)
- Display results for SELECT queries
- Show "Query executed successfully" for INSERT/UPDATE/DELETE with affected rows
- Error display for invalid SQL with line/position

**4. Results Display**
- Tabular display with sortable columns
- Click column header to sort (asc → desc → none cycle)
- Pagination with configurable page size
- Export to CSV functionality
- Copy results to clipboard
- Handling for NULL values, long text truncation

**5. Multi-Tab Management**
- Create new tabs (max 10)
- Close tabs (confirm if unsaved changes)
- Switch between tabs preserving content
- Each tab maintains independent: SQL content, cursor position, execution results
- Tab naming: "Query 1", "Query 2", etc. (editable)
- Modified indicator (*) on unsaved changes

### Data Handling
- Client-side mock data (no real database)
- Pre-populated sample tables with realistic data
- LocalStorage persistence for tab content (optional enhancement)
- CSV export downloads file

### Edge Cases
- Empty query execution → show error "Please enter a query"
- Very large result sets → pagination to prevent UI freeze
- Long column values → truncate with ellipsis, tooltip on hover
- Special characters in SQL → proper escaping in display
- Window resize → responsive table column sizing

## Sample Data

**Database: Northwind**

Tables:
- `customers` (customer_id, company_name, contact_name, email, city, country)
- `orders` (order_id, customer_id, order_date, total_amount, status)
- `products` (product_id, product_name, category, unit_price, stock_quantity)
- `employees` (employee_id, first_name, last_name, title, hire_date, salary)
- `order_details` (order_id, product_id, quantity, unit_price)

Each table has 15-25 sample rows with realistic data.

## Acceptance Criteria

1. ✓ Application loads without errors
2. ✓ Database tree displays with expandable nodes
3. ✓ At least 5 tables visible in tree under a database
4. ✓ Clicking tree item inserts name into active editor
5. ✓ Can create multiple query tabs (minimum 3)
6. ✓ Can switch between tabs preserving content
7. ✓ SQL editor accepts text input with line numbers
8. ✓ Execute button runs query and shows results
9. ✓ Results table displays with sortable columns
10. ✓ Pagination works correctly
11. ✓ Export CSV produces downloadable file
12. ✓ Close tab removes tab and content
13. ✓ Visual design matches dark theme specification
14. ✓ Responsive interactions (hover, click) work smoothly
