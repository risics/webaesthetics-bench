# Table-to-Chart Conversion Tool - Specification

## 1. Project Overview
- **Project Name**: Table to Chart Converter
- **Type**: Single-page web application (index.html)
- **Core Functionality**: Upload Excel/CSV files, visualize tabular data as charts with real-time synchronization
- **Target Users**: Data analysts, business users, anyone needing quick chart generation from spreadsheet data

## 2. UI/UX Specification

### Layout Structure
- **Header**: Fixed top bar with logo and title
- **Main Content**: Two-column responsive layout
  - Left Panel (40%): Data input, file upload, data table, range selection
  - Right Panel (60%): Chart display and configuration
- **Responsive Breakpoints**:
  - Desktop: > 1024px (two-column)
  - Tablet/Mobile: < 1024px (stacked single column)

### Visual Design

#### Color Palette
- **Primary**: #2563eb (vibrant blue)
- **Primary Dark**: #1d4ed8
- **Secondary**: #64748b (slate gray)
- **Accent**: #f59e0b (amber)
- **Success**: #10b981 (emerald)
- **Error**: #ef4444 (red)
- **Background**: #f8fafc (light gray-blue)
- **Surface**: #ffffff (white)
- **Text Primary**: #1e293b (dark slate)
- **Text Secondary**: #64748b (medium slate)
- **Border**: #e2e8f0 (light slate)

#### Typography
- **Font Family**: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif
- **Headings**:
  - H1: 28px, 700 weight
  - H2: 20px, 600 weight
  - H3: 16px, 600 weight
- **Body**: 14px, 400 weight
- **Small**: 12px, 400 weight

#### Spacing System
- Base unit: 4px
- Common spacings: 8px, 12px, 16px, 24px, 32px

#### Visual Effects
- Card shadows: 0 1px 3px rgba(0,0,0,0.1), 0 1px 2px rgba(0,0,0,0.06)
- Hover shadow: 0 4px 6px rgba(0,0,0,0.1)
- Border radius: 8px (cards), 6px (buttons), 4px (inputs)
- Transitions: 150ms ease-out

### Components

#### File Upload Area
- Drag-and-drop zone with dashed border
- States: default (dashed #cbd5e1), hover/dragover (#2563eb), file loaded (solid #10b981)
- File icon, instructional text
- Accepts: .xlsx, .xls, .csv

#### Data Table
- Scrollable container with sticky header
- Row hover highlight: #f1f5f9
- Cell selection: blue outline with #2563eb
- Editable cells with inline edit capability
- Alternating row colors: white / #f8fafc

#### Range Selector
- Visual range picker with highlighted selected cells
- Axis assignment dropdowns (X-Axis, Y-Axis, Series)
- Multi-select capability for series data

#### Chart Type Selector
- Icon-based button group
- Types: Line, Bar, Pie, Doughnut, Scatter, Area
- Active state: filled background with primary color

#### Chart Display Area
- Canvas element with responsive sizing
- Legend positioned below chart
- Tooltip on hover

#### Control Buttons
- Primary: filled #2563eb, white text
- Secondary: outlined, #64748b border
- Hover: darken by 10%

## 3. Functionality Specification

### Core Features

#### File Upload
- Drag-and-drop or click to upload
- Parse Excel (.xlsx, .xls) and CSV files
- Display file name after successful upload
- Show error for invalid file types

#### Data Display
- Parse and display first sheet of uploaded file
- Show headers in first row
- Display up to 100 rows (paginated if more)
- Cell rendering with proper type detection (numbers, text)

#### Range Selection
- Click and drag to select cell range
- Visual highlight of selected range
- Display selected range as text (e.g., "A1:D10")

#### Axis Configuration
- X-Axis selector: dropdown of available columns
- Y-Axis selector: multi-select for one or more columns
- Series selector: optional grouping column
- Auto-detect suitable chart types based on selection

#### Chart Types
- **Line Chart**: Best for trends over time
- **Bar Chart**: Best for categorical comparisons
- **Pie Chart**: Best for proportions (single series)
- **Doughnut Chart**: Similar to pie
- **Scatter Chart**: Best for correlation展示
- **Area Chart**: Similar to line with fill

#### Chart Generation
- Generate Chart.js chart from selected data
- Responsive chart sizing
- Customizable colors matching design system
- Legend display

#### Data Editing
- Double-click cell to edit
- Real-time validation for numeric fields
- Automatic chart update on data change
- Undo capability (basic)

#### Real-time Synchronization
- Any data change triggers chart re-render
- Debounced updates (300ms) for performance
- Preserve chart state during data edits

### User Interactions
1. Upload file → Parse data → Display in table
2. Select range → Configure axes → Preview chart
3. Edit cell → Validate → Update chart
4. Change chart type → Re-render with same data
5. Change axis assignment → Re-render chart

### Edge Cases
- Empty file upload: Show error message
- Invalid data types: Treat as string
- Large files (>1000 rows): Paginate and warn user
- Chart with no data: Show placeholder message
- X and Y both empty: Disable chart generation

## 4. Acceptance Criteria

### File Upload
- [ ] Can upload .xlsx, .xls, .csv files via drag-drop
- [ ] Can upload via file picker dialog
- [ ] Invalid file types show error message
- [ ] File name displayed after successful upload

### Data Table
- [ ] Headers displayed correctly
- [ ] Data rows displayed with correct values
- [ ] Numeric values right-aligned
- [ ] Scrollable when data exceeds viewport
- [ ] Cell hover shows highlight

### Range Selection
- [ ] Click and drag selects cell range
- [ ] Selected range visually highlighted
- [ ] Range text displayed (e.g., "A1:C5")

### Chart Generation
- [ ] Default chart generated when data loaded
- [ ] Chart updates when range selection changes
- [ ] All 6 chart types selectable
- [ ] Chart displays correct data points
- [ ] Legend shows with proper labels

### Data Editing
- [ ] Double-click enables cell edit mode
- [ ] Enter confirms edit, Escape cancels
- [ ] Numeric validation works
- [ ] Chart updates immediately after edit

### Visual Checkpoints
- [ ] Two-column layout on desktop
- [ ] Stacked layout on mobile/tablet
- [ ] All colors match specified palette
- [ ] Buttons have hover states
- [ ] Cards have subtle shadows
- [ ] Smooth transitions on interactions