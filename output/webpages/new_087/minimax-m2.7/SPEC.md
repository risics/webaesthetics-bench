# Color Palette Generator Specification

## Project Overview
- **Project Name**: ChromaCraft - Color Palette Generator
- **Type**: Single-page web tool
- **Core Functionality**: Interactive HSL-based color generation with harmonious scheme generation, multi-format export, and palette history
- **Target Users**: Designers, developers, and creative professionals

## UI/UX Specification

### Layout Structure
- **Header**: Logo + title, minimal height (60px)
- **Main Content**: Three-column layout on desktop
  - Left Panel (280px): HSL sliders + color preview
  - Center Panel (flexible): Generated palette display
  - Right Panel (300px): History + saved palettes
- **Footer**: Minimal, 40px
- **Responsive Breakpoint**: 1024px - stack to single column

### Visual Design

#### Color Palette
- **Background**: #0f0f0f (near black)
- **Surface**: #1a1a1a (dark gray panels)
- **Surface Elevated**: #252525 (cards, inputs)
- **Border**: #333333
- **Text Primary**: #f5f5f5
- **Text Secondary**: #888888
- **Accent**: #6366f1 (indigo)
- **Accent Hover**: #818cf8
- **Success**: #22c55e (for copy feedback)
- **Hue Slider Gradient**: rainbow gradient 0-360deg

#### Typography
- **Font Family**: "Instrument Sans", sans-serif (Google Fonts)
- **Headings**: 600 weight
- **Body**: 400 weight
- **Monospace** (for color codes): "JetBrains Mono", monospace

#### Spacing System
- **Base unit**: 8px
- **Panel padding**: 24px
- **Component gap**: 16px
- **Section gap**: 32px

#### Visual Effects
- **Border radius**: 12px (panels), 8px (buttons), 6px (inputs)
- **Box shadow**: 0 4px 24px rgba(0,0,0,0.4)
- **Transitions**: 200ms ease-out
- **Glass effect on preview**: backdrop-filter blur

### Components

#### HSL Sliders
- Hue: 0-360 with rainbow gradient track
- Saturation: 0-100% with dynamic gradient (gray to full saturation)
- Lightness: 0-100% with dynamic gradient (black to white via current hue)
- Custom styled range inputs with thumb styling
- Numeric input alongside each slider

#### Color Preview Card
- Large color swatch (200px height)
- Displays current HSL, HEX, RGB values
- Click-to-copy functionality on each format
- Copy feedback animation (checkmark flash)

#### Palette Display
- 5 color swatches in a row
- Each swatch shows: color, HEX code, name
- Hover: expand with more details
- Click: set as current color
- Drag to reorder (optional enhancement)

#### Harmony Generator
- Dropdown to select harmony type:
  - Complementary (2 colors)
  - Triadic (3 colors)
  - Analogous (5 colors)
  - Split-Complementary (3 colors)
  - Tetradic (4 colors)
  - Monochromatic (5 shades)
- "Generate" button with loading state
- Results populate palette automatically

#### Format Selector
- Toggle buttons: HEX | RGB | HSL | HSV
- Active format highlighted
- All swatches update to show selected format

#### History Panel
- Last 20 colors generated
- Click to restore
- Clear history button
- Visual mini-swatch for each

#### Saved Palettes
- Save current palette button
- Named palette cards
- Load / Delete options
- localStorage persistence
- Export as JSON option

## Functionality Specification

### Core Features

1. **HSL Color Generation**
   - Real-time color update as sliders move
   - Smooth gradient tracks for saturation/lightness
   - Input validation (clamp values to valid ranges)
   - Color preview updates instantly

2. **Multi-Format Copy**
   - HEX: #RRGGBB format
   - RGB: rgb(r, g, b) format
   - HSL: hsl(h, s%, l%) format
   - HSV: hsv(h, s%, v%) format
   - Click on any format to copy
   - Visual feedback on copy (toast notification)

3. **Harmony Generation**
   - Algorithms for 6 harmony types
   - Smooth color transitions
   - Auto-populate palette with generated colors

4. **Palette Management**
   - Save palette to localStorage
   - Name palettes (auto-generate or custom)
   - Load saved palettes
   - Delete saved palettes
   - Maximum 10 saved palettes

5. **History**
   - Auto-save last 20 unique colors
   - Persist across sessions
   - Click to restore any historical color

### User Interactions
- Slider drag: updates color in real-time
- Slider click: jumps to position
- Format toggle: switches display format
- Palette swatch click: sets as current color
- Copy click: copies to clipboard + feedback
- Save palette: stores to localStorage
- History item click: restores that color

### Edge Cases
- Invalid HSL input: clamp to valid range
- localStorage full: warn user, remove oldest
- Copy failure: show error toast
- Empty palette: show placeholder message

## Acceptance Criteria

1. Page loads without errors
2. HSL sliders work and update color preview in real-time
3. All 4 color formats display correctly
4. Clicking format copies to clipboard with feedback
5. All 6 harmony types generate correct colors
6. Palettes can be saved, loaded, and deleted
7. History tracks and restores colors
8. Data persists after page refresh
9. Responsive layout works at 1024px breakpoint
10. No console errors
