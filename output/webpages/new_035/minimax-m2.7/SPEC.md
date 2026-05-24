# Data Analytics Dashboard - Device & Channel Distribution

## Project Overview
- **Project Name**: User Device & Channel Distribution Analytics
- **Type**: Single-page data visualization dashboard
- **Core Functionality**: Interactive charts and statistics displaying user device types, operating systems, traffic sources, and browser comparisons
- **Target Users**: Data analysts, marketing teams, product managers

## UI/UX Specification

### Layout Structure
- **Header**: Full-width navigation bar with logo and dashboard title
- **Main Content**: 2x2 grid of chart cards
- **Sidebar**: None (full-width layout)
- **Responsive Breakpoints**:
  - Desktop: 1200px+ (4 columns)
  - Tablet: 768px-1199px (2 columns)
  - Mobile: <768px (1 column)

### Visual Design

#### Color Palette
- **Background**: `#0a0e1a` (deep navy)
- **Card Background**: `#111827` (dark slate)
- **Card Border**: `#1f2937` (subtle gray)
- **Primary Accent**: `#00d4aa` (teal/mint)
- **Secondary Accent**: `#7c3aed` (purple)
- **Tertiary Accent**: `#f59e0b` (amber)
- **Quaternary Accent**: `#ef4444` (red)
- **Text Primary**: `#f9fafb` (off-white)
- **Text Secondary**: `#9ca3af` (muted gray)

#### Typography
- **Font Family**: 'Inter', system-ui, sans-serif
- **Heading (H1)**: 28px, 700 weight
- **Heading (H2)**: 18px, 600 weight
- **Body**: 14px, 400 weight
- **Small/Labels**: 12px, 500 weight

#### Spacing System
- **Card Padding**: 24px
- **Card Gap**: 20px
- **Section Margin**: 24px
- **Border Radius**: 12px (cards), 8px (buttons)

#### Visual Effects
- **Card Shadow**: `0 4px 24px rgba(0, 0, 0, 0.3)`
- **Hover Glow**: Subtle teal glow on chart hover
- **Gradient Overlays**: Semi-transparent gradients on chart backgrounds

### Components

#### 1. Header Bar
- Fixed position, height 64px
- Logo icon + "Analytics Dashboard" title
- Current date/time display
- Dark glass-morphism effect

#### 2. Stat Cards (4 total above charts)
- Icon + value + label format
- Animated counter on load
- Subtle hover lift effect
- States: default, hover (scale 1.02, enhanced shadow)

#### 3. Chart Cards
- Title with icon
- Chart container with proper aspect ratio
- Legend below chart
- States: default, loading (skeleton), hover (border glow)

#### 4. Charts (using Chart.js)
- **Device Type**: Doughnut chart
- **Operating System**: Horizontal bar chart
- **Traffic Source**: Pie chart with percentage labels
- **Browser Comparison**: Radar chart

## Functionality Specification

### Core Features

1. **Device Type Distribution**
   - Categories: Mobile, Desktop, Tablet, Other
   - Doughnut chart with center statistics
   - Interactive tooltips showing exact counts and percentages

2. **Operating System Distribution**
   - Categories: iOS, Android, Windows, macOS, Linux, Other
   - Horizontal bar chart
   - Color-coded by OS type (Apple=purple, Microsoft=blue, Linux=orange)

3. **Traffic Source Channel Analysis**
   - Channels: Direct, Organic Search, Paid Search, Social Media, Email, Referral
   - Pie chart with external labels
   - Click to highlight segment

4. **Browser Distribution Comparison**
   - Browsers: Chrome, Safari, Firefox, Edge, Samsung, Other
   - Radar chart showing relative market share
   - Multiple data points comparison

### User Interactions
- Chart hover: Display detailed tooltips
- Chart click: Highlight selected segment
- Window resize: Responsive chart resizing
- Page load: Staggered card animation entrance

### Data
- Static realistic sample data
- Data values chosen to be realistic (not random-looking)
- Total users: ~125,000 monthly active users

## Acceptance Criteria

1. ✅ Page loads without errors
2. ✅ All 4 charts render correctly with Chart.js
3. ✅ Header displays with proper styling
4. ✅ 4 stat cards show with animated values
5. ✅ Charts are responsive to window resize
6. ✅ Hover effects work on cards and charts
7. ✅ Color scheme matches specification
8. ✅ Typography is consistent
9. ✅ No external dependencies except CDN (Chart.js, Inter font)
10. ✅ Single self-contained HTML file
