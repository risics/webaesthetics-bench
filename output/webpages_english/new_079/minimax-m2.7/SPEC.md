# RegEx Visualizer - Specification

## Project Overview
- **Project Name**: RegEx Visualizer
- **Type**: Interactive Web Tool
- **Core Functionality**: A real-time regular expression visualization and testing tool with railroad diagram representation
- **Target Users**: Developers, students, and anyone learning or working with regular expressions

## UI/UX Specification

### Layout Structure

**Page Sections**:
1. **Header** (60px height) - Title and brief description
2. **Input Panel** (left side, 35% width) - Regex input with flags
3. **Visualization Panel** (right side, 65% width) - Railroad diagram SVG
4. **Test Area** (below input panel) - Test string input
5. **Results Panel** (below test area, full width) - Match highlights and details table

**Responsive Breakpoints**:
- Desktop: > 1024px (two-column layout)
- Tablet: 768px - 1024px (stacked layout)
- Mobile: < 768px (single column, compact)

### Visual Design

**Color Palette**:
- Background: `#0a0a0f` (deep navy black)
- Surface: `#12121a` (dark card background)
- Surface Elevated: `#1a1a24` (input fields)
- Primary Accent: `#00ff88` (neon green - matches)
- Secondary Accent: `#00d4ff` (electric cyan - highlights)
- Warning: `#ff6b35` (orange - errors/invalid)
- Text Primary: `#e8e8ec` (off-white)
- Text Secondary: `#7a7a8c` (muted gray)
- Border: `#2a2a3a` (subtle borders)

**Typography**:
- Headings: "JetBrains Mono", monospace
- Body: "Inter", sans-serif
- Code/Regex: "JetBrains Mono", monospace
- Font sizes: H1 28px, H2 20px, Body 14px, Code 16px

**Spacing System**:
- Base unit: 8px
- Margins: 16px (compact), 24px (standard), 32px (spacious)
- Padding: 12px (inputs), 16px (cards), 24px (sections)
- Border radius: 8px (inputs), 12px (cards)

**Visual Effects**:
- Box shadows: `0 4px 24px rgba(0, 255, 136, 0.08)` for cards
- Glow effect on matched text: `0 0 8px rgba(0, 255, 136, 0.6)`
- Input focus: border color transition to primary accent
- Subtle gradient overlays on panels

### Components

**Regex Input Field**:
- Large monospace input (18px font)
- Placeholder: "Enter your regex pattern..."
- Real-time validation indicator (green check / red X)
- States: default, focused (cyan border glow), valid (green border), invalid (orange border + error message)

**Flags Selector**:
- Toggle buttons for: g (global), i (case insensitive), m (multiline), s (dotall), u (unicode)
- Active state: filled with accent color
- Inactive state: outlined

**Test String Input**:
- Multi-line textarea
- Line numbers displayed
- 200px minimum height

**Match Highlighter**:
- Displays test string with matches highlighted
- Different colors for capture groups
- Match count badge

**Match Details Table**:
- Columns: Index, Match, Start Position, End Position, Groups
- Sortable by clicking headers
- Alternating row colors
- Hover highlight

**Railroad Diagram SVG**:
- Auto-scales to fit container
- Styled with matching color scheme
- Node types: Literal, Character Class, Quantifier, Group, Alternation, Anchor
- Animated path drawing on regex change

## Functionality Specification

### Core Features

1. **Real-time Regex Validation**
   - Parse regex on input change (debounced 150ms)
   - Display syntax errors with position indicator
   - Validate on every keystroke

2. **Pattern Matching**
   - Execute regex against test string
   - Support all standard regex flags
   - Capture groups with named group support
   - Show match indices and values

3. **Highlight Display**
   - Wrap matches in styled spans
   - Support multiple matches
   - Color-code capture groups differently

4. **Match Details Table**
   - List all matches with full details
   - Show captured groups for each match
   - Click to highlight corresponding text

5. **Railroad Diagram Visualization**
   - Convert regex to railroad diagram syntax
   - Render as interactive SVG
   - Show regex structure clearly
   - Node types with distinct styling:
     - Literals: rounded rectangles
     - Character classes: brackets
     - Quantifiers: star/plus badges
     - Groups: container boxes
     - Anchors: diamond shapes

### User Interactions

- Type in regex field → instant validation + diagram update
- Toggle flags → re-execute matching
- Type/paste test string → show matches immediately
- Click table row → scroll to and pulse corresponding match
- Hover railroad node → show tooltip with details
- Zoom railroad diagram with mouse wheel

### Edge Cases

- Empty regex: show placeholder message
- Invalid regex: show error, keep last valid diagram
- No matches: show "No matches found" message
- Very long regex: horizontal scroll for diagram
- Very long test string: virtualized highlighting
- Special characters: proper escaping in display

## Acceptance Criteria

1. Regex input validates in real-time with visual feedback
2. Valid regex produces railroad diagram within 200ms of typing
3. Invalid regex shows error message with specific syntax error
4. All matches in test string are highlighted with distinct colors
5. Match table shows all captures including named groups
6. Railroad diagram accurately represents regex structure
7. All interactive elements are responsive and provide feedback
8. Page loads without console errors
9. Works in modern browsers (Chrome, Firefox, Safari, Edge)