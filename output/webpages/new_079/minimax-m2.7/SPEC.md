# RegexViz - Regular Expression Visualization Tool

## 1. Project Overview

**Project Name:** RegexViz
**Project Type:** Single-page web application (index.html)
**Core Functionality:** A regex testing tool with real-time pattern validation, match highlighting, match details, and SVG railroad diagram visualization
**Target Users:** Developers, students, and anyone learning or working with regular expressions

---

## 2. UI/UX Specification

### Layout Structure

**Overall Layout:** Full-width responsive layout with dark theme
- Header: Fixed top bar (60px height)
- Main Content: Three-row layout
  - Row 1: Regex input panel with flags (30% of viewport)
  - Row 2: Test text input area (25% of viewport)
  - Row 3: Two-column layout for Match Details (left, 50%) and Railroad Diagram (right, 50%)
- No footer

**Responsive Breakpoints:**
- Desktop: > 1024px - Full two-column layout
- Tablet: 768px - 1024px - Stacked layout for match details and diagram
- Mobile: < 768px - Single column, all sections stacked

### Visual Design

**Color Palette:**
- Background Primary: `#0d1117` (deep dark)
- Background Secondary: `#161b22` (card backgrounds)
- Background Tertiary: `#21262d` (input backgrounds)
- Border Color: `#30363d`
- Text Primary: `#e6edf3`
- Text Secondary: `#8b949e`
- Text Muted: `#6e7681`
- Accent Primary: `#58a6ff` (links, focus states)
- Accent Success: `#3fb950` (valid regex, matches)
- Accent Warning: `#d29922` (warnings)
- Accent Error: `#f85149` (invalid regex, errors)
- Match Highlight: `rgba(63, 185, 80, 0.3)` with `#3fb950` border
- Railroad Track: `#58a6ff`
- Railroad Text: `#e6edf3`
- Railroad Char: `#79c0ff`

**Typography:**
- Font Family: `"JetBrains Mono", "Fira Code", "SF Mono", monospace` for code/regex
- Font Family Secondary: `"Inter", -apple-system, sans-serif` for UI labels
- Heading Size: 24px (header title)
- Label Size: 12px (uppercase, letter-spacing: 0.5px)
- Input Size: 16px
- Code Size: 14px
- Table Size: 13px

**Spacing System:**
- Base unit: 8px
- Panel padding: 24px
- Component gap: 16px
- Section margin: 24px
- Border radius: 8px (panels), 4px (inputs/buttons)

**Visual Effects:**
- Panel shadows: `0 4px 6px rgba(0, 0, 0, 0.3)`
- Focus ring: `0 0 0 2px #58a6ff40`
- Transition: all 0.2s ease-out
- Railroad diagram: subtle glow on elements

### Components

**1. Header Bar**
- Logo text "RegexViz" with accent color on "Viz"
- Subtitle: "Regular Expression Visualizer & Tester"
- Decorative: subtle circuit-like pattern on right side

**2. Regex Input Panel**
- Label: "PATTERN"
- Monospace input field with `/` prefix and `/flags` suffix display
- Flags toggle buttons: `g` (global), `i` (case-insensitive), `m` (multiline), `s` (dotall), `u` (unicode)
- Status indicator: green checkmark (valid) or red X (invalid)
- Error message area below input (red text)
- Height: 48px input field

**3. Test Text Area**
- Label: "TEST STRING"
- Multi-line textarea
- Character count display in bottom-right corner
- Placeholder: "Enter text to test your regex against..."
- Min-height: 150px, resizable vertically

**4. Match Results Section**
- Label: "MATCH RESULTS"
- Stats bar: "X matches found | Y total captures | Zms"
- Scrollable table with columns:
  - Index (match number)
  - Match (the matched text)
  - Start (position)
  - End (position)
  - Length
  - Groups (if any, in expandable format)
- Alternating row colors for readability
- Hover state on rows

**5. Railroad Diagram Panel**
- Label: "RAILROAD DIAGRAM"
- SVG canvas that renders the regex as railroad diagram
- Auto-scales to fit container
- Visual elements:
  - Start/End circles
  - Character boxes for literal chars
  - Rounded rectangles for character classes
  - Diamonds for assertions
  - Branching paths for alternation
  - Loops for quantifiers
  - Connecting lines with rounded corners
