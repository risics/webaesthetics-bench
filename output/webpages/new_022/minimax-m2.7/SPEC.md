# Sales Analysis Dashboard - Revenue Trend

## Project Overview
- **Project Name**: Revenue Trend Dashboard
- **Type**: Single-page web application (HTML/CSS/JS)
- **Core Functionality**: Interactive sales analytics dashboard showing revenue trends, growth rates, and detailed monthly data with export capabilities
- **Target Users**: Business analysts, sales managers, executives

## UI/UX Specification

### Layout Structure
- **Header**: Dashboard title with date/time, minimal height (60px)
- **Main Content Area**: Three-section vertical layout
  1. Revenue Trend Line Chart (primary, ~40% height)
  2. Year-over-Year Growth Bar Chart (~30% height)
  3. Monthly Data Table with export button (~30% height)
- **Sidebar**: None (full-width responsive layout)
- **Grid System**: CSS Grid for main sections

### Responsive Breakpoints
- Desktop: > 1200px (full 3-column chart layout)
- Tablet: 768px - 1200px (stacked layout)
- Mobile: < 768px (single column, charts scale down)

### Visual Design

#### Color Palette
- **Background**: `#0a0a0f` (deep navy black)
- **Card Background**: `#13131a` (dark slate)
- **Card Border**: `#1e1e2e` (muted purple-gray)
- **Primary Text**: `#e4e4e7` (zinc-200)
- **Secondary Text**: `#71717a` (zinc-500)
- **Accent Cyan**: `#06b6d4` (for 2024 data)
- **Accent Amber**: `#f59e0b` (for 2023 data)
- **Accent Violet**: `#8b5cf6` (for 2022 data)
- **Positive Growth**: `#22c55e` (green-500)
- **Negative Growth**: `#ef4444` (red-500)
- **Table Header**: `#1a1a24` with bottom border `#2a2a3a`

#### Typography
- **Font Family**: `'JetBrains Mono', 'Fira Code', monospace` for numbers/data; `'Inter', -apple-system, sans-serif` for text
- **Title**: 28px, weight 700, letter-spacing -0.5px
- **Section Headers**: 14px, weight 600, uppercase, letter-spacing 1px
- **Body Text**: 13px, weight 400
- **Table Data**: 13px, monospace for numbers

#### Spacing System
- **Page Padding**: 24px (desktop), 16px (mobile)
- **Card Padding**: 20px
- **Card Gap**: 16px
- **Section Gap**: 24px
- **Border Radius**: 8px for cards, 4px for buttons

#### Visual Effects
- **Card Shadow**: `0 4px 24px rgba(0,0,0,0.4)`
- **Hover on cards**: subtle border glow `0 0 0 1px rgba(139,92,246,0.3)`
- **Chart animations**: 800ms ease-out on load
- **Transitions**: 200ms ease for all interactive elements

### Components

#### 1. Revenue Trend Line Chart
- **Type**: Multi-line chart with 3 series (2022, 2023, 2024)
- **X-Axis**: Months (Jan-Dec)
- **Y-Axis**: Revenue in ¥ millions (¥M)
- **Data Points**: Circular markers, 6px diameter
- **Hover Effect**: Tooltip showing exact value + date
- **Legend**: Positioned top-right, horizontal layout
- **Grid Lines**: Subtle horizontal lines only, `#1e1e2e`

#### 2. YoY Growth Rate Bar Chart
- **Type**: Grouped vertical bar chart
- **X-Axis**: Months (Jan-Dec)
- **Y-Axis**: Growth percentage (-20% to 40%)
- **Colors**: Gradient bars - green for positive, red for negative
- **Hover Effect**: Tooltip with exact percentage
- **Baseline**: Y=0 line highlighted

#### 3. Monthly Data Table
- **Columns**: Month, 2022 Revenue, 2023 Revenue, 2024 Revenue, YoY 2023, YoY 2024
- **Styling**: Alternating row backgrounds (`#13131a` / `#16161f`)
- **Hover**: Row highlight with left border accent
- **Export Button**: Top-right of table section

#### 4. Export Button
- **Default State**: Dark background (`#1e1e2e`), white text
- **Hover State**: Violet glow (`#8b5cf6`), slight scale (1.02)
- **Icon**: Download icon (Unicode/emoji or SVG)
- **Action**: Exports table data as CSV

### Animations
- **Page Load**: Cards fade in sequentially (100ms stagger)
- **Charts**: Draw animation on load
- **Hover States**: 200ms transition

## Functionality Specification

### Core Features

#### 1. Multi-Year Revenue Comparison Chart
- Display 3 years of monthly revenue data (2022-2024)
- Interactive tooltips on hover
- Responsive scaling
- Legend toggle (click to show/hide series)

#### 2. Year-over-Year Growth Chart
- Calculate and display YoY growth percentages
- Grouped bars for each month
- Color-coded by positive/negative growth
- Reference line at 0%

#### 3. Data Table
- Show all monthly metrics
- Format numbers with ¥ prefix and commas
- Show percentage changes with +/- indicators and color coding
- Total row at bottom

#### 4. Data Export
- Export visible table data to CSV
- Filename: `revenue_data_YYYYMMDD.csv`
- Include all columns and formatted values

### Data Structure
```javascript
const salesData = {
  2022: [2.1, 2.3, 2.8, 3.1, 3.5, 4.2, 3.8, 4.1, 3.9, 4.5, 5.2, 6.8],
  2023: [2.5, 2.7, 3.2, 3.6, 4.1, 4.8, 4.4, 4.7, 4.3, 5.1, 5.9, 7.5],
  2024: [3.2, 3.5, 4.1, 4.4, 5.0, 5.8, 5.2, 5.6, 5.1, 5.8, 6.5, 8.2]
};
// Monthly revenue in ¥M for demonstration
```

### Edge Cases
- Handle missing/null data gracefully
- Format large numbers with appropriate suffixes
- Ensure chart responsiveness on window resize

## Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme renders correctly with specified colors
- [ ] All three charts display properly with data
- [ ] Table has proper column alignment and formatting
- [ ] Export button is visible and styled correctly
- [ ] Responsive layout works at all breakpoints

### Functional Checkpoints
- [ ] Line chart shows 3 series with distinct colors
- [ ] Bar chart shows growth rates correctly calculated
- [ ] Table displays all 12 months + totals row
- [ ] Export generates valid CSV file with correct data
- [ ] All hover states and transitions work smoothly
- [ ] Charts animate on initial load

### Performance
- [ ] Page loads within 2 seconds
- [ ] No console errors
- [ ] Charts render without flickering
