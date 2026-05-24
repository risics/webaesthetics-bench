# Industrial Revolution Timeline - Specification

## Project Overview
- **Project Name**: Industrial Revolution Timeline
- **Type**: Single-page interactive web application (HTML/CSS/JS)
- **Core Functionality**: An educational timeline displaying six key events of the Industrial Revolution with SVG-based visualization and click-to-reveal detail panels
- **Target Users**: History students and educators

## UI/UX Specification

### Layout Structure
- **Header**: Full-width banner with title and subtitle, height 120px
- **Timeline Section**: Main content area with SVG timeline running horizontally, centered vertically
- **Detail Panel**: Fixed bottom panel (280px height) that slides up when event is selected
- **Footer**: Minimal footer with credits, height 60px

**Responsive Breakpoints**:
- Desktop: > 1024px (horizontal timeline)
- Tablet: 768px - 1024px (horizontal timeline, compressed)
- Mobile: < 768px (vertical timeline orientation)

### Visual Design

**Color Palette**:
- Background: `#0a0a0f` (deep charcoal black)
- Surface: `#141420` (dark purple-gray)
- Primary: `#e8d5b7` (aged parchment cream)
- Accent: `#c9a227` (brass/gold)
- Secondary Accent: `#8b4513` (rusty brown)
- Text Primary: `#f5f0e8` (warm white)
- Text Secondary: `#a09a8c` (muted tan)
- Timeline Track: `#2a2a35` (dark gray-purple)
- Event Node Active: `#c9a227` (gold)
- Event Node Hover: `#d4af37` (light gold)

**Typography**:
- Headings: 'Playfair Display', serif (Google Fonts)
  - H1: 48px, weight 700, letter-spacing 2px
  - H2: 28px, weight 600
- Body: 'Crimson Text', serif (Google Fonts)
  - Paragraph: 18px, weight 400, line-height 1.7
- Captions/Labels: 'Source Sans Pro', sans-serif
  - Year labels: 14px, weight 600
  - Descriptions: 16px, weight 400

**Spacing System**:
- Section padding: 60px horizontal, 40px vertical
- Timeline node spacing: 150px apart
- Card padding: 30px
- Element gaps: 20px standard

**Visual Effects**:
- Background: Subtle gear/cog pattern overlay at 3% opacity
- Timeline nodes: Subtle glow effect on hover (box-shadow: 0 0 20px rgba(201, 162, 39, 0.4))
- Detail panel: Slide-up animation 400ms ease-out
- Text: Subtle text-shadow for depth
- Decorative: Horizontal brass-colored lines as dividers

### Components

**Timeline Track (SVG)**:
- Horizontal line with gradient stroke (dark to light brown)
- Decorative end caps with gear-inspired design
- Year markers as small tick marks below the line

**Event Nodes**:
- Circular nodes (24px diameter) with brass border (3px)
- Inner fill: dark surface color, becomes gold on active
- Year label below node in Source Sans Pro
- Event title above node in Playfair Display

**Detail Panel**:
- Fixed position at bottom
- Background: surface color with top border (2px brass)
- Left section: Large year display and category tag
- Center section: Event title (H2) and full description
- Right section: Key facts as bullet list
- Close button: "×" in top-right corner

**Component States**:
- Default: Node with dark fill, white text
- Hover: Node border glows gold, slight scale(1.1)
- Active/Selected: Node filled with gold, connected by vertical line to panel
- Inactive: Slightly dimmed (opacity 0.6)

## Functionality Specification

### Core Features

**Six Historical Events** (in chronological order):

1. **The Steam Engine (1698)** - Thomas Savery patents the first steam engine
2. **Spinning Jenny (1764)** - James Hargreaves invents the multi-spindle spinning frame
3. **The Rocket (1829)** - George Stephenson builds the famous locomotive
4. **Telegraph (1837)** - Cooke and Wheatstone patent the electric telegraph
5. **Steel Production (1856)** - Henry Bessemer announces the Bessemer process
6. **Light Bulb (1879)** - Thomas Edison demonstrates practical incandescent lighting

**User Interactions**:
1. Page loads with all events visible on timeline
2. User hovers over event node → node glows, cursor changes to pointer
3. User clicks event node → detail panel slides up with full information
4. User clicks close button or clicks outside → panel slides down
5. Timeline remains interactive while panel is open (can select another event)

**Data Handling**:
- All event data stored in JavaScript array of objects
- Each event object contains: id, year, title, shortDescription, fullDescription, keyFacts array, category

**Edge Cases**:
- If panel is open and another event is clicked → panel content updates (no close/reopen animation)
- Window resize → timeline recalculates positioning
- Mobile vertical layout → nodes stack vertically with connecting vertical line

## Acceptance Criteria

1. ✅ Page loads without errors and displays timeline immediately
2. ✅ All six events visible with correct years and titles
3. ✅ SVG renders properly at standard desktop resolution (1920×1080)
4. ✅ Clicking any event node displays corresponding detail panel
5. ✅ Detail panel shows correct year, title, description, and key facts
6. ✅ Close button dismisses the detail panel
7. ✅ Hover effects work on all event nodes
8. ✅ No console errors (warnings acceptable)
9. ✅ Responsive layout adapts to tablet/mobile breakpoints
10. ✅ Typography renders correctly (Google Fonts loaded)
