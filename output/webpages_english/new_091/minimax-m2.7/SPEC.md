# 2048 Game Specification

## 1. Project Overview
- **Project name**: 2048
- **Type**: Browser-based puzzle game
- **Core functionality**: A 4×4 grid number-merging game where players slide tiles to combine matching numbers, aiming to reach 2048
- **Target users**: Casual gamers seeking a quick, addictive puzzle experience

## 2. UI/UX Specification

### Layout Structure
- **Container**: Centered on page, max-width 500px
- **Header**: Game title "2048" with tagline, score panel
- **Game area**: 4×4 grid centered below header
- **Footer**: Instructions and controls info
- **Responsive breakpoints**:
  - Mobile (< 500px): Grid 300px × 300px, tiles scale proportionally
  - Desktop (≥ 500px): Grid 400px × 400px, tiles 90px × 90px with 10px gaps

### Visual Design

#### Color Palette
- **Background**: `#faf8ef` (warm cream)
- **Grid background**: `#bbada0` (warm brown)
- **Empty cell**: `#cdc1b4` (light taupe)
- **Text dark**: `#776e65` (brown-gray)
- **Text light**: `#f9f6f2` (off-white, for dark tiles)
- **Accent**: `#8f7a66` (medium brown)

#### Tile Colors (by value)
| Value | Background | Text |
|-------|------------|------|
| 2 | `#eee4da` | `#776e65` |
| 4 | `#ede0c8` | `#776e65` |
| 8 | `#f2b179` | `#f9f6f2` |
| 16 | `#f59563` | `#f9f6f2` |
| 32 | `#f67c5f` | `#f9f6f2` |
| 64 | `#f65e3b` | `#f9f6f2` |
| 128 | `#edcf72` | `#f9f6f2` |
| 256 | `#edcc61` | `#f9f6f2` |
| 512 | `#edc850` | `#f9f6f2` |
| 1024 | `#edc53f` | `#f9f6f2` |
| 2048 | `#edc22e` | `#f9f6f2` |
| Super tiles (4096+) | `#3c3a32` | `#f9f6f2` |

#### Typography
- **Title font**: "Clear Sans", "Helvetica Neue", Arial, sans-serif (bold 700)
- **Font weights**: 400 (normal), 700 (bold)
- **Title size**: 80px (desktop), 60px (mobile)
- **Score numbers**: 25px bold
- **Tile numbers**: 50px bold (2-digit), 40px (3-digit), 30px (4-digit)

#### Spacing System
- **Grid padding**: 15px
- **Tile gap**: 15px
- **Tile border-radius**: 3px
- **Container padding**: 20px
- **Score box padding**: 10px 15px
- **Score gap**: 10px

#### Visual Effects
- **Tile appear animation**: Scale from 0 to 1, 200ms ease-out
- **Tile merge animation**: Quick scale pulse 1 → 1.1 → 1, 150ms
- **Score increment**: Flash highlight animation
- **Game over overlay**: Semi-transparent overlay with centered message
- **Win overlay**: Golden glow effect with "You Win!" message

### Components

#### Header
- Title "2048" (left-aligned)
- Score panel (right-aligned) containing:
  - "SCORE" label + current score value
  - "BEST" label + high score value

#### Game Grid
- 4×4 matrix of cells
- Rounded corners, inset shadow effect
- Each cell can contain a tile or be empty

#### Tiles
- Positioned absolutely within grid cells
- Number displayed centered
- Color based on value (see color palette)
- Smooth position transitions (150ms)
- Font size scales with number length

#### Buttons
- **New Game button**: Below grid, subtle style
- **Try Again button**: On game over/win overlay
- Hover state: Slight opacity change

#### Overlays
- **Game Over overlay**: Dark semi-transparent (`rgba(238, 228, 218, 0.73)`)
- **Win overlay**: Golden semi-transparent (`rgba(237, 194, 46, 0.5)`)
- **Message text**: 50px bold, centered

#### Instructions Panel
- Below grid
- Shows swipe/arrow key instructions
- Muted text color

## 3. Functionality Specification

### Core Features

#### Grid Management
- Initialize 4×4 grid with two random tiles (value 2 or 4, 90% chance of 2)
- Track empty cells for random tile placement
- Store tile values in 2D array

#### Movement System
- **Arrow keys**: Up, Down, Left, Right movement
- **Touch gestures**: Swipe detection (minimum 30px threshold)
- Each move:
  1. Slides all tiles in direction
  2. Merges adjacent matching tiles (each tile merges once per move)
  3. Adds merged tile to score
  4. Spawns new random tile in empty cell

#### Tile Merging Rules
- Tiles slide as far as possible in direction
- When two tiles of same value collide, they merge into one tile with doubled value
- Merged tile shows merge animation
- Score increases by value of merged tile
- Only one merge per tile per move (a 2-2-2-2 horizontal becomes 4-4, not 8)

#### Scoring System
- **Current score**: Sum of all merged tile values
- **High score**: Persisted in localStorage, updated when current exceeds it
- Score display updates immediately on merge

#### Win Condition
- When any tile reaches 2048, trigger win state
- Show win overlay with "You Win!" message
- Player can continue playing after win

#### Loss Condition
- When no valid moves remain (grid full + no adjacent merges possible)
- Show game over overlay with "Game Over!" message
- Display final score

#### New Game
- Reset grid to empty
- Add two starting tiles
- Reset current score (keep high score)

### User Interactions
1. Press arrow key OR swipe → tiles move → new tile spawns → check win/loss
2. Click "New Game" → reset board
3. Click "Try Again" on overlay → reset board
4. On win: Click "Keep Playing" → dismiss overlay, continue game

### Edge Cases
- Prevent moves when no tiles can move in that direction
- Handle rapid key presses (queue or debounce)
- Touch events should not trigger page scroll
- localStorage unavailable: graceful fallback (high score only for session)

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Title "2048" displays prominently at top
- [ ] Score panel shows current and best score
- [ ] 4×4 grid renders with correct colors
- [ ] Tiles display with correct colors per value table
- [ ] Tile numbers are legible and centered
- [ ] Animations play smoothly on tile movement

### Functional Checkpoints
- [ ] Arrow keys control tile movement
- [ ] Touch swipe controls tile movement on mobile
- [ ] Tiles merge correctly when colliding
- [ ] Score updates correctly on merges
- [ ] High score persists across page reloads
- [ ] Win overlay appears when 2048 is reached
- [ ] Game Over overlay appears when no moves remain
- [ ] New Game button resets the game
- [ ] Try Again button on overlays resets the game

### Performance Checkpoints
- [ ] Page loads within 2 seconds
- [ ] Animations run at 60fps
- [ ] No visible lag on move input