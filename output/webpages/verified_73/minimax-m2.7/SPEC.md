# Pac-Man Web Game Specification

## Project Overview
- **Project Name**: Pac-Man Classic
- **Type**: Browser-based arcade game (single HTML file)
- **Core Functionality**: A faithful recreation of the classic Pac-Man with keyboard controls, ghost AI, pellet collection, lives system, and death mechanics
- **Target Users**: Casual gamers, retro game enthusiasts

## UI/UX Specification

### Layout Structure
- **Canvas**: 560x620 pixels (28x31 tile grid, 20px per tile)
- **Header**: Score display above game board
- **Game Board**: Central play area with maze, pellets, and characters
- **Footer**: Lives indicator and game messages

### Visual Design

#### Color Palette
- **Background**: `#000000` (pure black)
- **Maze Walls**: `#2121DE` (classic blue)
- **Pellets**: `#FFB8AE` (pale pink/peach)
- **Power Pellets**: `#FFB8AE` (same, but larger with pulse animation)
- **Pac-Man**: `#FFFF00` (yellow)
- **Blinky (Red Ghost)**: `#FF0000`
- **Pinky (Pink Ghost)**: `#FFB8FF`
- **Inky (Cyan Ghost)**: `#00FFFF`
- **Clyde (Orange Ghost)**: `#FFB852`
- **Frightened Ghost**: `#2121DE` (blue, same as walls)
- **Text/UI**: `#FFFFFF` (white)
- **Game Over**: `#FF0000`

#### Typography
- **Font**: "Press Start 2P" from Google Fonts (pixel art style)
- **Fallback**: monospace
- **Score**: 16px
- **Messages**: 24px
- **Lives Label**: 12px

#### Visual Effects
- Pac-Man mouth animation (opening/closing)
- Ghost wobble animation when frightened
- Power pellet pulse animation
- Death animation (Pac-Man shrinks and fades)
- Ghost eyes tracking direction of movement
- Subtle glow on power pellets

### Components

#### Pac-Man
- Circle with animated mouth (45° opening)
- Direction-aware rotation
- Smooth movement between tiles
- Death animation: spin and shrink

#### Ghosts (4 total)
- Classic ghost shape with wavy bottom
- Each has distinct body color
- Eyes follow movement direction
- Frightened state: blue with wavy mouth
- Eaten state: eyes only, returning to ghost house

#### Pellets
- Small dots: 4px circles
- Power pellets: 8px circles with pulse
- Both disappear with subtle pop effect

#### Maze
- Classic Pac-Man layout
- Tunnels on sides (wrap-around)
- Ghost house in center
- Wall thickness: 2px

## Functionality Specification

### Core Features

#### Player Controls
- **Arrow Keys**: Move Pac-Man in four directions
- **WASD**: Alternative movement controls
- **Space/Enter**: Start game / Restart after game over
- Movement is tile-based, smooth interpolation
- Cannot move through walls
- Pressing opposite direction queues the turn

#### Movement System
- Tile-based movement with smooth animation
- 8 tiles per second normal speed
- Pac-Man faces direction of movement
- Tunnel wrap-around on left/right edges

#### Pellet System
- 240 regular pellets (10 points each)
- 4 power pellets (50 points each)
- All pellets reset on game restart

#### Scoring
- Regular pellet: 10 points
- Power pellet: 50 points
- Ghost eaten: 200, 400, 800, 1600 points (combo)
- High score persisted in localStorage

#### Ghost AI

**Blinky (Red) - Shadow**
- Directly chases Pac-Man
- Speeds up as pellets decrease
- Uses "Cruise Elroy" mode when few pellets left

**Pinky (Pink) - Speedy**
- Targets 4 tiles ahead of Pac-Man
- Ambush behavior

**Inky (Cyan) - Bashful**
- Complex targeting using Blinky's position
- Targets double the vector from Blinky to 2 tiles ahead of Pac-Man

**Clyde (Orange) - Pokey**
- Chases when far from Pac-Man (>8 tiles)
- Scatters when close (<8 tiles)

**Frightened Mode**
- Triggered by power pellet (8 seconds)
- Random movement at intersections
- Flashes blue/white before ending
- Eaten ghosts return to ghost house as eyes

#### Lives System
- Start with 3 lives
- Extra life at 10,000 points
- Death on collision with non-frightened ghost
- Brief invincibility after respawn (2 seconds)
- Visual heart/ship indicator for lives

#### Death & Game Over
- Collision with ghost triggers death
- Death animation plays (1.5 seconds)
- Respawn at starting position if lives > 0
- Game over when lives = 0
- Display final score and "Game Over" message

### Game States
1. **Ready**: Initial state, shows "Press SPACE to Start"
2. **Playing**: Active gameplay
3. **Death**: Death animation playing
4. **GameOver**: No lives remaining
5. **Win**: All pellets collected (optional victory)

### Edge Cases
- Pause when browser tab loses focus
- Handle multiple key presses gracefully
- Prevent movement during death animation
- Ghost collision check pauses during ready state

## Acceptance Criteria

### Visual Checkpoints
- [ ] Maze displays correctly with blue walls on black background
- [ ] Pac-Man renders as yellow circle with animated mouth
- [ ] All 4 ghosts render with distinct colors and ghost shape
- [ ] Pellets are visible and properly placed
- [ ] Score displays in top-left
- [ ] Lives display as Pac-Man icons in bottom-left
- [ ] Power pellets pulse visibly

### Functional Checkpoints
- [ ] Arrow keys move Pac-Man in corresponding direction
- [ ] WASD keys also move Pac-Man
- [ ] Pac-Man cannot move through walls
- [ ] Tunnel wrap-around works on both sides
- [ ] Collecting pellets increases score
- [ ] Power pellets trigger frightened mode
- [ ] Ghosts turn blue when frightened
- [ ] Eating ghosts awards combo points
- [ ] Losing a life decreases life count
- [ ] Death animation plays on collision
- [ ] Game over displays when lives = 0
- [ ] Space/Enter restarts game after game over
- [ ] High score saves between sessions

### Audio (Optional - CSS/JS only version)
- No audio required for this implementation
