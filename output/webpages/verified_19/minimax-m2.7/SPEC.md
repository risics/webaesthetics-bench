# Industrial Revolution Timeline - Specification

## Project Overview
- **Project Name**: Industrial Revolution Timeline
- **Type**: Interactive educational web page
- **Core Functionality**: SVG-based timeline with 6 historical events, click-to-reveal details
- **Target Users**: History students and educators

## UI/UX Specification

### Layout Structure
- **Header**: Full-width banner with title and subtitle
- **Main Content**: SVG timeline centered horizontally
- **Detail Panel**: Overlay/modal for event details
- **Footer**: Minimal attribution text

### Responsive Breakpoints
- Desktop: > 1024px (full timeline horizontal)
- Tablet: 768px - 1024px (scaled timeline)
- Mobile: < 768px (vertical timeline orientation)

### Visual Design

#### Color Palette
- **Background**: `#0a0a0f` (deep charcoal black)
- **Timeline Track**: `#2a2a35` (dark slate)
- **Timeline Glow**: `#ff6b35` (industrial orange)
- **Event Markers**: `#ff6b35` (orange) with `#ffd700` (gold) pulse
- **Primary Text**: `#e8e6e3` (warm white)
- **Secondary Text**: `#8a8a8a` (muted gray)
- **Accent**: `#c9a227` (antique gold)
- **Detail Panel BG**: `#1a1a24` (dark panel)
- **Detail Panel Border**: `#ff6b35` (orange accent)

#### Typography
- **Title Font**: "Playfair Display", serif (Google Fonts)
- **Body Font**: "Source Sans Pro", sans-serif (Google Fonts)
- **Title Size**: 3rem
- **Subtitle Size**: 1.2rem
- **Event Label Size**: 0.9rem
- **Detail Title**: 1.8rem
- **Detail Body**: 1rem

#### Spacing
- Section padding: 60px vertical
- Timeline height: 200px
- Event marker size: 16px diameter
- Detail panel max-width: 500px

#### Visual Effects
- Timeline: subtle glow effect using SVG filters
- Event markers: pulsing animation (scale 1.0 → 1.2)
- Hover: marker scale up, glow intensify
- Detail panel: fade-in slide-up animation
- Background: subtle particle/star effect using CSS

### Components

#### Timeline Component
- Horizontal SVG line with gradient stroke
- Glowing effect using SVG feGaussianBlur filter
- Year markers at regular intervals
- 6 event markers positioned along timeline

#### Event Marker Component
- Circle marker with animated pulse ring
- Year label below marker
- Event title above marker (rotated -45° on desktop)
- States: default, hover (enlarged + brighter glow), active (highlighted)

#### Detail Panel Component
- Modal overlay with backdrop blur
- Close button (X) top-right
- Event image/icon area
- Event title
- Date badge
- Description text
- "Learn More" button (optional)

## Functionality Specification

### Six Historical Events

1. **Steam Engine Invention** (1712)
   - Thomas Newcomen's atmospheric engine
   - First practical steam engine for pumping water

2. **Spinning Jenny Patent** (1764)
   - James Hargreaves' multi-spindle spinning frame
   - Revolutionized textile manufacturing

3. **First Steam Locomotive** (1804)
   - Richard Trevithick's railway locomotive
   - Beginning of railway age

4. **Factory Act** (1833)
   - First effective British factory legislation
   - Limited child labor, established inspectors

5. **Telegraph Invention** (1837)
   - William Cooke and Charles Wheatstone
   - Revolution in communications

6. **First Telephone** (1876)
   - Alexander Graham Bell's patent
   - Dawn of telecommunications era

### User Interactions
- Click event marker → Open detail panel with event info
- Click close/overlay → Close detail panel
- Hover event marker → Visual feedback (scale, glow)
- Keyboard: Escape to close panel

### Data Handling
- Events stored in JavaScript array
- Dynamic rendering of SVG markers
- No external API calls

## Acceptance Criteria

1. ✓ Page loads without errors
2. ✓ SVG timeline renders correctly with glow effect
3. ✓ All 6 events displayed as clickable markers
4. ✓ Clicking marker opens detail panel with correct event data
5. ✓ Panel closes when clicking X or outside
6. ✓ Hover effects work on markers
7. ✓ Responsive layout works on mobile/tablet
8. ✓ No console errors
9. ✓ Smooth animations throughout
