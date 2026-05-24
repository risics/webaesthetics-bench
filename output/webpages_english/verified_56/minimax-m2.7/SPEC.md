# Kanban Task Management Application - Specification

## 1. Project Overview

**Project Name:** FlowBoard
**Type:** Single-page Kanban task management application
**Core Functionality:** A drag-and-drop kanban board with columns, cards, tags, search, and archive capabilities
**Target Users:** Teams and individuals managing tasks and workflows

## 2. UI/UX Specification

### Layout Structure

**Page Sections:**
- Header (fixed top, 64px height)
  - Logo/brand on left
  - Global search bar (centered, 400px max width)
  - Archive toggle button (right side)

- Main Board Area (remaining viewport height, scrollable horizontally)
  - Columns arranged horizontally
  - Column width: 320px fixed
  - Column gap: 24px
  - Board padding: 32px

**Responsive Behavior:**
- Desktop-first design (1024px+): Full horizontal scroll for columns
- Tablet (768px-1023px): Narrower columns (280px), reduced padding
- Mobile (<768px): Stacked vertical view with collapsible columns

### Visual Design

**Color Palette:**
- Background: `#1a1a2e` (deep navy)
- Surface/Cards: `#16213e` (dark blue)
- Column backgrounds: `#0f3460` (medium blue)
- Primary accent: `#e94560` (vibrant coral-red)
- Secondary accent: `#533483` (deep purple)
- Text primary: `#eaeaea` (off-white)
- Text secondary: `#a0a0a0` (muted gray)
- Success/Complete: `#00d9a5` (teal green)
- Warning: `#ffc857` (amber)
- Tag colors: predefined palette of 8 colors

**Typography:**
- Font family: 'Inter', sans-serif (Google Fonts)
- Headings:
  - App title: 24px, 700 weight
  - Column titles: 16px, 600 weight
  - Card titles: 14px, 500 weight
- Body text: 14px, 400 weight
- Small text/tags: 12px, 500 weight

**Spacing System:**
- Base unit: 8px
- Card padding: 16px
- Column padding: 16px
- Section gaps: 24px
- Card gap within column: 12px

**Visual Effects:**
- Card shadows: `0 4px 12px rgba(0,0,0,0.3)`
- Column shadow: `0 8px 24px rgba(0,0,0,0.4)`
- Drag shadow: `0 12px 32px rgba(233,69,96,0.3)`
- Hover transitions: 200ms ease-out
- Card border-radius: 12px
- Column border-radius: 16px
- Button border-radius: 8px

### Components

**Header:**
- Logo: "FlowBoard" text with accent color
- Search input: Pill-shaped, glass-morphism effect, search icon prefix
- Archive button: Ghost style with archive icon, highlights when active

**Column:**
- Header with title (editable on double-click)
- Card count badge
- Add card button (+) at bottom
- Delete column button (hover reveal)
- States: default, hover (elevated), dragging-over (highlighted border)

**Card:**
- Title text (truncated at 2 lines)
- Tag chips (max 3 visible + "+N more")
- Due date indicator (if set)
- Priority indicator (colored left border)
- Drag handle (hover reveal)
- States: default, hover (lifted), dragging (rotated slightly + shadow)

**Card Detail Modal:**
- Full-screen overlay with centered modal (600px width)
- Title input (large, editable)
- Description textarea
- Tag management (add/remove tags)
- Due date picker
- Priority selector (Low/Medium/High/Critical)
- Delete card button (bottom, danger style)
- Close button (top-right X)
- Archive toggle

**Tag Chips:**
- Pill-shaped, colored background with white text
- Remove X button on hover in edit mode
- Preset colors: Red, Orange, Yellow, Green, Teal, Blue, Purple, Pink

**Search/Filter:**
- Real-time filtering as user types
- Highlights matching cards
- Dims non-matching cards
- Shows "X results" count

## 3. Functionality Specification

### Core Features

**Column Management:**
- Create new column via "+ Add Column" button
- Rename column by double-clicking title
- Delete column (with confirmation if cards exist)
- Columns persist in localStorage

**Card Management:**
- Create card via "+" button in column
- Edit card via click (opens detail modal)
- Delete card from detail modal
- Cards persist in localStorage

**Drag and Drop:**
- Cards draggable between columns
- Visual feedback during drag
- Drop zones highlight on drag-over
- Reorder cards within same column
- Smooth animations on drop

**Card Detail Editing:**
- Inline title editing
- Description field (plain text)
- Tag management:
  - Add tag from preset colors
  - Remove tag by clicking X
  - Tags display as colored pills
- Due date selection (date input)
- Priority levels: Low (gray), Medium (blue), High (orange), Critical (red)

**Search & Filtering:**
- Global search bar in header
- Filters cards by title and description
- Real-time results
- Highlights matches, dims non-matches
- Clear button to reset

**Archive:**
- Toggle archive view mode
- Archived cards hidden from board
- Archive accessible via header button
- Unarchive from archive view
- Delete permanently from archive

### User Interactions & Flows

1. **Create Column:** Click "+ Add Column" → Enter title → Press Enter or click away
2. **Create Card:** Click "+" in column → Card created with default title → Open detail modal
3. **Edit Card:** Click card → Modal opens → Edit fields → Changes auto-save on close
4. **Move Card:** Drag card → Drop in new column/position → Order updates
5. **Search:** Type in search bar → Board filters in real-time → Clear to reset

### Data Handling

- **Storage:** localStorage
- **Data Structure:**
```javascript
{
  columns: [
    {
      id: string,
      title: string,
      cardIds: string[]
    }
  ],
  cards: {
    [cardId]: {
      id: string,
      title: string,
      description: string,
      tags: [{name: string, color: string}],
      dueDate: string | null,
      priority: 'low' | 'medium' | 'high' | 'critical',
      archived: boolean,
      createdAt: string
    }
  }
}
```

### Edge Cases

- Empty column displays placeholder text
- Empty board displays onboarding message
- Search with no results shows "No matching cards"
- Maximum 50 cards per column (soft limit with warning)
- Long titles truncate with ellipsis
- Confirm before deleting column with cards

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with specified color palette applied
- [ ] Header fixed at top with search centered
- [ ] Columns display with proper spacing and shadows
- [ ] Cards show tags, priority border, and shadows
- [ ] Drag states clearly visible
- [ ] Modal is centered with overlay

### Functional Checkpoints
- [ ] Can create, rename, and delete columns
- [ ] Can create, edit, and delete cards
- [ ] Cards drag smoothly between columns
- [ ] Card order persists after drag
- [ ] Tags can be added and removed
- [ ] Search filters cards in real-time
- [ ] Archive hides/shows archived cards
- [ ] All data persists after page refresh