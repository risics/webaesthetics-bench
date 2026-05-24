# Code Snippet Collection Manager - Specification

## 1. Project Overview

- **Project Name**: Snippet Vault
- **Project Type**: Single-page web application (SPA)
- **Core Functionality**: A code snippet collection manager with CRUD operations, language filtering, syntax highlighting, and one-click copy functionality
- **Target Users**: Developers who want to organize and store reusable code snippets

## 2. UI/UX Specification

### Layout Structure

**Page Sections**:
1. **Header** (fixed top): Logo, search bar, "New Snippet" button
2. **Sidebar** (left, 260px): Language filter tags with counts
3. **Main Content Area**: Snippet cards grid (responsive)
4. **Modal Overlay**: For create/edit snippet forms

**Responsive Breakpoints**:
- Desktop: > 1024px (sidebar visible, 3-column grid)
- Tablet: 768px - 1024px (sidebar visible, 2-column grid)
- Mobile: < 768px (sidebar collapsed to hamburger, 1-column grid)

### Visual Design

**Color Palette**:
- Background: `#0d1117` (deep dark)
- Surface/Cards: `#161b22` (elevated dark)
- Surface Elevated: `#21262d` (modals, hover states)
- Border: `#30363d` (subtle borders)
- Primary Accent: `#58a6ff` (links, primary buttons)
- Secondary Accent: `#238636` (success, save)
- Danger: `#f85149` (delete, errors)
- Warning: `#d29922` (edit, caution)
- Text Primary: `#e6edf3`
- Text Secondary: `#8b949e`
- Text Muted: `#6e7681`

**Typography**:
- Font Family: `'JetBrains Mono', 'Fira Code', 'SF Mono', monospace` for code
- Font Family: `'Inter', -apple-system, BlinkMacSystemFont, sans-serif` for UI
- Heading Large: 24px, weight 600
- Heading Medium: 18px, weight 600
- Body: 14px, weight 400
- Small/Labels: 12px, weight 500
- Code: 13px

**Spacing System**:
- Base unit: 4px
- XS: 4px
- SM: 8px
- MD: 16px
- LG: 24px
- XL: 32px
- XXL: 48px

**Visual Effects**:
- Card shadows: `0 8px 24px rgba(0,0,0,0.4)`
- Hover transitions: 150ms ease-out
- Border radius: 8px (cards), 6px (buttons), 4px (inputs)
- Gradient accent: `linear-gradient(135deg, #58a6ff 0%, #1f6feb 100%)`

### Components

**Header**:
- Height: 64px
- Logo: "Snippet Vault" with terminal icon (CSS-drawn)
- Search input: 320px width, magnifying glass icon
- New Snippet button: Primary accent gradient

**Sidebar**:
- Width: 260px
- "All Snippets" option at top
- Language tags list with snippet counts
- Collapse button on mobile

**Snippet Card**:
- Title (truncated at 50 chars)
- Description (2 lines max, truncated)
- Language badge (colored by language)
- Code preview (max 6 lines, syntax highlighted)
- Action buttons: Copy, Edit, Delete
- Created date (relative: "2 days ago")

**Modal Form**:
- Title input (required)
- Description textarea (optional)
- Language select dropdown
- Code textarea (required, monospace)
- Cancel and Save buttons
- Delete button (edit mode only, with confirmation)

**Language Badge Colors**:
- JavaScript: `#f7df1e` (yellow)
- Python: `#3776ab` (blue)
- TypeScript: `#3178c6` (blue)
- HTML: `#e34c26` (orange)
- CSS: `#1572b6` (blue)
- SQL: `#e38c00` (orange)
- Bash: `#4eaa25` (green)
- Go: `#00add8` (cyan)
- Rust: `#dea584` (orange)
- Java: `#b07219` (brown)
- C++: `#f34b7d` (pink)
- Ruby: `#cc342d` (red)
- PHP: `#777bb4` (purple)
- Swift: `#fa7343` (orange)
- Kotlin: `#a97bff` (purple)
- Other: `#8b949e` (gray)

## 3. Functionality Specification

### Core Features

**Create Snippet**:
- Click "New Snippet" button
- Modal opens with empty form
- Fill title (required), description, select language, paste/write code
- Click "Save" to create
- Snippet appears at top of grid (sorted by creation date)

**Read Snippet**:
- All snippets displayed as cards in grid
- Default sort: newest first
- Click card to expand full code view (inline expansion)
- Code is syntax highlighted using Highlight.js

**Update Snippet**:
- Click edit icon on card
- Modal opens with pre-filled data
- Modify fields and click "Save"
- Changes reflected immediately

**Delete Snippet**:
- Click delete icon on card
- Confirmation prompt appears
- Click "Delete" to confirm
- Snippet removed with fade-out animation

**Copy Code**:
- Click copy icon on card
- Code copied to clipboard
- Icon changes to checkmark for 2 seconds
- Toast notification "Copied to clipboard!"

**Filter by Language**:
- Click language tag in sidebar
- Grid shows only snippets with that language
- "All Snippets" shows everything
- Active filter highlighted

**Search Snippets**:
- Type in search bar
- Filters by title, description, and code content
- Real-time filtering as you type
- Clear button when text present

### User Interactions

- Hover on card: slight lift (translateY -2px), border glow
- Click on language badge: filter by that language
- Double-click code: select all code
- Escape key: close modal if open

### Data Handling

- **Storage**: localStorage (JSON serialized)
- **Data Model**:
  ```json
  {
    "snippets": [
      {
        "id": "uuid-v4",
        "title": "string",
        "description": "string",
        "language": "string",
        "code": "string",
        "createdAt": "ISO-8601",
        "updatedAt": "ISO-8601"
      }
    ]
  }
  ```
- **Sample Data**: 5 pre-populated snippets in different languages

### Edge Cases

- Empty state: "No snippets yet. Create your first snippet!"
- No search results: "No snippets match your search."
- No filter results: "No snippets with this language."
- Code overflow: scrollable code area (max 400px height in card)
- Long titles: truncated with ellipsis
- localStorage full: alert user

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with specified color palette applied
- [ ] Header fixed at top with search and new button visible
- [ ] Sidebar shows language filters with accurate counts
- [ ] Snippet cards display in responsive grid
- [ ] Modal centered with backdrop blur
- [ ] Syntax highlighting working for all major languages
- [ ] Copy button shows success state feedback

### Functional Checkpoints
- [ ] Can create new snippet with all fields
- [ ] Can edit existing snippet
- [ ] Can delete snippet with confirmation
- [ ] Can copy code to clipboard
- [ ] Search filters snippets in real-time
- [ ] Language filter works correctly
- [ ] Data persists after page refresh (localStorage)
- [ ] Empty states display appropriately
- [ ] Form validation prevents empty required fields