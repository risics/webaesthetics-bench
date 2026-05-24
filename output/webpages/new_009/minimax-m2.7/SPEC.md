# Inventory Management System - Product List Page

## Project Overview
- **Project name**: Inventory Management System
- **Type**: Single-page web application (SPA)
- **Core functionality**: A comprehensive product inventory management interface with category filtering, multi-condition search, inline editing, batch operations, and pagination
- **Target users**: Warehouse managers, inventory clerks, small business owners

## UI/UX Specification

### Layout Structure
- **Overall**: Fixed sidebar (category tree) + main content area (search + table)
- **Header**: Top navigation bar with logo and user info (h: 60px)
- **Sidebar**: Left category tree panel (w: 260px, collapsible)
- **Main Content**:
  - Search/filter bar at top
  - Product table below
  - Pagination footer

### Responsive Breakpoints
- Desktop: > 1200px (full layout)
- Tablet: 768px - 1200px (collapsed sidebar)
- Mobile: < 768px (hidden sidebar, stacked filters)

### Visual Design

#### Color Palette
- **Primary**: #2563eb (blue)
- **Primary dark**: #1d4ed8
- **Secondary**: #64748b (slate)
- **Accent**: #f59e0b (amber)
- **Success**: #10b981 (emerald)
- **Danger**: #ef4444 (red)
- **Warning**: #f59e0b (yellow)
- **Background**: #f8fafc (light slate)
- **Surface**: #ffffff (white)
- **Border**: #e2e8f0
- **Text primary**: #1e293b
- **Text secondary**: #64748b
- **Text muted**: #94a3b8

#### Typography
- **Font family**: "Inter", -apple-system, BlinkMacSystemFont, sans-serif
- **Headings**:
  - H1: 24px, weight 700
  - H2: 20px, weight 600
  - H3: 16px, weight 600
- **Body**: 14px, weight 400
- **Small**: 12px, weight 400
- **Monospace** (for numbers/codes): "JetBrains Mono", monospace

#### Spacing System
- Base unit: 4px
- xs: 4px, sm: 8px, md: 16px, lg: 24px, xl: 32px

#### Visual Effects
- Card shadow: 0 1px 3px rgba(0,0,0,0.1), 0 1px 2px rgba(0,0,0,0.06)
- Hover shadow: 0 4px 6px rgba(0,0,0,0.1)
- Border radius: 8px (cards), 6px (buttons), 4px (inputs)
- Transitions: 150ms ease-in-out

### Components

#### 1. Top Navigation Bar
- Logo on left
- Search icon + notifications + user avatar on right
- States: default, notification badge (red dot)

#### 2. Category Tree (Sidebar)
- Collapsible tree structure with expand/collapse icons
- Categories with product counts
- Hover: background #f1f5f9
- Selected: background #eff6ff, color #2563eb, left border 3px #2563eb
- Icons: folder icons for categories

#### 3. Search Filter Bar
- Search input with icon (full-width on mobile)
- Filter dropdowns: Status, Stock Level
- Date range picker (optional)
- Clear all filters button
- Active filter tags

#### 4. Product Table
- Columns: Checkbox, SKU, Product Name, Category, Price, Stock, Status, Actions
- Sortable column headers (click to sort)
- Row hover state: background #f8fafc
- Selected row: background #eff6ff

#### 5. Inline Stock Editor
- Click on stock quantity to edit inline
- Input field with save/cancel buttons
- Validation: numbers only, min 0
- States: view mode, edit mode, saving (spinner)

#### 6. Batch Action Bar
- Appears when items selected
- Shows count of selected items
- Actions: Delete, Export, Change Status
- Cancel selection button

#### 7. Pagination
- Page info: "Showing 1-10 of 156 products"
- Page numbers with ellipsis for large sets
- Previous/Next buttons
- Items per page selector

#### 8. Status Badges
- In Stock: green (#dcfce7 bg, #16a34a text)
- Low Stock: amber (#fef3c7 bg, #d97706 text)
- Out of Stock: red (#fee2e2 bg, #dc2626 text)
- Discontinued: gray (#f1f5f9 bg, #64748b text)

## Functionality Specification

### Core Features

#### 1. Category Tree Filtering
- Hierarchical category display (3 levels max)
- Click category to filter products
- "All Products" option at top
- Show product count per category
- Expand/collapse subcategories

#### 2. Multi-Condition Search
- Text search: product name, SKU, description
- Debounced input (300ms delay)
- Clear search button
- Search result highlights

#### 3. Filter Options
- Status filter: All, In Stock, Low Stock, Out of Stock, Discontinued
- Stock level filter: All, >100, 50-100, 10-50, <10
- Price range: min/max inputs

#### 4. Product Table
- Display 10/20/50/100 items per page
- Sort by: Name, SKU, Price, Stock (asc/desc)
- Inline stock editing with Enter to save, Escape to cancel
- Row selection with checkboxes
- Select all / deselect all

#### 5. Inline Editing
- Click stock quantity cell to enter edit mode
- Input auto-focuses
- Validate input (non-negative integers only)
- Show confirmation for large changes (>50% difference)
- Keyboard: Enter saves, Escape cancels
- Visual feedback: green flash on success, red shake on error

#### 6. Batch Operations
- Bulk delete with confirmation modal
- Bulk status change
- Export selected to CSV
- Minimum 1 item required for batch actions

#### 7. Pagination
- Configurable page size: 10, 20, 50, 100
- Jump to specific page
- Smooth transitions
- Maintain sort/filter state across pages

### Data Handling
- Client-side data storage (mock data array)
- Simulated API delay (200ms) for operations
- Local state management

### Edge Cases
- Empty search results: show "No products found" message
- Category with no products: show empty state
- Stock cannot be negative
- Handle very long product names (truncate with ellipsis)
- Handle special characters in search

## Acceptance Criteria

1. Category tree displays 3 levels of categories with expand/collapse
2. Clicking category filters product list correctly
3. Search filters products in real-time with debounce
4. All filter combinations work correctly
5. Table sorting works for all sortable columns
6. Inline stock edit: click to edit, Enter saves, Escape cancels
7. Validation prevents negative stock values
8. Batch selection works with visual feedback
9. Batch delete shows confirmation and removes items
10. Pagination maintains state and displays correct page info
11. All status badges display correct colors
12. Responsive layout works at all breakpoints
13. No console errors during operation
14. Smooth animations and transitions (150ms)
15. All interactive elements have hover/focus states
