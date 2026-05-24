# JSON Formatter Tool Specification

## Project Overview
- **Project Name**: JSON Forge
- **Type**: Single-page web utility
- **Core Functionality**: A professional JSON formatting, validation, and visualization tool
- **Target Users**: Developers, API testers, data analysts

## UI/UX Specification

### Layout Structure
- **Header**: Minimal top bar with tool name and theme toggle
- **Main Content**: Split-panel layout
  - Left panel: JSON input area with line numbers
  - Right panel: Formatted output with syntax highlighting
- **Toolbar**: Action buttons between panels (format, compress, copy, clear)
- **Status Bar**: Bottom bar showing validation status and statistics
- **Responsive**: Stack panels vertically on mobile (<768px)

### Visual Design

#### Color Palette
- **Background (Light)**: `#f8fafc`
- **Background (Dark)**: `#0f172a`
- **Panel Background (Light)**: `#ffffff`
- **Panel Background (Dark)**: `#1e293b`
- **Primary Accent**: `#6366f1` (Indigo)
- **Secondary Accent**: `#22d3ee` (Cyan)
- **Success**: `#10b981`
- **Error**: `#ef4444`
- **Warning**: `#f59e0b`
- **Text Primary (Light)**: `#1e293b`
- **Text Primary (Dark)**: `#e2e8f0`
- **Text Secondary**: `#64748b`
- **Border (Light)**: `#e2e8f0`
- **Border (Dark)**: `#334155`

#### Syntax Highlighting Colors
- **Keys**: `#7c3aed` (Purple)
- **Strings**: `#059669` (Emerald)
- **Numbers**: `#2563eb` (Blue)
- **Booleans**: `#dc2626` (Red)
- **Null**: `#6b7280` (Gray)
- **Brackets/Braces**: `#64748b` (Slate)
- **Collapse Button**: `#6366f1` (Indigo)

#### Typography
- **Font Family**: `'JetBrains Mono', 'Fira Code', 'SF Mono', monospace` for code areas
- **UI Font**: `'Inter', -apple-system, sans-serif`
- **Code Font Size**: 14px
- **UI Font Size**: 14px
- **Line Height**: 1.6 for code

#### Spacing System
- **Base Unit**: 8px
- **Panel Gap**: 16px
- **Inner Padding**: 16px
- **Border Radius**: 8px

#### Visual Effects
- **Panel Shadow (Light)**: `0 4px 6px -1px rgba(0,0,0,0.1)`
- **Panel Shadow (Dark)**: `0 4px 6px -1px rgba(0,0,0,0.4)`
- **Transition Duration**: 200ms ease
- **Focus Ring**: 2px solid `#6366f1` with 2px offset

### Components

#### Input Panel
- Textarea with monospace font
- Line number gutter (left side)
- Real-time validation indicator (border color change)
- Placeholder text showing example JSON

#### Output Panel
- Pre-formatted code block
- Syntax highlighted JSON
- Collapsible nodes with arrow indicators
- Click-to-copy functionality

#### Toolbar Buttons
- **Format**: Formats/minifies JSON (primary action)
- **Compress**: Toggles compression mode
- **Copy**: Copies output to clipboard
- **Clear**: Clears both panels
- **Theme Toggle**: Dark/light mode switch

#### Status Bar
- Validation status icon and message
- Character count
- Line count
- Error position indicator (if error)

#### Node Folding
- Collapsible objects and arrays
- Click on bracket/brace or collapse icon to toggle
- Visual indicator for collapsed nodes showing preview
- "Expand All" / "Collapse All" buttons

## Functionality Specification

### Core Features

1. **JSON Input**
   - Large text area for pasting JSON
   - Line numbers displayed
   - Real-time syntax validation on input
   - Support for pasting large JSON files

2. **Real-time Validation**
   - Validate JSON on every keystroke (debounced 300ms)
   - Display clear error messages with position
   - Visual feedback (green border = valid, red border = invalid)

3. **Format Output**
   - Pretty-print with configurable indentation (2 spaces)
   - Syntax highlighting with color-coded values
   - Preserved structure visibility

4. **Compress Output**
   - Single-line minified JSON
   - Same syntax highlighting colors

5. **Syntax Highlighting**
   - Keys: Purple
   - Strings: Green
   - Numbers: Blue
   - Booleans: Red
   - Null: Gray
   - Brackets/Braces: Slate

6. **Node Folding**
   - Objects and arrays can be collapsed
   - Collapsed view shows: `{...}` or `[...]` with item count
   - Click toggle or arrow icon to expand/collapse
   - Track collapsed state independently per node

### User Interactions
- Type/paste JSON in left panel
- Click "Format" to pretty-print
- Click "Compress" to minify
- Click "Copy" to copy output
- Click node brackets or icons to fold/unfold
- Toggle theme with button
- "Clear" resets everything

### Edge Cases
- Empty input: Show placeholder, disable format button
- Invalid JSON: Show error message, highlight error position
- Very large JSON: Handle efficiently, show loading if needed
- Nested structures: Proper indentation up to 20+ levels

## Acceptance Criteria
- [ ] JSON input with real-time validation (debounced)
- [ ] Format button produces pretty-printed, highlighted JSON
- [ ] Compress button produces minified JSON
- [ ] Copy button copies to clipboard with feedback
- [ ] Node folding works on objects and arrays
- [ ] Theme toggle switches between light and dark modes
- [ ] Status bar shows validation status, character count, line count
- [ ] Error messages include position information
- [ ] Responsive layout works on mobile
- [ ] No external dependencies except CDN fonts
