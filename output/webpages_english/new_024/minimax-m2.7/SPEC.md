# Sales Ranking Dashboard - Specification

## 1. Project Overview

- **Project Name**: Sales Ranking Dashboard
- **Type**: Single-page web dashboard (index.html)
- **Core Functionality**: A comprehensive sales analytics dashboard displaying top 15 products by revenue with filtering, sorting, pagination, and export capabilities
- **Target Users**: Sales managers, product analysts, and business stakeholders

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────────────┐
│  HEADER: Logo + Title + Export Button                            │
├─────────────────────────────────────────────────────────────────┤
│  FILTER BAR: Category | Region | Date Range | Search            │
├─────────────────────────────────────────────────────────────────┤
│  LEADERBOARD: Top 3 Cards (Gold/Silver/Bronze styling)           │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐                          │
│  │   🥇    │  │   🥈    │  │   🥉    │                          │
│  │ Product │  │ Product │  │ Product │                          │
│  │  Stats  │  │  Stats  │  │  Stats  │                          │
│  └─────────┘  └─────────┘  └─────────┘                          │
├─────────────────────────────────────────────────────────────────┤
│  DATA TABLE: Sortable columns + Pagination                       │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ Rank │ Product │ Category │ Region │ Revenue │ Units │ Share ││
│  │──────│─────────│──────────│────────│─────────│───────│───────││
│  │  ... │   ...   │    ...   │  ...   │   ...   │  ...  │  ...  ││
│  └─────────────────────────────────────────────────────────────┘│
│  [Previous] [1] [2] [3] ... [Next]                              │
├─────────────────────────────────────────────────────────────────┤
│  FOOTER: Last updated timestamp + Legend                        │
└─────────────────────────────────────────────────────────────────┘
```

### Responsive Breakpoints
- **Desktop**: >= 1200px (3-column leaderboard, full table)
- **Tablet**: 768px - 1199px (3-column leaderboard, horizontal scroll table)
- **Mobile**: < 768px (1-column leaderboard, card-style table)

### Visual Design

#### Color Palette
- **Primary**: `#1a1a2e` (Deep navy - headers, primary text)
- **Secondary**: `#16213e` (Dark blue - sidebar, secondary elements)
- **Accent Gold**: `#f4d03f` (Top 1 product)
- **Accent Silver**: `#b8b8b8` (Top 2 product)
- **Accent Bronze**: `#cd7f32` (Top 3 product)
- **Accent Blue**: `#3498db` (Interactive elements, links)
- **Accent Green**: `#27ae60` (Positive values, growth indicators)
- **Accent Red**: `#e74c3c` (Negative values, alerts)
- **Background**: `#0f0f1a` (Dark mode background)
- **Surface**: `#1f1f35` (Card backgrounds)
- **Surface Light**: `#2a2a45` (Hover states, elevated surfaces)
- **Text Primary**: `#ffffff`
- **Text Secondary**: `#a0a0b0`
- **Border**: `#3a3a55`

#### Typography
- **Font Family**: 'Inter', sans-serif (Google Fonts)
- **Headings**:
  - H1: 32px, 700 weight
  - H2: 24px, 600 weight
  - H3: 18px, 600 weight
- **Body**: 14px, 400 weight
- **Small**: 12px, 400 weight
- **Numbers/Data**: 'JetBrains Mono', monospace

#### Spacing System
- Base unit: 8px
- XS: 4px, S: 8px, M: 16px, L: 24px, XL: 32px, XXL: 48px

#### Visual Effects
- Card shadows: `0 4px 20px rgba(0, 0, 0, 0.3)`
- Hover lift: `transform: translateY(-4px)` with shadow increase
- Border radius: 12px (cards), 8px (buttons), 4px (inputs)
- Transitions: 0.3s ease for all interactions
- Glass morphism on header: `backdrop-filter: blur(10px)`

### Components

#### Header
- Fixed position with blur backdrop
- Logo icon (chart/bars icon using CSS)
- Dashboard title
- Export button (accent blue, icon + text)

#### Filter Bar
- **Category Dropdown**: All Categories, Electronics, Clothing, Home & Garden, Sports, Toys
- **Region Dropdown**: All Regions, North America, Europe, Asia Pacific, Latin America, Middle East
- **Date Range**: Preset options (Last 7 days, Last 30 days, Last Quarter, Last Year, All Time)
- **Search Input**: With search icon, placeholder "Search products..."
- **Apply/Reset Buttons**

#### Leaderboard Cards (Top 3)
- Rank badge with trophy icon
- Product name (truncate with tooltip)
- Category tag
- Revenue (large, prominent)
- Growth percentage with arrow indicator
- Units sold
- Market share percentage

#### Data Table
- **Columns**: Rank, Product Name, Category, Region, Revenue, Units Sold, Growth, Market Share
- **Sortable Headers**: Click to sort (asc/desc), arrow indicator
- **Row Hover**: Highlight with subtle glow
- **Pagination**: 10 items per page, page numbers, prev/next buttons

#### Footer
- Last updated timestamp
- Data refresh indicator
- Legend for icons/indicators

## 3. Functionality Specification

### Core Features

#### 1. Leaderboard Display
- Show top 15 products ranked by sales revenue
- Top 3 displayed in special hero cards with ranking medals
- Remaining 4-15 in compact table rows

#### 2. Multi-Dimensional Filtering
- **Category Filter**: Multi-select dropdown
- **Region Filter**: Multi-select dropdown
- **Date Range**: Preset date period selector
- **Search**: Real-time fuzzy search on product names
- Filters combine with AND logic
- Instant update on filter change

#### 3. Data Table
- Sortable by any column (click header)
- Default sort: Revenue descending
- Visual sort indicator (▲/▼)
- Zebra striping for rows
- Market share shown as mini progress bar

#### 4. Pagination
- 10 items per page
- Page number buttons (max 5 visible with ellipsis)
- Previous/Next buttons
- Current page indicator
- Jump to page functionality

#### 5. Export Functionality
- Export visible data to CSV
- Export current filtered view
- Filename includes timestamp

### User Interactions
- Filter changes trigger immediate data refresh
- Sort click cycles: none → asc → desc → none
- Pagination buttons show hover state
- Search debounced (300ms delay)
- Export shows brief success notification

### Data Handling
- 50 mock products with realistic data
- Generate random but plausible sales figures
- Calculate derived fields (growth, market share) dynamically
- No localStorage persistence (session only)

### Edge Cases
- Empty filter results: Show "No products match filters" message
- Long product names: Truncate with ellipsis, full name in tooltip
- Zero revenue products: Display $0 with N/A for growth
- Search with no results: Clear message + reset link

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme applied consistently
- [ ] Top 3 products displayed in medal-styled cards
- [ ] Filter bar clearly visible with all controls
- [ ] Table headers show sort indicators
- [ ] Pagination shows correct page count
- [ ] Export button styled and positioned correctly

### Functional Checkpoints
- [ ] All filters update the data immediately
- [ ] Search finds products by partial name match
- [ ] Table sorting works on all columns
- [ ] Pagination navigates correctly between pages
- [ ] Export downloads a valid CSV file
- [ ] Responsive layout adapts to screen sizes
- [ ] No console errors on any interaction

### Data Integrity
- [ ] Revenue values properly formatted with $ and commas
- [ ] Percentages show correct decimal places
- [ ] Growth indicators show correct colors (green up, red down)
- [ ] Market share percentages sum to ~100%