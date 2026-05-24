# 2048 Game Specification

## 1. Project Overview

- **Project name**: 2048
- **Type**: Browser-based puzzle game (single HTML file)
- **Core functionality**: Classic 2048 sliding tile puzzle game with keyboard and touch controls
- **Target users**: Casual puzzle game players

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────┐
│           HEADER                │
│   Logo    Score | Best Score    │
├─────────────────────────────────┤
│                                 │
│         4×4 GAME GRID           │
│                                 │
│                                 │
├─────────────────────────────────┤
│       NEW GAME BUTTON           │
│      GAME INSTRUCTIONS          │
└─────────────────────────────────┘
```

- **Header**: Fixed top bar with logo, current score, and best score
- **Game Area**: Centered 4×4 grid, square tiles
- **Footer**: New game button and instructions

### Responsive Breakpoints

- **Mobile** (< 480px): Grid 280px, tiles 60px, gap 8px
- **Tablet** (480px - 768px): Grid 360px, tiles 80px, gap 10px
- **Desktop** (> 768px): Grid 420px, tiles 95px, gap 12px

### Visual Design

**Color Palette**
- Background: `#faf8ef` (warm cream)
- Game board: `#bbada0` (warm brown)
- Empty cell: `#cdc1b4` (light taupe)
- Text dark: `#776e65` (brown-gray)
- Text light: `#f9f6f2` (off-white)

**Tile Colors by Value**
- 2: `#eee4da`
- 4: `#ede0c8`
- 8: `#f2b179` (text light)
- 16: `#f59563` (text light)
- 32: `#f67c5f` (text light)
- 64: `#f65e3b` (text light)
- 128: `#edcf72` (text light)
- 256: `#edcc61` (text light)
- 512: `#edc850` (text light)
- 1024: `#edc53f` (text light)
- 2048: `#edc22e` (text light)
- Super tiles (4096+): `#3c3a32` (text light)

**Typography**
- Font family: `'Clear Sans', 'Helvetica Neue', Arial, sans-serif`
- Logo: 80px bold
- Score labels: 13px uppercase
- Score values: 25px bold
- Tile numbers: 55px bold (55px for large numbers, 45px for 4-digit, 35px for 5-digit+)

**Spacing**
- Container padding: 20px
- Grid gap: 12px (desktop), 10px (tablet), 8px (mobile)
- Border radius: 6px

### Components

**Score Box**
- Background: `#bbada0`
- Color: `#eee4da`
- Padding: 10px 20px
- Border-radius: 4px
- States: normal, score-add animation (pop effect)

**Tile**
- Border-radius: 4px
- Animation: appear (scale 0 → 1, 150ms), merge (pop effect 150ms), move (100ms)
- Text shadow: `0 -1px 0 rgba(0,0,0,0.05)` for light text

**New Game Button**
- Background: `#8f7a66`
- Color: `#f9f6f2`
- Padding: 15px 30px
- Border-radius: 4px
- Hover: `#9f8b77`
- Active: `#8f7a66` (pressed effect)

**Game Overlay**
- Semi-transparent overlay: `rgba(238, 228, 218, 0.73)`
- Message text: 60px bold
- Win message color: `#f9f6f2` with gold background `#edc22e`
- Lose message color: `#f9f6f2` with brown background `#8f7a66`

## 3. Functionality Specification

### Core Features

**Grid System**
- 4×4 grid (16 cells)
- Each cell can hold one tile (0-8192+)
- Tiles slide in direction until blocked by edge or another tile

**Tile Values**
- Start with 2 tiles (90% chance of 2, 10% chance of 4)
- Merged tiles double in value (2→4→8→16→32→64→128→256→512→1024→2048→4096→...)
- Only same-value tiles can merge
- Each tile can only merge once per move

**Movement Directions**
- Arrow keys: Up, Down, Left, Right
- Touch/Swipe: Any direction with minimum 30px threshold

**Scoring**
- Each merge adds the new tile value to score
- Score persists during game session
- Best score saved to localStorage

**Win Condition**
- Reaching 2048 tile triggers win overlay
- Player can continue playing after win
- "Keep Playing" button dismisses overlay

**Lose Condition**
- No valid moves remaining (grid full, no adjacent matching tiles)
- Game over overlay displays final score

### User Interactions

1. **New Game Button**: Resets grid, score; spawns 2 initial tiles
2. **Keyboard**: Arrow keys for movement
3. **Touch**: Swipe gestures for movement
4. **Continue After Win**: Allows playing beyond 2048

### Data Handling

- **Current Score**: In-memory only
- **Best Score**: localStorage key `2048-best`
- **Grid State**: In-memory only

### Edge Cases

- Prevent multiple moves during animation
- Ignore input if no tiles can move in direction
- Handle rapid successive inputs (queue or ignore)
- Touch and keyboard can be used interchangeably

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Grid renders as 4×4 with correct colors
- [ ] Tiles display correct colors per value
- [ ] Typography matches specification
- [ ] Responsive layout works on all breakpoints
- [ ] Animations are smooth (appear, merge, move)

### Functional Checkpoints
- [ ] Arrow keys control tile movement
- [ ] Touch swipe controls tile movement
- [ ] Tiles merge correctly when same values collide
- [ ] New tile spawns after each valid move
- [ ] Score updates correctly on merge
- [ ] Best score persists across page reloads
- [ ] Win overlay appears at 2048
- [ ] "Keep Playing" dismisses win overlay
- [ ] Lose overlay appears when no moves available
- [ ] New Game button resets everything
- [ ] Cannot move during animation
- [ ] Cannot move if no tiles would change position
