# Task Management Kanban Board - Specification

## Project Overview
- **Project Name**: Kanban Board
- **Type**: Single-page web application
- **Core Functionality**: A task management kanban board with drag-and-drop cards, column management, tag system, search, and archive
- **Target Users**: Individual users or small teams managing tasks/projects

## UI/UX Specification

### Layout Structure
- **Header**: Fixed top bar with app title, global search, archive toggle, and "Add Column" button
- **Main Board Area**: Horizontal scrolling container holding all columns
- **Columns**: Vertical containers with header (title + card count + menu) and card list
- **Cards**: Compact task cards with title, tag pills, and drag handle
- **Modal**: Card detail editor with full editing capabilities
- **Responsive Breakpoints**:
  - Desktop (>1024px): Full horizontal scroll board
  - Tablet (768-1024px): Condensed columns
  - Mobile (<768px): Single column view with column selector

### Visual Design

**Color Palette**
- Background: `#1a1a2e` (deep navy)
- Surface/Cards: `#16213e` (dark blue-gray)
- Column Background: `#0f3460` (medium navy)
- Primary Accent: `#e94560` (coral red)
- Secondary Accent: `#533483` (deep purple)
- Success: `#00d9ff` (cyan)
- Warning: `#ffc107` (amber)
- Text Primary: `#eaeaea`
- Text Secondary: `#a0a0a0`
- Border/Divider: `#2a2a4a`

**Typography**
- Font Family: 'Segoe UI', 'Noto Sans SC', system-ui, sans-serif
- Headings: 600 weight
  - App Title: 24px
  - Column Title: 18px
  - Card Title: 15px
- Body: 400 weight, 14px
- Small/Meta: 12px

**Spacing System**
- Base unit: 8px
- Card padding: 12px
- Column padding: 8px
- Column gap: 16px
- Card gap: 8px
- Border radius: 8px (cards), 12px (columns), 4px (buttons/inputs)

**Visual Effects**
- Card shadow: `0 2px 8px rgba(0,0,0,0.3)`
- Card hover shadow: `0 4px 16px rgba(233,69,96,0.2)`
- Column shadow: `0 4px 12px rgba(0,0,0,0.2)`
- Dragging card: opacity 0.7, scale 1.02, rotate 2deg
- Drop target highlight: dashed border with accent color
- Transitions: 200ms ease-out

### Components

**Header Bar**
- Height: 64px
- Contains: Logo/title (left), search input (center), archive toggle + add column button (right)
- Search input with magnifying glass icon, placeholder "Search tasks..."
- Archive toggle: icon button that shows/hides archived items
- Add Column button: primary accent color

**Column**
- Width: 280px (min), flexible
- Header: Editable title, card count badge, dropdown menu (rename, delete, clear cards)
- Add Card button at bottom: dashed border, "+" icon
- Empty state: subtle placeholder text "Drop cards here"
- Drag-over state: highlighted border

**Card**
- Min-height: 60px
- Shows: Title (truncated if long), tags (max 3 visible + overflow indicator), drag handle
- Tag pills: colored backgrounds with white text, 6px padding horizontal
- Hover: elevated shadow, slight scale
- Dragging: reduced opacity, rotation, cursor grabbing
- Archived indicator: muted/strikethrough title

**Card Detail Modal**
- Overlay: semi-transparent black
- Modal: 560px max-width, centered
- Sections:
  - Title (large, editable)
  - Description (textarea, auto-resize)
  - Tags (editable tag chips with color picker)
  - Status dropdown (active/archived)
  - Created date (auto-generated, read-only)
  - Delete button (bottom, danger color)
- Close: X button or click outside

**Tag Chip**
- Height: 24px
- Border-radius: 12px
- Colors (user selectable):
  - Red: `#e94560`
  - Orange: `#ff6b35`
  - Yellow: `#ffc107`
  - Green: `#4caf50`
  - Blue: `#2196f3`
  - Purple: `#9c27b0`
  - Gray: `#607d8b`

**Add Tag Popover**
- Appears when adding tag
- Color grid (7 colors)
- Text input for tag name
- Add/Cancel buttons

## Functionality Specification

### Core Features

**1. Column Management**
- Create new column: Click "Add Column" button
  - Prompts for column name
  - New column appears at the right end
  - Auto-focus on column title for immediate editing
- Rename column: Click column title or menu option
  - Inline editing with input field
  - Enter to confirm, Escape to cancel
- Delete column: Menu option
  - Confirmation dialog if column has cards
  - Cards are deleted with column
- Clear column: Menu option
  - Removes all cards from column

**2. Card Management**
- Create card: Click "+ Add Card" at column bottom
  - Quick add: just title
  - Opens inline input at bottom of column
- Edit card: Click on card to open detail modal
  - All fields editable
  - Auto-save on field blur or Enter
- Delete card: Delete button in modal
  - Confirmation required
- Archive card: Toggle in card detail modal
  - Archived cards show with muted style
  - Can be unarchived

**3. Drag and Drop**
- Drag cards within column to reorder
- Drag cards across columns
- Visual feedback during drag:
  - Card becomes semi-transparent
  - Drop zones highlight
  - Insertion point indicator
- Persist order in localStorage

**4. Tag System**
- Predefined tag colors
- Create tags with name and color
- Add multiple tags to cards
- Remove tags from cards (X button on tag chip)
- Tags visible on card preview (max 3 + overflow)
- Tag colors used as background with white text

**5. Search & Filter**
- Global search bar in header
- Real-time filtering as user types
- Searches card titles and descriptions
- Matching cards highlighted, non-matching dimmed
- Empty search state: show all
- Filter works across all visible columns

**6. Archive**
- Toggle to show/hide archived cards
- Archived cards visually distinct
- Archived section per column or global archive view
- Can restore archived cards

### Data Handling
- All data stored in localStorage
- Data structure:
  ```json
  {
    "columns": [
      {
        "id": "col_xxx",
        "title": "Column Name",
        "cards": ["card_id_1", "card_id_2"]
      }
    ],
    "cards": {
      "card_id_xxx": {
        "id": "card_id_xxx",
        "title": "Card Title",
        "description": "Card description text",
        "tags": [{"name": "Bug", "color": "#e94560"}],
        "archived": false,
        "createdAt": "ISO date string"
      }
    }
  }
  ```

### Edge Cases
- Empty board: Show welcome message with "Create your first column" prompt
- Empty column: Show "No cards yet" placeholder
- Long titles: Truncate with ellipsis
- Many tags: Show max 3, indicate overflow (+N)
- Search no results: Show "No matching tasks" message
- Delete last column: Allowed, show empty state
- Drag to same position: No-op, no state change
- localStorage full: Show error toast

## Acceptance Criteria

1. User can create, rename, and delete columns
2. User can create cards with title
3. User can drag cards within and across columns
4. Drag and drop updates card order correctly
5. Card detail modal opens on card click
6. Card title, description, and tags are editable
7. Tags can be added with custom colors
8. Global search filters cards in real-time
9. Archive toggle shows/hides archived cards
10. Archived cards have distinct visual style
11. All data persists across page reload
12. No console errors during normal operation
13. Smooth animations for drag/drop and transitions
14. Responsive layout works on tablet and mobile