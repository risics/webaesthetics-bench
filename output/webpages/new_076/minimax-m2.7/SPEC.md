# SQL Query Tool - Query & Analysis Page Specification

## 1. Project Overview

**Project Name:** SQL Query Analyzer
**Project Type:** Single-page web application (SPA)
**Core Functionality:** A comprehensive SQL query management tool with template storage, query execution simulation, result visualization, and data export capabilities.
**Target Users:** Database administrators, data analysts, and developers who work with SQL

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────────┐
│ HEADER (60px)                                               │
│ Logo + Title | Quick Actions                                │
├──────────────┬──────────────────────────────────────────────┤
│ SIDEBAR      │ MAIN CONTENT                                 │
│ (280px)      │                                              │
│              │ ┌──────────────────────────────────────────┐ │
│ Template     │ │ SQL EDITOR (CodeMirror-style)            │ │
│ Management   │ │ 250px height                             │ │
│              │ └──────────────────────────────────────────┘ │
│ - Categories │ ┌──────────────────────────────────────────┐ │
│ - Templates  │ │ TOOLBAR                                  │ │
│ - Search     │ │ Run | Clear | Format | Save Template     │ │
│              │ └──────────────────────────────────────────┘ │
│              │ ┌──────────────────────────────────────────┐ │
│              │ │ RESULTS PANEL (flexible)                  │ │
│              │ │ - Tab: Table | Chart | JSON              │ │
│              │ │ - Data table with pagination              │ │
│              │ │ - Charts (bar, line, pie, area)          │ │
│              │ └──────────────────────────────────────────┘ │
│              │ ┌──────────────────────────────────────────┐ │
│              │ │ FILTER BAR                              │ │
│              │ │ Search | Column Filter | Export Options │ │
│              │ └──────────────────────────────────────────┘ │
├──────────────┴──────────────────────────────────────────────┤
│ STATUS BAR (32px) - Query time | Row count | Connection     │
└─────────────────────────────────────────────────────────────┘
```

### Responsive Breakpoints
- **Desktop:** >= 1200px (full layout as shown)
- **Tablet:** 768px - 1199px (sidebar collapses to icons)
- **Mobile:** < 768px (sidebar becomes a drawer)

### Visual Design

#### Color Palette
| Role | Color | Hex |
|------|-------|-----|
| Primary Background | Dark Slate | #0f172a |
| Secondary Background | Slate | #1e293b |
| Tertiary Background | Lighter Slate | #334155 |
| Primary Accent | Electric Cyan | #06b6d4 |
| Secondary Accent | Violet | #8b5cf6 |
| Success | Emerald | #10b981 |
| Warning | Amber | #f59e0b |
| Error | Rose | #f43f5e |
| Text Primary | White | #f8fafc |
| Text Secondary | Slate Gray | #94a3b8 |
| Text Muted | Dark Gray | #64748b |
| Border | Slate Border | #475569 |

#### Typography
- **Font Family:** 'JetBrains Mono' for code, 'Inter' for UI
- **Headings:**
  - H1: 24px, weight 700
  - H2: 18px, weight 600
  - H3: 14px, weight 600
- **Body:** 14px, weight 400
- **Code:** 13px, JetBrains Mono
- **Small/Labels:** 12px, weight 500

#### Spacing System
- Base unit: 4px
- Spacing scale: 4, 8, 12, 16, 20, 24, 32, 40, 48px
- Component padding: 12px - 16px
- Card border-radius: 8px
- Button border-radius: 6px

#### Visual Effects
- **Shadows:**
  - Card: `0 4px 6px -1px rgba(0,0,0,0.3), 0 2px 4px -2px rgba(0,0,0,0.3)`
  - Dropdown: `0 10px 15px -3px rgba(0,0,0,0.4)`
- **Glow effect:** `0 0 20px rgba(6, 182, 212, 0.3)` on focus
- **Transitions:** 150ms ease-out for interactions
- **Glass effect:** `backdrop-filter: blur(10px)` on modals

### Components

#### 1. Header
- Logo: Database icon + "SQL Analyzer" text
- Quick action buttons: New Query, Import, Help
- States: default, hover (glow)

#### 2. Sidebar - Template Management
- Search input with icon
- Category tree (collapsible)
  - Favorites (star icon)
  - Recent (clock icon)
  - Saved Queries (folder icon)
  - Custom Categories (user-created)
- Template list items showing name + preview
- "New Template" button
- States: collapsed, expanded, selected, hover

#### 3. SQL Editor
- Syntax highlighting (keywords, strings, numbers, operators)
- Line numbers
- Auto-indent
- Bracket matching
- Min height: 200px, resizable
- Dark theme matching overall design
- Placeholder text: "-- Write your SQL query here..."

#### 4. Toolbar
- **Run Button:** Primary cyan, play icon, "Run" text
- **Clear Button:** Secondary, trash icon
- **Format Button:** Secondary, wand icon
- **Save Template Button:** Secondary, save icon
- **Chart Type Selector:** Dropdown (bar, line, pie, area)
- States: default, hover, active, disabled

#### 5. Results Panel
- Tab navigation: Table | Chart | JSON
- **Table View:**
  - Sortable columns
  - Alternating row colors
  - Column resizing
  - Pagination (10, 25, 50, 100 rows)
- **Chart View:**
  - Chart.js integration
  - Responsive sizing
  - Legend
  - Tooltips on hover
- **JSON View:**
  - Pretty-printed JSON
  - Copy button

#### 6. Filter Bar
- Global search input
- Column-specific filters (dropdown per column)
- Export buttons: CSV, JSON, Excel (simulated)
- States: active filter (highlighted badge)

#### 7. Status Bar
- Query execution time
- Total rows returned
- Current database indicator
- Error/warning messages

#### 8. Modals
- **Save Template Modal:**
  - Name input
  - Category selector
  - Description textarea
  - Tags input
  - Save/Cancel buttons
- **Confirmation Modal:** Delete confirmation with glass effect

## 3. Functionality Specification

### Core Features

#### A. Query Template Management
1. **Create Template**
   - Save current SQL with name, description, category, tags
   - Auto-save to localStorage
   - Generate unique ID

2. **Load Template**
   - Click to load into editor
   - Double-click to preview
   - Drag to reorder

3. **Edit Template**
   - Update name, description, category
   - Modify SQL content
   - Add/remove tags

4. **Delete Template**
   - Confirmation required
   - Remove from localStorage

5. **Organize Templates**
   - Categories: Favorites, Recent, All, Custom
   - Search by name/content
   - Sort by name, date, usage count

#### B. SQL Editor
1. **Basic Editing**
   - Multi-line support
   - Tab indentation
   - Undo/Redo (Ctrl+Z/Y)
   - Find/Replace (Ctrl+F/H)

2. **Syntax Highlighting**
   - Keywords: SELECT, FROM, WHERE, JOIN, etc. (cyan)
   - Functions: COUNT, SUM, AVG, etc. (violet)
   - Strings: single/double quotes (amber)
   - Numbers: (emerald)
   - Comments: -- and /* */ (muted)
   - Operators: =, >, <, !=, etc. (rose)

3. **Editor Actions**
   - **Run:** Execute query (simulated with sample data)
   - **Clear:** Empty the editor
   - **Format:** Pretty-print SQL
   - **Save:** Open save template modal

#### C. Query Execution (Simulated)
Since this is a frontend-only tool, query execution will be simulated:
1. Parse SQL to detect query type (SELECT, INSERT, UPDATE, DELETE)
2. Generate sample data based on column names
3. Return results with realistic data

#### D. Result Visualization
1. **Table View**
   - Display returned data in tabular format
   - Column sorting (click header)
   - Pagination controls
   - Row count display

2. **Chart View**
   - Supported types: Bar, Line, Pie, Area
   - Auto-detect first column as labels
   - Numeric columns as data series
   - Interactive tooltips
   - Legend display

3. **JSON View**
   - Pretty-printed JSON output
   - Syntax highlighting
   - Copy to clipboard button

#### E. Data Filtering
1. **Global Search**
   - Filter across all columns
   - Real-time filtering
   - Clear search button

2. **Column Filters**
   - Dropdown with unique values
   - Multi-select support
   - Sort options

#### F. Data Export
1. **CSV Export**
   - Download as .csv file
   - Proper escaping
   - UTF-8 encoding with BOM

2. **JSON Export**
   - Download as .json file
   - Formatted output

3. **Copy to Clipboard**
   - Copy current view data
   - Success notification

### User Interactions and Flows

1. **Execute Query Flow:**
   - User writes SQL → Clicks Run → Loading state → Results appear

2. **Save Template Flow:**
   - User writes SQL → Clicks Save → Modal opens → Fills details → Clicks Save → Success toast

3. **Load Template Flow:**
   - User browses sidebar → Clicks template → SQL loads in editor

4. **Export Flow:**
   - User executes query → Switches to Table view → Clicks Export → Selects format → File downloads

### Data Handling
- **localStorage:** Persist templates, preferences
- **Sample Data Generation:** Create realistic mock data based on SQL schema detection
- **No server communication:** All operations are client-side

### Edge Cases
- Empty query execution → Show warning
- Invalid SQL syntax → Show error message
- No results returned → Show "No data" message
- Very large result set → Limit to 1000 rows with warning
- localStorage full → Show error and suggest clearing old templates

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with cyan/violet accents renders correctly
- [ ] Sidebar with template list is scrollable and organized
- [ ] SQL editor has syntax highlighting and line numbers
- [ ] All buttons show proper hover/active states
- [ ] Charts render with correct colors and legends
- [ ] Modals have glass/blur effect
- [ ] Responsive layout works at all breakpoints

### Functional Checkpoints
- [ ] Templates can be created, read, updated, deleted
- [ ] SQL editor accepts input and preserves formatting
- [ ] Run button executes query and returns sample data
- [ ] Results display in table with pagination
- [ ] Charts update when chart type changes
- [ ] JSON view shows formatted data
- [ ] Global search filters results in real-time
- [ ] CSV export downloads properly formatted file
- [ ] JSON export downloads valid JSON
- [ ] Data persists after page refresh (localStorage)

### Performance Criteria
- [ ] Initial page load < 2 seconds
- [ ] Query execution simulation < 500ms
- [ ] Chart rendering < 200ms
- [ ] Filter operations < 100ms
