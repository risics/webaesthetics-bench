# Pipe Puzzle Game - Specification

## Project Overview
- **Project Name**: Pipe Flow Puzzle
- **Type**: Browser-based puzzle game (single HTML file)
- **Core Functionality**: A grid-based pipe connection puzzle where players rotate pipe pieces to create a continuous flow path from source to drain
- **Target Users**: Casual puzzle game players

## UI/UX Specification

### Layout Structure

**Page Sections**
- Header: Game title with industrial/mechanical styling
- Main Game Area: Centered puzzle board grid
- Control Panel: Below the board - score display, speed toggle, share button
- Footer: Minimal - instructions hint

**Grid Layout**
- 6x6 pipe grid (default, resizable)
- Each cell: 70px x 70px
- Grid gap: 2px (subtle separator between pipes)
- Board centered with generous padding

**Responsive Breakpoints**
- Desktop (>768px): Full-size grid, controls on sides
- Tablet (481-768px): Slightly smaller cells (60px)
- Mobile (<480px): Compact cells (50px), stacked controls

### Visual Design

**Color Palette**
- Background: `#0a0e14` (deep industrial dark)
- Board background: `#141a22` (slightly lighter panel)
- Pipe body: `#3d5a73` (steel blue-gray)
- Pipe highlight/active: `#4a90b8` (bright steel blue)
- Flow water: `#00d4ff` (cyan glow)
- Flow glow: `#00d4ff40` (cyan with transparency)
- Source indicator: `#ff6b35` (orange heat)
- Drain indicator: `#7b68ee` (purple接纳)
- Correct path: `#00ff88` (success green)
- UI accent: `#f7b32b` (brass/gold)
- Text primary: `#e8e8e8`
- Text secondary: `#8899a6`

**Typography**
- Primary font: `'Orbitron', monospace` (futuristic/industrial)
- Fallback: `'Courier New', monospace`
- Title: 2.5rem, bold, letter-spacing 4px
- Score/Controls: 1rem, uppercase
- Instructions: 0.85rem

**Spacing System**
- Section padding: 30px
- Component gaps: 20px
- Grid cell gap: 2px
- Button padding: 12px 24px

**Visual Effects**
- Pipe pieces: 3D beveled appearance with gradients
- Rotation animation: 90deg turn with cubic-bezier ease
- Flow animation: Pulsing glow effect along connected path
- Board: Subtle inner shadow, slight metallic sheen
- Buttons: Hover glow, active press effect
- Chain reaction: Ripple effect from source outward

### Components

**Pipe Pieces**
Types:
1. Straight (horizontal/vertical) - 2 openings
2. Elbow/Corner (90deg bend) - 2 openings
3. T-junction - 3 openings
4. Cross (4-way) - 4 openings
5. Source piece (orange, starts flow) - 1 opening
6. Drain piece (purple, ends flow) - 1 opening

Piece States:
- Default: Steel blue, inactive
- Hover: Lighter highlight, cursor pointer
- Rotating: Smooth 90deg animation (150-500ms based on speed)
- Flowing: Cyan glow, animated pulse
- Connected (valid path): Green tint overlay

**Score Display**
- Large numeric display with label
- Animated count-up on score changes
- Pulse effect on milestone (every 100 points)

**Speed Toggle**
- Three-state button: Slow / Normal / Fast
- Visual indicator of current speed
- Affects rotation animation duration

**Share Button**
- Styled industrial button
- Click generates shareable result
- Shows modal/toast with result text

**New Game Button**
- Resets board with new random configuration
- Confirmation if game in progress

## Functionality Specification

### Core Features

**Pipe Board Generation**
- Generate random valid puzzle (at least one solution exists)
- Source fixed on left edge, drain on right edge
- Ensure puzzle is solvable
- Random pipe type distribution weighted for playability

**Click-to-Rotate**
- Click any pipe piece to rotate 90° clockwise
- Visual rotation animation
- Cannot rotate source/drain pieces
- Click triggers chain check after rotation

**Chain Propagation**
- After each move, check if flow path exists from source to drain
- If valid path found: animate flow from source to drain
- Award points for each newly connected pipe
- Chain multiplier: connecting more pipes = higher multiplier
- Visual feedback: connected pipes glow and pulse

**Scoring System**
- Base points per pipe in valid path: 10 points
- Chain bonus: +5 points per additional pipe beyond minimum
- Speed bonus: remaining time multiplied by difficulty
- Display current score and best score (localStorage)

**Animation Speed Toggle**
- Slow: 500ms rotation duration
- Normal: 250ms rotation duration
- Fast: 100ms rotation duration
- Persisted in localStorage

**Share Functionality**
- Generates text summary of game result
- Format: "Pipe Puzzle: Score X | Grid completed in Y moves | Time: Z"
- Uses Web Share API if available, falls back to clipboard copy
- Shows toast notification on share success

### User Interactions

1. **Click pipe** → Rotate 90° clockwise + check chain
2. **Chain found** → Flow animation + score update
3. **Click speed toggle** → Cycle through speeds
4. **Click share** → Generate and share/save result
5. **Click new game** → Reset with fresh puzzle

### Edge Cases
- Clicking during rotation animation: Queue the rotation
- No valid path possible: Continue playing (player may still find solution)
- Rapid clicking: Debounce to prevent animation glitches
- Browser without localStorage: Score still works, just not persisted

## Acceptance Criteria

1. ✓ 6x6 grid displays with distinct pipe pieces
2. ✓ Clicking a pipe rotates it 90° clockwise with animation
3. ✓ Chain propagation triggers when valid source-drain path exists
4. ✓ Score updates in real-time with visual feedback
5. ✓ Speed toggle cycles through 3 speeds and persists
6. ✓ Share button produces shareable text via Web Share or clipboard
7. ✓ New Game button resets board with new random puzzle
8. ✓ All animations are smooth (no jank)
9. ✓ Game is visually polished with industrial/steampunk aesthetic
10. ✓ Responsive layout works on desktop, tablet, and mobile