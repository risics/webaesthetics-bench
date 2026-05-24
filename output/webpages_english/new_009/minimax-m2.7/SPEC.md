# Inventory Management System - Product List Page

## Project Overview
- **Project name**: Inventory Product List
- **Type**: Single-page web application (vanilla HTML/CSS/JS)
- **Core functionality**: A comprehensive product inventory management interface with category filtering, search, inline editing, batch operations, and pagination
- **Target users**: Warehouse managers, inventory clerks, business owners

## UI/UX Specification

### Layout Structure
- **Header**: Fixed top bar with logo, search bar, and user info
- **Sidebar**: Left sidebar (280px) with category tree navigation
- **Main Content**: Right area containing:
  - Filter bar (search inputs and action buttons)
  - Product data table with inline editing
  - Pagination controls

### Responsive Breakpoints
- Desktop: > 1200px (full sidebar + main content)
- Tablet: 768px - 1200px (collapsible sidebar)
- Mobile: < 768px (hidden sidebar, hamburger menu)

### Visual Design

#### Color Palette
- **Primary**: `#2563eb` (Royal Blue)
- **Primary Dark**: `#1d4ed8`
- **Primary Light**: `#3b82f6`
- **Secondary**: `#64748b` (Slate)
- **Accent**: `#10b981` (Emerald Green)
- **Warning**: `#f59e0b` (Amber)
- **Danger**: `#ef4444` (Red)
- **Background**: `#f8fafc` (Light slate)
- **Surface**: `#ffffff` (White)
- **Text Primary**: `#1e293b`
- **Text Secondary**: `#64748b`
- **Border**: `#e2e8f0`

#### Typography
- **Font Family**: `'Inter', -apple-system, BlinkMacSystemFont, sans-serif`
- **Heading 1**: 24px, weight 700
- **Heading 2**: 18px, weight 600
- **Body**: 14px, weight 400
- **Small**: 12px, weight 400
- **Monospace** (for numbers): `'JetBrains Mono', monospace`

#### Spacing System
- Base unit: 4px
- XS: 4px
- SM: 8px
- MD: 16px
- LG: 24px
- XL: 32px
- 2XL: 48px

#### Visual Effects
- **Card shadow**: `0 1px 3px rgba(0,0,0,0.1), 0 1px 2px rgba(0,0,0,0.06)`
- **Elevated shadow**: `0 10px 15px rgba(0,0,0,0.1), 0 4px 6px rgba(0,0,0,0.05)`
- **Border radius**: 6px (small), 8px (medium), 12px (large)
- **Transitions**: 150ms ease-in-out for all interactive elements

### Components

#### 1. Header Bar
- Height: 64px
- Background: `#ffffff` with bottom border
- Logo on left, global search center, user avatar right
- Search input with icon, 400px max width

#### 2. Sidebar - Category Tree
- Width: 280px
- Background: `#ffffff`
- Category items with expand/collapse arrows
- Nested indentation: 20px per level
- Hover state: background `#f1f5f9`
- Selected state: background `#eff6ff`, left border 3px primary
- Badge showing product count per category
- "All Products" root option

#### 3. Filter Bar
- Background: `#f8fafc`
- Padding: 16px
- Border-radius: 8px
- Filter inputs in a row:
  - Product name input (text)
  - SKU input (text)
  - Category dropdown
  - Status dropdown (In Stock/Low Stock/Out of Stock)
  - Price range (min-max)
- Action buttons on right side:
  - Search button (primary)
  - Reset button (secondary outline)
  - "+ Add Product" button (primary accent)

#### 4. Product Table
- Header row: sticky, background `#f8fafc`, font-weight 600
- Columns:
  - Checkbox (40px)
  - Product Name (min 200px)
  - SKU (120px, monospace)
  - Category (120px)
  - Price (100px, right-aligned, monospace)
  - Stock (100px, right-aligned, editable)
  - Status (100px)
  - Actions (80px)
- Row height: 52px
- Alternating row colors: white / `#fafbfc`
- Hover state: background `#f1f5f9`
- Inline edit: click on stock to edit, show input field
- Status badges:
  - In Stock: green background `#dcfce7`, text `#166534`
  - Low Stock: amber background `#fef3c7`, text `#92400e`
  - Out of Stock: red background `#fee2e2`, text `#991b1b`

#### 5. Batch Operations Bar
- Appears when items are selected
- Background: primary color
- Shows count of selected items
- Buttons: Delete Selected, Export Selected, Change Category

#### 6. Pagination
- Background: white
- Shows: "Showing X-Y of Z products"
- Page buttons: Previous, numbered pages (max 5 visible), Next
- Items per page dropdown: 10, 20, 50, 100

## Functionality Specification

### Core Features

#### 1. Category Tree Filtering
- Hierarchical category display (up to 3 levels deep)
- Click category to filter products
- Show product count per category
- Expand/collapse nodes
- "All Products" shows everything

#### 2. Multi-Condition Search
- Text search on product name (partial match)
- SKU exact/partial match
- Category filter (dropdown)
- Status filter (dropdown)
- Price range filter (min and max)
- All filters combine with AND logic
- Reset clears all filters

#### 3. Product Table Display
- Sortable columns (click header to sort)
- Columns: checkbox, name, SKU, category, price, stock, status, actions
- Status is auto-calculated based on stock:
  - stock > 10: "In Stock"
  - stock 1-10: "Low Stock"
  - stock = 0: "Out of Stock"

#### 4. Inline Inventory Editing
- Click on stock value to enter edit mode
- Input field replaces number
- Enter to save, Escape to cancel
- Validates: must be non-negative integer
- Shows confirmation feedback

#### 5. Batch Operations
- Checkbox selection for multiple products
- "Select all" checkbox in header
- Batch delete with confirmation
- Batch export (download as JSON)
- Selected count display

#### 6. Pagination
- Configurable items per page: 10, 20, 50, 100
- Page navigation with numbered buttons
- Smooth transition between pages
- Maintains filter/sort state

### User Interactions
- Click category in tree → filters product list
- Type in search inputs + click Search → applies filters
- Click column header → sorts by that column
- Click stock value → inline edit mode
- Check checkbox → selects product for batch ops
- Click page number → navigates to page

### Data Handling
- Sample data: 50+ products across multiple categories
- Client-side filtering and sorting
- Local state management
- No backend (demo data)

### Edge Cases
- No products match filter → show "No products found" message
- All stock at 0 → show all as "Out of Stock"
- Page has no items after filter → adjust to valid page
- Invalid stock input → revert to original, show error

## Acceptance Criteria

1. ✓ Category tree displays with expand/collapse functionality
2. ✓ Clicking category filters product table
3. ✓ All filter inputs work and combine correctly
4. ✓ Product table shows all required columns
5. ✓ Sorting works on all columns
6. ✓ Clicking stock value enables inline editing
7. ✓ Inline edit validates input and updates correctly
8. ✓ Batch selection via checkboxes works
9. ✓ Batch delete removes selected items with confirmation
10. ✓ Batch export downloads JSON file
11. ✓ Pagination shows correct page range
12. ✓ Changing items per page updates display
13. ✓ Responsive layout works at all breakpoints
14. ✓ No console errors on any interaction