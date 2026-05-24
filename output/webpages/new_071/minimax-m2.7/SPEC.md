# JSON Toolbox - Specification

## Project Overview
- **Project Name**: JSON Toolbox
- **Type**: Single-page web application
- **Core Functionality**: A comprehensive JSON utility featuring real-time validation, JSONPath querying, and interactive tree visualization
- **Target Users**: Developers and data analysts working with JSON data

## UI/UX Specification

### Layout Structure
- **Header**: Fixed top bar with app title and theme toggle
- **Main Content**: Three-column layout on desktop
  - Left Panel: JSON input editor with line numbers
  - Center Panel: Tree structure visualization
  - Right Panel: JSONPath query and results
- **Responsive**: Stack panels vertically on screens < 1024px

### Visual Design

#### Color Palette
- **Background**: `#0d1117` (deep dark blue-black)
- **Surface**: `#161b22` (elevated panels)
- **Border**: `#30363d` (subtle borders)
- **Primary**: `#58a6ff` (bright blue for actions)
- **Accent**: `#7ee787` (green for success/valid)
- **Error**: `#f85149` (red for errors)
- **Warning**: `#d29922` (amber for warnings)
- **Text Primary**: `#e6edf3`
- **Text Secondary**: `#8b949e`
- **Syntax Colors**:
  - String: `#a5d6ff`
  - Number: `#79c0ff`
  - Boolean: `#ff7b72`
  - Null: `#8b949e`
  - Key: `#7ee787`

#### Typography
- **Font Family**: `"JetBrains Mono", "Fira Code", "SF Mono", monospace` for code
- **UI Font**: `"Inter", -apple-system, sans-serif`
- **Editor Font Size**: 14px
- **Tree Font Size**: 13px
- **Header Title**: 20px, weight 600

#### Spacing
- **Panel Padding**: 16px
- **Component Gap**: 12px
- **Border Radius**: 8px for panels, 4px for buttons/inputs

#### Visual Effects
- **Panel Shadow**: `0 4px 24px rgba(0,0,0,0.4)`
- **Glow on Focus**: `0 0 0 2px rgba(88,166,255,0.3)`
- **Smooth Transitions**: 200ms ease-out for all interactions

### Components

#### JSON Editor (Left Panel)
- Textarea with line numbers overlay
- Real-time syntax highlighting (basic)
- Error markers with red underline and tooltip
- Character/line count display
- "Format" and "Minify" buttons
- "Copy" and "Clear" buttons

#### Tree View (Center Panel)
- Collapsible tree nodes with chevron icons
- Visual type indicators (colored dots)
- Key-value display with syntax coloring
- Array indices shown in brackets
- Expand All / Collapse All buttons
- Click-to-copy node path

#### JSONPath Panel (Right Panel)
- Query input field with syntax hint
- Query history dropdown (last 10 queries)
- Results display with matched paths
- Error message for invalid queries
- "Copy Result" button

#### Status Bar
- Validation status icon and message
- Error line/column indicator when applicable
- JSON size display

### States
- **Valid JSON**: Green checkmark, tree populates
- **Invalid JSON**: Red X, error message with position, tree clears
- **Empty State**: Placeholder message in tree panel
- **Loading**: Subtle pulse animation during parsing

## Functionality Specification

### Core Features

1. **JSON Real-time Validation**
   - Parse JSON on every keystroke (debounced 150ms)
   - Display line and column of first error
   - Show specific error message (e.g., "Unexpected token at position 23")
   - Support for JSON5-style comments and trailing commas (optional toggle)

2. **JSONPath Query**
   - Support standard JSONPath expressions (e.g., `$.store.book[*].author`)
   - Query against current JSON document
   - Display matching values with their full paths
   - Highlight selected node in tree view
   - Query history stored in localStorage (max 20)

3. **Tree Structure Display**
   - Hierarchical view of JSON object
   - Expand/collapse individual nodes
   - Expand All / Collapse All controls
   - Show array indices and object keys
   - Type-specific icons/colors
   - Click on node to see its JSONPath

### User Interactions
- Type/paste JSON in editor → immediate validation and tree update
- Click tree node → copy its JSONPath to query field and highlight
- Press Enter in query field → execute query
- Double-click key or value → copy to clipboard
- Keyboard shortcuts: Ctrl+Enter to format, Ctrl+S to copy formatted

### Data Handling
- All processing client-side (no server)
- localStorage for query history and preferences
- No external data transmission

### Edge Cases
- Very large JSON (>1MB): Show warning, disable live tree
- Deeply nested JSON (>100 levels): Truncate display with "..."
- Circular references: Not possible in JSON, but handle gracefully
- Empty input: Show empty state
- Invalid JSONPath: Show error message, don't crash

## Acceptance Criteria

1. ✓ User can paste/type JSON and see immediate validation feedback
2. ✓ Valid JSON shows green indicator and populates tree view
3. ✓ Invalid JSON shows red indicator with specific error location
4. ✓ Tree nodes expand/collapse on click
5. ✓ JSONPath queries return correct matches with paths
6. ✓ All UI elements match the dark color scheme
7. ✓ Responsive layout works on tablet and mobile
8. ✓ No console errors during normal operation
9. ✓ Copy buttons work correctly
10. ✓ Query history persists across page reloads
