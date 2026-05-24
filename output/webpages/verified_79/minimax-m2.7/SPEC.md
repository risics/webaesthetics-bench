# Pipe Puzzle Game - Specification

## Project Overview
- **Project Name**: Pipe Flow Puzzle
- **Type**: Interactive browser puzzle game (single HTML file)
- **Core Functionality**: A grid-based pipe puzzle where players rotate pipes to create a continuous flow path from source to destination
- **Target Users**: Casual puzzle game enthusiasts

## UI/UX Specification

### Layout Structure
- **Header**: Game title with decorative pipe icons, current score display
- **Main Area**:
  - Left: Game controls panel (speed, new game, share)
  - Center: 6x6 puzzle grid (main play area)
  - Right: Level info and flow indicator
- **Footer**: Minimal - game status messages

### Responsive Breakpoints
- Desktop (>1024px): Three-column layout
- Tablet (768-1024px): Stacked layout with grid centered
- Mobile (<768px): Full-width stacked, smaller grid cells

### Visual Design

**Color Palette**
- Background: `#0a0a0f` (deep space black)
- Grid background: `#12121a` (dark slate)
- Pipe inactive: `#3a3a4a` (muted steel)
- Pipe active/connected: `#00ff88` (neon green)
- Water flow: `#00d4ff` (electric cyan)
- Accent/highlight: `#ff6b35` (warm orange)
- Text primary: `#e8e8e8`
- Text secondary: `#888899`
- Panel backgrounds: `#1a1a24` with subtle border `#2a2a3a`

**Typography**
- Title: "Orbitron", 2.5rem, bold, letter-spacing 4px
- Score: "Share Tech Mono", 1.8rem
- Body: "Rajdhani", 1rem
- Fallback: monospace

**Spacing System**
- Base unit: 8px
- Panel padding: 24px
- Grid gap: 4px
- Border radius: 8px (panels), 4px (cells)

**Visual Effects**
- Pipe glow when connected: `box-shadow: 0 0 15px #00ff88`
- Water flow animation along connected pipes
- Rotation animation: 90deg with 0.2s ease-out
- Click ripple effect on cells
- Pulsing glow on source/destination cells
- Background: subtle animated grid pattern

### Components

**Puzzle Grid (6x6)**
- Cell size: 60px desktop, 50px tablet, 45px mobile
- Each cell contains a pipe segment
- Pipe types: straight (2 states), corner (4 states), T-junction (4 states), cross
- States: inactive, hovering, connected, flow-active
- Hover: slight scale up, brighter color
- Click: ripple effect + rotation animation

**Pipe Types Visual**
- Straight: horizontal or vertical line
- Corner: L-shaped bend
- T-junction: three-way connection
- Source: marked with pulsing indicator (right side)
- Destination: marked with pulsing indicator (left side)

**Control Panel**
- Speed toggle: 3 states (Slow/Normal/Fast) with visual speedometer icon
- New Game button: gradient background, hover glow
- Share button: icon + text, generates shareable result

**Score Display**
- Large numerical display with counting animation
- "+points" popup when score increases
- Combo multiplier display for chain reactions

**Flow Indicator**
- Shows water/energy flow progress
- Animated particles traveling through connected path

## Functionality Specification

### Core Features

**1. Puzzle Generation**
- 6x6 grid randomly filled with pipe pieces
- Guaranteed solvable path from source (col 0) to destination (col 5)
- Mix of pipe types with appropriate distribution

**2. Pipe Rotation**
- Click to rotate pipe 90 degrees clockwise
- Animation plays during rotation (0.2s)
- Sound feedback on rotation (optional, visual backup)

**3. Chain Propagation**
- When a pipe connects to source, flow propagates to all connected pipes
- Each newly connected pipe triggers score increase
- Chain reaction continues until no new connections
- Visual: water flow animates through connected path

**4. Scoring System**
- Base points: 10 per pipe connected to flow
- Chain bonus: 2x multiplier for each consecutive connection
- Level completion bonus: 100 points
- Move penalty: -1 point per rotation (optional mode)

**5. Speed Control**
- Slow: 800ms flow animation per pipe
- Normal: 400ms flow animation per pipe
- Fast: 150ms flow animation per pipe
- Instant: no animation, immediate result

**6. Share Feature**
- Generates shareable text/URL with:
  - Current level
  - Score
  - Moves used
  - Best score comparison
- Uses Web Share API if available, falls back to clipboard copy

**7. Level Progression**
- Level increases when puzzle solved
- Higher levels: larger grid (future), more complex patterns
- Current implementation: single 6x6 grid

### User Interactions
1. Click pipe cell → rotate clockwise 90°
2. Watch chain propagation → see flow connect/disconnect
3. View real-time score update with animation
4. Click speed button → cycle through speeds
5. Click new game → reset with fresh puzzle
6. Click share → copy results to clipboard

### Edge Cases
- Clicking during rotation animation: queue the rotation
- Multiple rapid clicks: debounce to prevent animation overlap
- All pipes already connected: show completion message
- No valid path possible: auto-shuffle or new game suggestion

## Acceptance Criteria

1. Grid renders with 36 pipe cells, each showing correct pipe type
2. Clicking any pipe rotates it 90° clockwise with smooth animation
3. Connected pipes from source glow green and show flow animation
4. Score updates in real-time with each connection change
5. Speed control changes flow animation duration visibly
6. Share button copies formatted text to clipboard
7. New Game generates a fresh, solvable puzzle
8. Game is playable on mobile devices (touch support)
9. No console errors during normal gameplay
10. Visual design matches specified color palette and typography
