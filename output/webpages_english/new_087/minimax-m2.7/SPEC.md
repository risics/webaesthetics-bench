# Color Palette Generator & Color Scheme Tool

## Project Overview
- **Project name**: Chromatic — Color Palette Generator
- **Type**: Single-page web application (index.html)
- **Core functionality**: A color palette generator with HSL parameter adjustment, multi-format color copying, harmonious scheme generation, and palette saving with history
- **Target users**: Designers, developers, and anyone working with colors

## UI/UX Specification

### Layout Structure
- **Header**: 64px height, app title "Chromatic" with tagline
- **Main Content**: Full viewport minus header, split into:
  - Left Panel (320px fixed): HSL controls and scheme selector
  - Center Canvas (flexible): Generated color palette display
  - Right Panel (280px fixed): Saved palettes history
- **Sections**: Header, Controls Panel, Palette Canvas, History Sidebar
- **Responsive breakpoints**:
  - Desktop: >1200px (three-column layout)
  - Tablet: 768px-1200px (two-column, history in drawer)
  - Mobile: <768px (single column, stacked)

### Visual Design

#### Color Palette
- **Background**: `#0D0D0F` (near-black with slight blue)
- **Surface**: `#18181B` (zinc-900)
- **Surface Elevated**: `#27272A` (zinc-800)
- **Border**: `#3F3F46` (zinc-700)
- **Text Primary**: `#FAFAFA` (zinc-50)
- **Text Secondary**: `#A1A1AA` (zinc-400)
- **Accent**: `#8B5CF6` (violet-500)
- **Accent Hover**: `#A78BFA` (violet-400)
- **Success**: `#10B981` (emerald-500)

#### Typography
- **Font Family**: "Instrument Sans" from Google Fonts, fallback: system-ui, sans-serif
- **Title**: 28px, 700 weight, tracking -0.02em
- **Section Labels**: 11px, 600 weight, uppercase, tracking 0.1em, text-secondary
- **Body**: 14px, 400 weight
- **Mono/Values**: "JetBrains Mono" from Google Fonts, 13px for color values

#### Spacing System
- **Base unit**: 4px
- **Component padding**: 16px
- **Section gaps**: 24px
- **Panel padding**: 20px

#### Visual Effects
- **Border radius**: 12px for panels, 8px for buttons/inputs, 6px for small elements
- **Shadows**: None (flat design with borders)
- **Transitions**: 150ms ease-out for interactions
- **Color swatches**: Gradient overlay from white (10% opacity) to transparent for 3D effect

### Components

#### HSL Sliders Panel
- **Hue slider**: 0-360 range, rainbow gradient background
- **Saturation slider**: 0-100%, gray-to-vivid gradient
- **Lightness slider**: 0-100%, black-white gradient
- **Slider track**: 8px height, rounded, inset shadow
- **Slider thumb**: 20px circle, white with shadow, border on dark backgrounds

#### Color Swatch Card
- **Size**: 120px x 160px (2:3 ratio)
- **States**: Default, Hover (scale 1.02, shadow), Active (scale 0.98)
- **Content**: Color fill, hex code, format tabs (HEX, RGB, HSL, HSV)
- **Copy feedback**: Checkmark icon appears for 1.5s

#### Scheme Selector
- **Options**: Complementary, Analogous, Triadic, Split-Complementary, Tetradic, Square
- **Style**: Segmented control with icons
- **Selected state**: Accent background, white text

#### Format Tabs (per swatch)
- **Tabs**: HEX, RGB, HSL, HSV
- **Style**: Underline indicator, smooth slide transition
- **Active tab**: Accent color underline

#### Save Palette Button
- **Style**: Full-width, accent background, rounded
- **States**: Default, Hover (lighter), Active (darker), Disabled (opacity 0.5)

#### History Palette Card
- **Size**: Full width, 48px height
- **Content**: 5 color dots (12px each) + timestamp + restore button
- **Hover**: Elevated background

## Functionality Specification

### Core Features

#### 1. HSL Parameter Adjustment
- Three range sliders for Hue, Saturation, Lightness
- Real-time preview updates as sliders move
- Numeric input fields for precise values (with validation)
- Base color changes all five generated colors in scheme

#### 2. Color Scheme Generation
- **Complementary**: Base + 180° hue
- **Analogous**: Base + ±30° hues (3 colors)
- **Triadic**: Base + 120° + 240° (3 colors)
- **Split-Complementary**: Base + 150° + 210°
- **Tetradic**: Base + 90° + 180° + 270°
- **Square**: Base + 90° + 180° + 270° (same as tetradic visually)

#### 3. Multi-Format Color Values
- **HEX**: #RRGGBB format
- **RGB**: rgb(R, G, B) format
- **HSL**: hsl(H, S%, L%) format
- **HSV**: hsv(H, S%, V%) format
- One-click copy to clipboard with visual feedback

#### 4. Palette Saving & History
- Save current palette to localStorage
- Maximum 20 saved palettes (oldest deleted first)
- Each save includes: colors array, timestamp, scheme type
- History displayed in reverse chronological order
- Click to restore any saved palette
- Delete button on hover for individual palette removal

### User Interactions and Flows
1. Adjust HSL sliders → Palette updates in real-time
2. Click scheme type → Palette regenerates with new scheme
3. Click color swatch → Toggles format tabs
4. Click format value → Copies to clipboard, shows feedback
5. Click "Save Palette" → Palette stored in localStorage
6. Click history item → Restores that palette configuration
7. Click delete icon → Removes from history

### Data Handling
- **localStorage key**: `chromatic_palettes`
- **Data structure**: JSON array of palette objects
- **Palette object**: `{ id, colors: [], scheme, timestamp }`

### Edge Cases
- Invalid HSL values: Clamp to valid range
- localStorage full: Remove oldest palettes
- Empty history: Show placeholder message
- Copy failure: Show error toast

## Technical Implementation

### HTML Structure
- Single `index.html` file
- Inline `<style>` for all CSS
- Inline `<script>` for all JavaScript
- Google Fonts loaded via `<link>`
- No external JavaScript dependencies

### JavaScript Architecture
- Vanilla JS, no frameworks
- State object: `{ baseHue, saturation, lightness, scheme, colors, history }`
- Event-driven updates with DOM manipulation
- localStorage for persistence

### Color Calculation Functions
- HSL to RGB conversion
- RGB to HEX conversion
- RGB to HSV conversion
- Scheme generation algorithms

## Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with zinc/violet color scheme renders correctly
- [ ] Header with "Chromatic" title is visible
- [ ] Three-column layout on desktop (controls, canvas, history)
- [ ] HSL sliders show correct gradient backgrounds
- [ ] Color swatches display with proper sizing and spacing
- [ ] Format tabs switch smoothly between formats
- [ ] Copy feedback (checkmark) appears on click

### Functionality Checkpoints
- [ ] Sliders adjust HSL values in real-time
- [ ] Palette colors update when base color changes
- [ ] All 6 scheme types generate correct colors
- [ ] All 4 color formats display correctly (HEX, RGB, HSL, HSV)
- [ ] Copy to clipboard works for all formats
- [ ] Save palette stores to localStorage
- [ ] History shows saved palettes with timestamps
- [ ] Restore palette loads correct configuration
- [ ] Delete removes palette from history
- [ ] Page reload maintains history (localStorage)

### Browser Support
- Modern browsers (Chrome, Firefox, Safari, Edge)
- ES6+ JavaScript features
- CSS custom properties