# JSON Toolbox Viewer and Validator

## Project Overview
- **Project name**: JSON Toolbox
- **Type**: Single-page web application
- **Core functionality**: A comprehensive JSON viewer, validator, and query tool with tree visualization
- **Target users**: Developers, API testers, data analysts working with JSON data

## UI/UX Specification

### Layout Structure
- **Header**: Minimal top bar with app title and JSON logo/icon
- **Main Content**: Two-column layout
  - Left panel (40%): Input area with raw JSON editor
  - Right panel (60%): Tabbed output area (Tree View, Validation, JSONPath Results)
- **Responsive**: Stack panels vertically on mobile (<768px)

### Visual Design
- **Color Palette**:
  - Background: `#0d1117` (deep navy black)
  - Panel background: `#161b22` (dark charcoal)
  - Border color: `#30363d` (muted gray)
  - Primary accent: `#58a6ff` (bright blue)
  - Success: `#3fb950` (green)
  - Error: `#f85149` (coral red)
  - Warning: `#d29922` (amber)
  - Text primary: `#e6edf3` (off-white)
  - Text secondary: `#8b949e` (gray)
  - String values: `#a5d6ff` (light blue)
  - Number values: `#79c0ff` (medium blue)
  - Boolean values: `#ff7b72` (salmon)
  - Null values: `#ffa657` (orange)
  - Key names: `#7ee787` (mint green)

- **Typography**:
  - Font family: `'JetBrains Mono', 'Fira Code', monospace` for code/JSON
  - Font family: `'Inter', -apple-system, sans-serif` for UI labels
  - Editor font size: 14px
  - Line height: 1.6

- **Spacing**:
  - Panel padding: 20px
  - Component gap: 16px
  - Border radius: 8px

- **Visual Effects**:
  - Subtle box shadows on panels: `0 4px 12px rgba(0,0,0,0.4)`
  - Smooth transitions: 200ms ease for interactive states
  - Glow effect on focused inputs: `0 0 0 3px rgba(88,166,255,0.3)`

### Components

#### JSON Input Editor
- Large textarea with monospace font
- Line numbers displayed alongside
- Syntax highlighting (basic - quotes, brackets)
- Placeholder text with example JSON
- Real-time validation as user types (debounced 300ms)

#### Validation Panel
- Status indicator (Valid/Invalid) with icon
- Error message with line/column info when invalid
- Parse time display
- Format button to prettify JSON

#### Tree View
- Collapsible tree nodes with arrow indicators
- Expand/collapse all buttons
- Node types distinguished by color:
  - Objects: `{ }` icon
  - Arrays: `[ ]` icon
  - Strings: colored text with quotes
  - Numbers: different color
  - Booleans: italic styled
  - Null: dimmed/orange
- Click to copy value functionality
- Hover state with subtle highlight

#### JSONPath Query Panel
- Input field for JSONPath expression
- Execute button
- Results displayed in formatted output
- Syntax help tooltip

#### Tab Navigation
- Three tabs: "Tree View", "Validation", "JSONPath"
- Active tab highlighted with accent color
- Smooth tab switching animation

## Functionality Specification

### Core Features

1. **JSON Input & Parsing**
   - Accept raw JSON text input
   - Parse using native JSON.parse
   - Display parse errors with specific line/column
   - Support large JSON (virtualized rendering for 1000+ nodes)

2. **Real-time Validation**
   - Validate on input (debounced 300ms)
   - Clear error messages with exact position
   - Show valid/invalid status badge
   - Display parsing time for valid JSON

3. **Tree Display**
   - Recursive tree rendering
   - Expand/collapse individual nodes
   - Expand/collapse all functionality
   - Lazy rendering for performance
   - Click node to see full path
   - Copy value on click

4. **JSONPath Query**
   - Support basic JSONPath expressions:
     - `$` - root
     - `.key` - child access
     - `.[0]` - array index
     - `..key` - recursive descent
     - `*` - wildcard
   - Execute and display results
   - Show path to matched elements

5. **User Interactions**
   - Tab switching
   - Tree node expand/collapse
   - Copy to clipboard
   - Format/prettify JSON
   - Clear all

### Edge Cases
- Empty input: Show placeholder, disable tree view
- Invalid JSON: Show error, preserve last valid tree
- Very large JSON: Warn user, limit tree rendering depth initially
- JSONPath no results: Show "No matches found"
- Special characters in keys: Handle with bracket notation

## Acceptance Criteria

1. Page loads without errors and displays input/output panels
2. Valid JSON shows green "Valid" badge and tree renders
3. Invalid JSON shows red "Invalid" badge with error message
4. Tree nodes expand/collapse on click
5. JSONPath queries return correct results
6. All interactive elements have visible hover/focus states
7. Responsive layout works on mobile viewports
8. Copy functionality works for values
9. Format button prettifies JSON
10. No console errors during normal operation