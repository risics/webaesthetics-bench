# Markdown Editor - Main Editing Page Specification

## 1. Project Overview

- **Project name**: Markdown Editor
- **Type**: Single-page web application
- **Core functionality**: A feature-rich Markdown editing interface with real-time preview, syntax toolbar, HTML export, and fullscreen mode
- **Target users**: Writers, developers, and content creators who work with Markdown

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────┐
│  Header (Title + Action Buttons)                        │
├─────────────────────────────────────────────────────────┤
│  Toolbar (Formatting buttons)                           │
├──────────────────────────┬──────────────────────────────┤
│                          │                              │
│   Editor Pane            │   Preview Pane               │
│   (Markdown input)       │   (Live HTML render)         │
│                          │                              │
│                          │                              │
└──────────────────────────┴──────────────────────────────┘
```

- **Header**: 60px height, contains logo/title on left, action buttons on right
- **Toolbar**: 48px height, horizontal row of icon buttons
- **Main content area**: Split view with editor (left) and preview (right), 50/50 default
- **Fullscreen mode**: Editor expands to full width, preview hidden, toolbar stays visible

### Responsive Breakpoints

- **Desktop** (>1024px): Side-by-side editor and preview
- **Tablet** (768-1024px): Side-by-side with narrower panes
- **Mobile** (<768px): Tabbed view switching between editor and preview

### Visual Design

**Color Palette**
- Background (main): `#1a1a2e` (deep navy)
- Background (panels): `#16213e` (darker navy)
- Background (toolbar): `#0f0f1a` (near black)
- Primary accent: `#e94560` (vibrant coral red)
- Secondary accent: `#533483` (deep purple)
- Text primary: `#eaeaea` (off-white)
- Text secondary: `#a0a0a0` (muted gray)
- Border color: `#2a2a4a` (subtle purple-gray)
- Button hover: `#e94560` with 20% opacity glow

**Typography**
- UI text: 'JetBrains Mono', monospace (for code editor feel)
- Preview headings: 'Playfair Display', serif
- Preview body: 'Source Sans Pro', sans-serif
- Editor font: 'JetBrains Mono', monospace
- Base size: 14px for editor, 16px for preview

**Spacing System**
- Base unit: 8px
- Panel padding: 24px
- Button gaps: 8px
- Section margins: 16px

**Visual Effects**
- Panel borders: 1px solid border color
- Button hover: Box-shadow glow with primary accent
- Active toggle: Left border 3px solid primary accent
- Smooth transitions: 0.2s ease for all interactive elements
- Preview pane subtle gradient overlay at top

### Components

**Header**
- Title: "Markdown Editor" with small markdown icon
- Buttons: Export HTML, Toggle Fullscreen
- Button style: Ghost buttons with border, hover fills with accent

**Toolbar Buttons** (icon + tooltip)
- Bold (B), Italic (I), Strikethrough (S)
- Heading (H1, H2, H3 dropdown)
- Quote (), Bullet list, Numbered list
- Code (inline), Code block
- Link, Image
- Horizontal rule
- Undo, Redo

**Button States**
- Default: Transparent background, muted text
- Hover: Accent background at 20% opacity, accent text
- Active/Pressed: Accent background at 40% opacity
- Disabled: 50% opacity, no pointer events

**Editor Pane**
- Textarea with monospace font
- Line numbers (optional enhancement)
- Tab key inserts 2 spaces
- Placeholder text with hint

**Preview Pane**
- Rendered HTML with styled typography
- Scrollable independent of editor
- Empty state shows placeholder message

**Fullscreen Toggle**
- Icon changes: expand ↔ compress
- Smooth width transition

## 3. Functionality Specification

### Core Features

**Real-time Preview**
- Debounced rendering (150ms delay) on input
- Support for standard Markdown syntax
- GitHub-flavored Markdown subset
- Sanitized HTML output (XSS protection)

**Toolbar Syntax Insertion**
- Insert syntax at cursor position
- Wrap selected text with syntax characters
- For pair operators (bold, italic): wraps selection or places cursor inside
- For single operators (HR, headings): inserts at new line
- List operators: toggle line prefix or insert new item

**HTML Export**
- Generate clean HTML from current Markdown
- Trigger browser download of .html file
- Include basic styling inline for standalone viewing
- Filename: `exported-document.html`

**Fullscreen Editing**
- Toggle button in header
- When active: editor takes 100% width, preview hidden
- Toolbar remains visible
- Keyboard shortcut: Ctrl/Cmd + Shift + F
- Smooth transition animation

### User Interactions

- Type in editor → Preview updates in real-time
- Click toolbar button → Syntax inserted at cursor
- Select text + click pair button → Text wrapped with syntax
- Click Export → Downloads HTML file
- Click Fullscreen → Toggles fullscreen mode
- Press Escape (in fullscreen) → Exit fullscreen mode

### Edge Cases

- Empty editor: Show placeholder in preview
- Very long documents: Handle with efficient rendering
- Invalid Markdown: Gracefully render what's possible
- Rapid typing: Debounce to prevent lag
- Copy/paste: Preserve formatting where possible

## 4. Technical Implementation

**External Dependencies (CDN)**
- Marked.js: Markdown parsing
- DOMPurify: HTML sanitization
- Google Fonts: JetBrains Mono, Playfair Display, Source Sans Pro

**Architecture**
- Single index.html file
- Inline CSS in `<style>` tag
- Inline JavaScript in `<script>` tag
- No build tools or local dependencies

**State Management**
- Editor content: textarea value
- Fullscreen mode: boolean flag
- Preview content: innerHTML of preview div

## 5. Acceptance Criteria

1. Page loads without errors or console errors
2. Editor textarea accepts text input
3. Preview pane renders Markdown to HTML in real-time
4. All toolbar buttons insert correct Markdown syntax
5. Selected text gets wrapped with syntax (bold, italic, etc.)
6. Export HTML button downloads properly formatted HTML file
7. Fullscreen toggle hides/shows preview and expands editor
8. Keyboard shortcut Ctrl+Shift+F toggles fullscreen
9. Escape key exits fullscreen mode
10. UI matches color palette and typography specifications
11. Responsive behavior works on different screen sizes
12. No XSS vulnerabilities in preview (sanitized output)