# Markdown Editor - Specification

## Project Overview
- **Project Name**: Markdown Editor
- **Type**: Single-page web application (SPA)
- **Core Functionality**: A feature-rich Markdown editor with live preview, syntax toolbar, HTML export, and fullscreen mode
- **Target Users**: Writers, developers, and anyone who needs to edit Markdown documents

## UI/UX Specification

### Layout Structure
- **Header**: Fixed top toolbar containing editor title and action buttons
- **Main Area**: Split-pane layout
  - Left pane: Markdown editor (textarea)
  - Right pane: Live preview (rendered HTML)
- **Responsive**: On smaller screens, stack vertically with tabs to switch between edit/preview

### Visual Design

#### Color Palette
- **Background (Dark theme)**: `#1a1a2e` (deep navy)
- **Editor Background**: `#16213e` (dark blue)
- **Preview Background**: `#0f3460` (medium blue)
- **Primary Accent**: `#e94560` (coral red)
- **Secondary Accent**: `#533483` (purple)
- **Text Primary**: `#eaeaea`
- **Text Secondary**: `#a0a0a0`
- **Border Color**: `#2a2a4a`
- **Toolbar Background**: `#131322`

#### Typography
- **Editor Font**: `'JetBrains Mono', 'Fira Code', monospace` - 14px
- **Preview Font**: `'Merriweather', Georgia, serif` - 16px
- **Toolbar Font**: `'Inter', system-ui, sans-serif` - 13px
- **Headings**: Weighted scale (h1: 2.2em, h2: 1.8em, h3: 1.4em)

#### Spacing System
- Base unit: 8px
- Toolbar height: 48px
- Pane gap: 0 (seamless split)
- Content padding: 24px
- Button padding: 8px 16px

#### Visual Effects
- Subtle box-shadow on panes: `0 4px 20px rgba(0,0,0,0.3)`
- Smooth transitions: 0.3s ease for hover states
- Toolbar buttons: scale(1.05) on hover
- Active button glow effect with primary accent
- Divider line between panes with gradient

### Components

#### Header Toolbar
- Logo/Title: "MarkDown" with accent color icon
- Toolbar buttons (left side):
  - Bold (B)
  - Italic (I)
  - Heading (H)
  - Quote (")
  - Code (`)
  - Link (🔗)
  - Image (🖼)
  - List (•)
  - Ordered List (#)
  - Horizontal Rule (—)
- Action buttons (right side):
  - Export HTML
  - Fullscreen Toggle
- States: hover (lighten 10%), active (scale + glow)

#### Editor Pane
- Full-height textarea with no border
- Line numbers (optional enhancement)
- Syntax-aware text coloring (optional)
- Placeholder text: "Start writing your markdown here..."

#### Preview Pane
- Rendered HTML with styled elements
- Scrollable container
- Styled blockquotes, code blocks, tables, lists

#### Fullscreen Mode
- Hides header toolbar (except exit button)
- Editor takes full viewport
- Preview hidden in fullscreen (edit only)
- Press Escape or click exit to leave fullscreen

## Functionality Specification

### Core Features

1. **Real-time Preview**
   - Updates on every keystroke with 100ms debounce
   - Parses Markdown to HTML using marked.js library
   - Sanitizes output to prevent XSS

2. **Toolbar Syntax Insertion**
   - Bold: Wraps selection with `**text**`
   - Italic: Wraps selection with `*text*`
   - Heading: Prepends `# ` to current line
   - Quote: Prepends `> ` to current line
   - Code: Wraps with backticks or code block
   - Link: Inserts `[text](url)` template
   - Image: Inserts `![alt](url)` template
   - Unordered List: Prepends `- ` to line
   - Ordered List: Prepends `1. ` to line
   - Horizontal Rule: Inserts `---`
   - If text selected, wraps; otherwise inserts template

3. **Export HTML**
   - Generates standalone HTML file with embedded CSS
   - Downloads as `document.html`
   - Includes basic styling matching preview appearance

4. **Fullscreen Editing**
   - Toggle button activates fullscreen mode
   - Only editor visible, preview hidden
   - Toolbar remains accessible (semi-transparent)
   - Escape key exits fullscreen

### User Interactions
- Click toolbar button → Insert syntax at cursor
- Type in editor → Preview updates
- Click Export → Download HTML file
- Click Fullscreen → Enter fullscreen mode
- Escape key → Exit fullscreen mode

### Edge Cases
- Empty editor: Show placeholder, preview shows nothing
- Very long documents: Virtual scrolling not required, but smooth
- No selection for wrap: Insert template at cursor
- Export empty document: Still export (empty HTML)

## Acceptance Criteria

1. ✓ Page loads with split-pane editor and preview
2. ✓ Typing in editor immediately updates preview
3. ✓ All toolbar buttons insert correct Markdown syntax
4. ✓ Export creates downloadable HTML file
5. ✓ Fullscreen mode hides preview, shows only editor
6. ✓ Escape exits fullscreen mode
7. ✓ Responsive layout works on tablet/mobile
8. ✓ No console errors on load or interaction
