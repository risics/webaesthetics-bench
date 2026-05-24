# Pac-Man Web Game - Specification

## 1. Project Overview
- **Project name**: Pac-Man Web Game
- **Type**: Browser-based arcade game (single HTML file)
- **Core functionality**: Classic Pac-Man gameplay with keyboard-controlled character, ghost AI (chase/flee), pellet collection, score tracking, and life management
- **Target users**: Casual gamers, retro game enthusiasts

## 2. UI/UX Specification

### Layout Structure
- **Canvas**: 28x31 tile grid, 20px per tile (560x620 pixels)
- **HUD Panel**: Above canvas - displays SCORE, HIGH SCORE, and LIVES
- **Game Area**: Centered on page with dark background
- **Responsive**: Scales to fit viewport while maintaining aspect ratio

### Visual Design

#### Color Palette
- **Background**: `#000000` (pure black)
- **Maze Walls**: `#2121DE` (vibrant blue)
- **Pellets**: `#FFB8AE` (soft peach/salmon)
- **Power Pellets**: `#FFB8AE` with pulsing glow effect
- **Pac-Man**: `#FFFF00` (bright yellow)
- **Ghost Colors**:
  - Blinky (Red): `#FF0000`
  - Pinky (Pink): `#FFB8AE`
  - Inky (Cyan): `#00FFFF`
  - Clyde (Orange): `#FFB852`
- **Frightened Ghost**: `#2121DE` (blue) with white face
- **Text**: `#FFFFFF` (white), `#FFFF00` (yellow for score)
- **Lives Icons**: Pac-Man facing right

#### Typography
- **Font**: "Press Start 2P" from Google Fonts (pixel font)
- **Fallback**: monospace
- **Score Size**: 16px
- **High Score**: 16px
- **Ready/Game Over**: 24px

#### Visual Effects
- **Maze border**: 2px solid `#2121DE`
- **Power pellet pulse**: opacity animation 0.5-1.0
- **Death animation**: Pac-Man shrinks/fades
- **Ghost frightened**: flash white before reverting
- **Score popup**: float up and fade on pellet eat (10 pts regular, 50 pts power)

### Components

#### HUD Display
- Left: "SCORE" label + current score (0-padded to 6 digits)
- Center: "HIGH SCORE" label + high score
- Right: Life icons (mini Pac-Man)
- Ready text: "READY!" blinks below maze
- Game Over: "GAME OVER" displays centered

#### Game States
1. **Ready**: "READY!" shown, brief pause before start
2. **Playing**: Active gameplay
3. **Death**: Death animation plays, then respawn or game over
4. **Level Complete**: Brief celebration (optional)
5. **Game Over**: "GAME OVER" shown, press to restart

## 3. Functionality Specification

### Maze Layout (28x31 tiles)
- Classic Pac-Man maze design
- Enclosed with walls
- Ghost house in center
- Four tunnels on sides (wrap-around)
- Pellet positions: all walkable tiles except ghost house interior

### Pac-Man (Player)
- **Starting position**: (14, 23) - lower center
- **Movement**: 4-directional, pre-input buffer for smooth turning
- **Speed**: 2 tiles per second (80% in frightened mode)
- **Mouth animation**: 3-frame cycle
- **Controls**: Arrow keys + WASD
- **Collision**: Stops at walls, cannot enter ghost house

### Ghost AI

#### General Behavior
- **Starting positions**: Inside ghost house, each with exit position
- **Normal mode**: Chase or scatter based on AI mode
- **Frightened mode**: Random movement, slower speed (50% of normal)
- **Eaten state**: Eyes return to ghost house, regenerate

#### Individual Ghost Personalities
1. **Blinky (Red) - Shadow**
   - Chase: Targets Pac-Man's current tile
   - Scatter: Targets top-right corner

2. **Pinky (Pink) - Speedy**
   - Chase: Targets 4 tiles ahead of Pac-Man's direction
   - Scatter: Targets top-left corner

3. **Inky (Cyan) - Bashful**
   - Chase: Complex targeting using Blinky's position and Pac-Man's direction
   - Scatter: Targets bottom-right corner

4. **Clyde (Orange) - Pokey**
   - Chase: If >8 tiles from Pac-Man, targets Pac-Man; otherwise scatter position
   - Scatter: Targets bottom-left corner

#### Mode Switching
- Chase/Scatter modes alternate
- Timer: Chase 20s → Scatter 7s → Chase 20s → Scatter 7s → etc.
- Frightened mode overrides all (30 seconds)
- Ghosts enter frightened mode when power pellet eaten

### Pellets
- **Regular pellets**: 10 points, small dots
- **Power pellets**: 50 points, larger with pulse animation
- **Total**: ~240 pellets + 4 power pellets
- **Collection**: Pac-Man passes over tile

### Scoring
- Regular pellet: 10 points
- Power pellet: 50 points
- Frightened ghost: 200, 400, 800, 1600 (first four ghosts)
- All pellets cleared: bonus points (optional)

### Lives & Death

#### Lives System
- Start with 3 lives
- Extra life at 10,000 points (once per game)
- Displayed as Pac-Man icons in HUD

#### Death Detection
- Collision between Pac-Man and non-frightened ghost
- Death sequence:
  1. Pac-Man death animation (0.5s)
  2. Life decremented
  3. If lives > 0: Pac-Man respawns at start, ghosts reset
  4. If lives = 0: Game Over

### Controls
- Arrow keys: Move direction
- WASD: Alternative movement
- Enter/Space: Start game / Restart after game over
- P: Pause (optional)

### Edge Cases
- Cannot move through walls
- Pre-input: Next direction buffered, executed when valid
- Ghost collision during mode switch: prioritize active mode
- Wrap-around tunnels: Pac-Man and ghosts can exit one side, enter other

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Maze renders with blue walls on black background
- [ ] Pac-Man is yellow with animated mouth
- [ ] All 4 ghosts visible with distinct colors
- [ ] Pellets visible as small dots throughout maze
- [ ] 4 power pellets visible at maze corners with pulse effect
- [ ] HUD shows SCORE, HIGH SCORE, and LIVES
- [ ] "READY!" text visible before game starts

### Functional Checkpoints
- [ ] Pac-Man moves smoothly with keyboard input
- [ ] Pac-Man stops at walls (cannot pass through)
- [ ] Pellets disappear when collected and score increases
- [ ] Power pellets cause ghosts to turn blue
- [ ] Frightened ghosts move randomly and can be eaten
- [ ] Each ghost has distinct chase behavior
- [ ] Lives decrease on death
- [ ] Death animation plays correctly
- [ ] Game Over displays when lives reach 0
- [ ] Game can be restarted after Game Over
- [ ] High score persists in localStorage

### Performance
- [ ] Smooth 60fps animation
- [ ] No input lag
- [ ] Responsive to rapid direction changes