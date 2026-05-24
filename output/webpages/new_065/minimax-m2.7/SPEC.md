# Code Snippet Collection Manager - Specification

## Project Overview
- **Project Name**: Snippet Vault
- **Type**: Single-page Web Application
- **Core Functionality**: A code snippet collection manager with CRUD operations, language filtering, search, syntax highlighting, and one-click copy
- **Target Users**: Developers who want to organize and reuse code snippets

## UI/UX Specification

### Layout Structure
- **Header**: Fixed top navigation with app title and action buttons
- **Main Content**:
  - Left sidebar: Language filter tags (collapsible on mobile)
  - Center: Snippet cards grid/list
  - Modal: Add/Edit snippet form
- **Responsive Breakpoints**:
  - Desktop: > 1024px (sidebar + main content)
  - Tablet: 768px - 1024px (collapsible sidebar)
  - Mobile: < 768px (hamburger menu, full-width cards)

### Visual Design

#### Color Palette
- **Background Dark**: `#0d1117` (deep space black)
- **Surface**: `#161b22` (card background)
- **Surface Elevated**: `#21262d` (modals, hover states)
- **Border**: `#30363d` (subtle borders)
- **Primary**: `#58a6ff` (interactive elements, links)
- **Accent Green**: `#3fb950` (success, add actions)
- **Accent Orange**: `#d29922` (edit actions)
- **Accent Red**: `#f85149` (delete, errors)
- **Text Primary**: `#e6edf3` (main text)
- **Text Secondary**: `#8b949e` (muted text)
- **Text Muted**: `#6e7681` (placeholders)

#### Typography
- **Font Family**:
  - UI: `'JetBrains Mono', 'Fira Code', monospace` for headings
  - Body: `'Inter', -apple-system, sans-serif` for descriptions
  - Code: `'Fira Code', 'JetBrains Mono', monospace`
- **Font Sizes**:
  - App Title: 24px, weight 700
  - Section Headers: 18px, weight 600
  - Card Title: 16px, weight 600
  - Body Text: 14px, weight 400
  - Code: 13px, weight 400
  - Tags: 12px, weight 500

#### Spacing System
- Base unit: 8px
- Card padding: 16px (2 units)
- Card gap: 16px
- Section margin: 24px (3 units)
- Border radius: 8px (cards), 6px (buttons), 4px (tags)

#### Visual Effects
- Card shadow: `0 4px 6px rgba(0, 0, 0, 0.3)`
- Hover lift: `transform: translateY(-2px)` with shadow enhancement
- Button hover: brightness increase 10%
- Transitions: 200ms ease-out for all interactions
- Code block background: `#0d1117` with subtle inner glow
- Syntax highlighting: GitHub Dark theme style

### Components

#### Header
- Logo/Title on left with code bracket icon `</>`
- "New Snippet" button (green accent) on right
- Search input (expandable on mobile)

#### Sidebar (Language Filters)
- "All" option at top
- Language tags with icons and count badges:
  - JavaScript, TypeScript, Python, Go, Rust, Java, C++, HTML, CSS, SQL, Shell, Other
- Each tag shows snippet count in parentheses
- Active tag highlighted with primary color

#### Snippet Card
- Title (top, bold)
- Language tag badge (colored by language)
- Description (2-line clamp)
- Code preview (first 5 lines, syntax highlighted)
- Footer: Created date, Copy button, Edit button, Delete button
- Hover: subtle lift and border glow

#### Add/Edit Modal
- Overlay backdrop with blur
- Form fields:
  - Title (required)
  - Language (dropdown select)
  - Description (optional textarea)
  - Code (textarea with monospace font, auto-resize)
- Cancel and Save buttons
- Close on backdrop click or Escape key

#### Copy Button
- Icon: clipboard icon
- States: default, hover, clicked (shows checkmark for 2s)
- Toast notification: "Copied to clipboard!"

#### Delete Confirmation
- Inline confirmation or small modal
- "Are you sure?" with Cancel/Delete buttons

## Functionality Specification

### Core Features

1. **Create Snippet**
   - Open modal with empty form
   - Validate title and code are required
   - Auto-detect language from dropdown
   - Save to localStorage

2. **Read Snippets**
   - Load from localStorage on page load
   - Display as responsive card grid
   - Show code preview with syntax highlighting
   - Persist sample snippets for demo

3. **Update Snippet**
   - Open modal pre-filled with snippet data
   - Preserve created date, update modified date
   - Save changes to localStorage

4. **Delete Snippet**
   - Show confirmation before delete
   - Remove from localStorage
   - Update UI immediately

5. **Search**
   - Real-time search as user types
   - Search in title, description, and code content
   - Debounced (300ms) for performance
   - Clear button to reset search

6. **Filter by Language**
   - Click sidebar tag to filter
   - Multiple languages NOT supported (single select)
   - "All" shows unfiltered list
   - Search + filter can combine

7. **Syntax Highlighting**
   - Use Prism.js or Highlight.js from CDN
   - Support all listed languages
   - Line numbers for code blocks

8. **Copy to Clipboard**
   - One-click copy entire snippet code
   - Visual feedback (icon change + toast)
   - Works on all browsers

### Data Structure
```javascript
{
  id: string (UUID),
  title: string,
  language: string,
  description: string,
  code: string,
  createdAt: ISO date string,
  updatedAt: ISO date string
}
```

### Edge Cases
- Empty state: "No snippets yet" message with CTA
- Search no results: "No snippets match your search"
- Very long code: Scrollable code block with max-height
- Very long title: Truncate with ellipsis
- localStorage unavailable: Show warning banner

## Acceptance Criteria

1. Page loads without errors in modern browsers
2. All CRUD operations work and persist across refresh
3. Search filters snippets in real-time
4. Language filter shows correct subset
5. Syntax highlighting works for all languages
6. Copy button copies code and shows feedback
7. Modal opens/closes properly with animations
8. Responsive layout works on mobile/tablet/desktop
9. No console errors during normal operation
10. Keyboard navigation works (Tab, Escape to close modal)