- Legend below diagram explaining symbols

**6. Highlighted Text Preview**
- Shows the test text with matches highlighted inline
- Match highlights with accent color background
- Click on highlighted match scrolls to corresponding table row

---

## 3. Functionality Specification

### Core Features

**F1. Real-time Regex Validation**
- Debounced input (150ms delay)
- Validates regex syntax on every keystroke
- Shows specific error messages for invalid patterns
- Error messages include position of error when possible

**F2. Flag Toggles**
- Click to toggle each flag on/off
- Visual state indication (filled vs outlined)
- Flags immediately affect regex matching and diagram

**F3. Match Highlighting**
- Matches highlighted in real-time as user types
- Highlighted regions have distinct background color
- Overlapping matches handled gracefully
- Shows all match boundaries clearly

**F4. Match Details Table**
- Lists all matches with their positions
- Shows captured groups for each match
- Clickable rows that highlight corresponding text
- Empty state: "No matches found" or "Enter a pattern to begin"

**F5. SVG Railroad Diagram**
- Parses regex into railroad diagram structure
- Renders as interactive SVG
- Supports:
  - Literal characters
  - Character classes `[abc]`, `[^abc]`, `[a-z]`
  - Predefined classes `\d`, `\w`, `\s`, `\D`, `\W`, `\S`
  - Quantifiers `*`, `+`, `?`, `{n}`, `{n,}`, `{n,m}`
  - Groups `()`, `(?:)`, `(?=)`, `(?!)`, `(?<=)`, `(?<!)`
  - Alternation `|`
  - Anchors `^`, `$`, `\b`
  - Escape sequences
- Diagram auto-scales to fit viewport
- Hover tooltips on complex elements

### User Interactions

**Pattern Input:**
- Type in pattern field → validate → update status → re-run matches → update diagram
- Toggle flag → re-run matches with new flags

**Test Text:**
- Type/paste text → re-run matches → update highlights and table

**Table Interaction:**
- Hover row → highlight corresponding match in preview
- Click row → scroll match into view in preview

### Data Handling

- All processing done client-side in JavaScript
- No persistence or network requests for data
- Regex execution wrapped in try-catch

### Edge Cases

- Empty pattern: show all text as non-matching, no diagram
- Invalid regex: show error, disable matching, show partial diagram if possible
- Very long test text: truncate display, show all matches
- Very long pattern: horizontal scroll on diagram
- No matches: show empty state message, empty table
- Catastrophic backtracking: timeout after 1 second, show warning

---

## 4. Acceptance Criteria

### Visual Checkpoints

- [ ] Dark theme renders correctly with specified colors
- [ ] Header displays title and subtitle properly
- [ ] Regex input shows pattern with flags suffix
- [ ] Flag buttons toggle visually on click
- [ ] Invalid regex shows red error state
- [ ] Valid regex shows green success state
- [ ] Test text area is multi-line and resizable
- [ ] Match highlights appear immediately after typing
- [ ] Table shows all matches with correct data
- [ ] Railroad diagram renders for valid patterns
- [ ] Diagram shows correct structure for regex syntax

### Functional Checkpoints

- [ ] Pattern `/test/` matches "test" in "this is a test"
- [ ] Flag `i` makes `/test/` match "TEST" case-insensitively
- [ ] Flag `g` finds all occurrences, not just first
- [ ] Character class `[a-z]+` matches "hello"
- [ ] Quantifier `{2,4}` works correctly
- [ ] Group `(\d+)` captures digits
- [ ] Railroad diagram shows literal chars as boxes
- [ ] Railroad diagram shows quantifiers as loops
- [ ] Railroad diagram shows alternation as branches
- [ ] Error message appears for invalid regex like `/[/`
- [ ] Empty test text shows "no matches"
- [ ] Application works without any external dependencies except fonts

### Performance Checkpoints

- [ ] Regex validation completes in < 100ms
- [ ] Match highlighting updates in < 200ms
- [ ] Railroad diagram renders in < 500ms
- [ ] No UI freeze during long operations
