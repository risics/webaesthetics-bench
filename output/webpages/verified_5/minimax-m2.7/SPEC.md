# Spreadsheet to Image Tool - Specification

## Project Overview
- **Project name**: Spreadsheet to Image Tool
- **Type**: Single-page web application
- **Core functionality**: Upload Excel/CSV files, select data ranges, choose chart types, generate charts, and export as images
- **Target users**: Data analysts, business users, anyone needing to convert spreadsheet data into visual charts

## UI/UX Specification

### Layout Structure
- **Header**: Fixed top bar with logo and title
- **Main Content**: Two-column layout
  - Left panel (60%): Data table view with upload area
  - Right panel (40%): Chart preview and export
- **Responsive breakpoints**:
  - Desktop: > 1200px (full two-column)
  - Tablet: 768px - 1200px (stacked layout)
  - Mobile: < 768px (single column, simplified)

### Visual Design

#### Color Palette
- **Primary**: #1a1a2e (deep navy)
- **Secondary**: #16213e (dark blue)
- **Accent**: #e94560 (coral red)
- **Background**: #0f0f1a (near black)
- **Surface**: #1f1f35 (card background)
- **Text Primary**: #ffffff
- **Text Secondary**: #a0a0b0
- **Border**: #2a2a45
- **Success**: #4ade80
- **Warning**: #fbbf24
- **Error**: #ef4444

#### Typography
- **Font family**: 'Inter', system-ui, sans-serif
- **Heading 1**: 28px, 700 weight
- **Heading 2**: 20px, 600 weight
- **Body**: 14px, 400 weight
- **Small**: 12px, 400 weight
- **Monospace** (for data): 'JetBrains Mono', monospace

#### Spacing System
- Base unit: 4px
- Margins: 16px, 24px, 32px
- Padding: 8px, 12px, 16px, 24px
- Border radius: 8px (cards), 4px (buttons), 12px (large containers)

#### Visual Effects
- Card shadows: 0 4px 20px rgba(0,0,0,0.3)
- Hover transitions: 0.2s ease
- Gradient accents: linear-gradient(135deg, #e94560, #ff6b6b)
- Glassmorphism on panels: backdrop-filter blur(10px)

### Components

#### Upload Area
- Dashed border (#2a2a45), 2px dashed
- Hover: border becomes accent color, subtle glow
- Drag active: background rgba(233,69,96,0.1)
- Icon: upload cloud icon
- Accepted formats: .xlsx, .xls, .csv

#### Data Table
- Sticky header row with dark background
- Alternating row colors (#1f1f35, #252540)
- Cell selection: highlight with accent color (rgba 233,69,96,0.3)
- Range selection: blue highlight (#3b82f6, 0.3 alpha)
- Editable cells: subtle input styling on focus
- Row/column headers clickable for selection

#### Chart Type Selector
- Grid of 6 chart types as cards
- Icons: bar chart, line chart, pie chart, area chart, scatter plot, radar
- Selected state: accent border, subtle glow
- Hover: scale 1.05, shadow increase

#### Chart Preview Panel
- White background (#ffffff) for chart rendering
- Rounded corners (12px)
- Padding around chart canvas
- Export button fixed at bottom

#### Control Buttons
- Primary: gradient background (accent colors), white text
- Secondary: transparent with border
- Icon buttons: circular, subtle background on hover
- States: default, hover (brightness +10%), active (scale 0.98), disabled (opacity 0.5)

#### Axis Selection
- Dropdown or multi-select for X-axis and Y-axis
- Clear visual indication of selected columns
- Auto-detect headers

## Functionality Specification

### Core Features

1. **File Upload**
   - Accept drag-and-drop or click-to-upload
   - Parse Excel (.xlsx, .xls) and CSV files
   - Display file name and size after upload
   - Show parsing progress indicator
   - Handle parsing errors gracefully

2. **Data Display**
   - Render spreadsheet data in HTML table
   - Support up to 10,000 rows (virtualized rendering for performance)
   - Display first 100 rows initially with "load more" option
   - Show cell coordinates on hover (A1, B2, etc.)
   - Support column resizing

3. **Data Selection**
   - Click to select single cell
   - Click + drag to select range
   - Click column header to select entire column
   - Click row number to select entire row
   - Shift+click for range extension
   - Display selected range in status bar

4. **Data Editing**
   - Double-click cell to edit
   - Tab to move to next cell
   - Enter to confirm and move down
   - Escape to cancel edit
   - Changes reflect immediately in chart

5. **Axis Configuration**
   - X-axis selector: dropdown of column headers
   - Y-axis selector: multi-select for multiple data series
   - Auto-detect numeric columns for Y-axis
   - Option to include/exclude headers

6. **Chart Types**
   - Bar Chart (vertical/horizontal)
   - Line Chart
   - Pie Chart
   - Doughnut Chart
   - Area Chart
   - Scatter Plot

7. **Chart Options**
   - Chart title input
   - Legend position (top, bottom, left, right, none)
   - Color scheme selection (5 preset palettes)
   - Show/hide grid lines
   - Show/hide data labels

8. **Export**
   - Export chart as PNG (high resolution)
   - Export chart as JPEG
   - Export chart as SVG
   - Copy to clipboard
   - Filename auto-generated from sheet name

### User Interactions and Flows

1. **Upload Flow**: Drop file → Parse → Display data → Ready for selection
2. **Selection Flow**: Click/drag cells → Highlight range → Update axis selectors
3. **Charting Flow**: Select range → Choose chart type → Configure options → Preview
4. **Edit Flow**: Double-click cell → Edit value → Press Enter → Chart updates
5. **Export Flow**: Click export → Choose format → Download

### Data Handling
- All processing client-side (no server)
- File size limit: 50MB
- Use SheetJS library for Excel parsing
- Use Chart.js for chart generation
- Canvas.toBlob for image export

### Edge Cases
- Empty file: show message, disable chart options
- Invalid format: show error toast
- Large files: show progress, warn about performance
- No numeric columns: disable certain chart types
- Single row/column: adapt chart options accordingly
- Special characters in data: escape properly
- Merged cells in Excel: handle gracefully

## Acceptance Criteria

1. ✅ User can upload Excel or CSV file via drag-drop or click
2. ✅ Data is parsed and displayed in a scrollable table
3. ✅ User can select cells, ranges, rows, or columns
4. ✅ Selected range is highlighted visually
5. ✅ User can choose X-axis and Y-axis columns
6. ✅ User can select from 6 chart types
7. ✅ Chart updates in real-time when data changes
8. ✅ User can edit cell values by double-clicking
9. ✅ Chart reflects edits immediately
10. ✅ User can export chart as PNG/JPEG
11. ✅ UI is responsive and works on tablet/desktop
12. ✅ All interactions feel smooth and responsive
13. ✅ Error messages are clear and helpful
