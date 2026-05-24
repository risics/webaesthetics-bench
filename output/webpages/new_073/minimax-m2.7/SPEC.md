# Database Management System Query Interface Specification

## Project Overview
- **Project Name**: DBQuery Studio
- **Type**: Single-page Web Application (HTML/CSS/JS)
- **Core Functionality**: A database management system query interface with tree browser, SQL editor, result display, and multi-tab management
- **Target Users**: Database administrators, developers, data analysts

## UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────────┐
│  Header Bar (Logo + Connection Status + Theme Toggle)       │
├──────────────┬──────────────────────────────────────────────┤
│              │  Tab Bar (Query Tabs + Add Tab Button)      │
│   Database   ├──────────────────────────────────────────────┤
│     Tree     │                                              │
│   Sidebar    │           SQL Editor Area                    │
│   (250px)    │         (Monaco-style textarea)              │
│              ├──────────────────────────────────────────────┤
│              │  Toolbar (Execute | Format | Clear | Export)│
│              ├──────────────────────────────────────────────┤
│              │                                              │
│              │           Results Panel                      │
│              │     (Table with sortable columns)            │
│              │                                              │
└──────────────┴──────────────────────────────────────────────┘
```

### Responsive Breakpoints
- Desktop: >= 1200px (Full layout)
- Tablet: 768px - 1199px (Collapsible sidebar)
- Mobile: < 768px (Stacked layout)

### Visual Design

#### Color Palette
- **Background Dark**: #1a1a2e (main bg)
- **Background Medium**: #16213e (sidebar, panels)
- **Background Light**: #0f3460 (cards, hover states)
- **Primary Accent**: #e94560 (buttons, highlights)
- **Secondary Accent**: #00d9ff (links, active states)
- **Text Primary**: #eaeaea
- **Text Secondary**: #a0a0a0
- **Success**: #00c853
- **Error**: #ff5252
- **Warning**: #ffd740
- **Border**: #2a2a4a

#### Typography
- **Font Family**: 'JetBrains Mono', 'Fira Code', monospace (code)
- **UI Font**: 'Inter', -apple-system, sans-serif
- **Header Size**: 18px
- **Body Size**: 14px
- **Code Size**: 13px
- **Small Text**: 12px

#### Spacing System
- Base unit: 8px
- Padding small: 8px
- Padding medium: 16px
- Padding large: 24px
- Border radius: 6px

#### Visual Effects
- Box shadows: 0 4px 12px rgba(0,0,0,0.3)
- Transitions: 0.2s ease for hover states
- Scrollbar: Custom styled, thin dark theme

### Components

#### 1. Database Tree (Sidebar)
- Expandable/collapsible tree structure
- Icons for different object types (database, table, column, index)
- Right-click context menu
- Search/filter input at top
- States: default, hover (#0f3460), selected (#e94560 left border)

#### 2. Tab Bar
- Horizontal scrollable tabs
- Active tab: bright border bottom
- Close button on each tab
- "+" button to add new tab
- Tab shows query name or "Untitled Query"

#### 3. SQL Editor
- Syntax highlighting (keywords, strings, numbers, comments)
- Line numbers
- Auto-indent
- Tab support (2 spaces)
- Placeholder text with example SQL
- Min height: 200px

#### 4. Toolbar Buttons
- Execute (Ctrl+Enter shortcut)
- Format SQL
- Clear Editor
- Export Results (CSV)

#### 5. Results Table
- Fixed header on scroll
- Sortable columns (click header to sort)
- Sort indicators (▲/▼)
- Row hover highlight
- Zebra striping
- Pagination or virtual scroll for large datasets
- Column resize handles
- States: loading spinner, empty state, error state

## Functionality Specification

### Core Features

#### 1. Database Tree Browser
- Hierarchical display: Database → Schema → Tables → Columns
- Sample data structure with 3 databases
- Each database contains sample tables with realistic data
- Double-click table to auto-generate SELECT query
- Double-click column to insert into editor

#### 2. SQL Editor
- Multi-line text editing
- Basic SQL syntax highlighting via regex
- Keyboard shortcuts:
  - Ctrl+Enter: Execute query
  - Ctrl+L: Clear editor
  - Ctrl+Shift+F: Format SQL
- Placeholder shows sample query

#### 3. Query Execution
- Simulated query execution with loading state
- Random execution time (100-800ms) for realism
- Support for SELECT, INSERT, UPDATE, DELETE (simulated)
- Error handling for invalid SQL

#### 4. Results Display
- Display up to 100 rows per query
- Sortable by any column (ascending/descending)
- Show execution time and row count
- Export to CSV functionality

#### 5. Multi-Tab Management
- Create new query tabs
- Close tabs (with confirmation if unsaved)
- Switch between tabs
- Each tab maintains its own:
  - SQL content
  - Execution results
  - Sort state

### Sample Data

```
Database: employees_db
├── schemas: public
│   ├── employees (id, name, email, department, salary, hire_date)
│   ├── departments (id, name, manager_id, budget)
│   └── projects (id, name, lead_id, status, deadline)

Database: sales_db
├── schemas: public
│   ├── customers (id, name, email, country, segment)
│   ├── orders (id, customer_id, product_id, quantity, total, order_date)
│   └── products (id, name, category, price, stock)

Database: analytics
├── schemas: public
│   ├── events (id, user_id, event_type, metadata, created_at)
│   ├── sessions (id, user_id, started_at, ended_at, device)
│   └── metrics (id, date, pageviews, conversions, revenue)
```

### Edge Cases
- Empty result set: Show "No results found" message
- Query error: Display error message in results panel
- Long text: Truncate with ellipsis, show full on hover
- Many columns: Horizontal scroll
- Tab limit: Max 10 tabs, show warning

## Acceptance Criteria

1. ✓ Page loads without errors
2. ✓ Database tree displays 3 databases with expandable nodes
3. ✓ Double-clicking a table generates a SELECT query
4. ✓ New tabs can be created and closed
5. ✓ SQL editor has syntax highlighting
6. ✓ Execute button runs query and shows results
7. ✓ Results table is sortable by clicking column headers
8. ✓ Export button downloads CSV file
9. ✓ Theme toggle switches between dark/light mode
10. ✓ Responsive layout works on different screen sizes
11. ✓ All interactive elements have hover/active states
12. ✓ Keyboard shortcuts work (Ctrl+Enter to execute)
