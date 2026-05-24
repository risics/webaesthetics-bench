# Minesweeper Game Specification

## Project Overview
- **Project name**: Minesweeper
- **Type**: Browser-based interactive game (single HTML file)
- **Core functionality**: Classic minesweeper game with multiple difficulty levels, flag/question mark marking, win/lose detection, timer, and game reset
- **Target users**: Casual gamers seeking nostalgic puzzle experience

## UI/UX Specification

### Layout Structure
- **Header**: Game title and difficulty selector
- **Control Bar**: Mine counter, reset button, timer display
- **Game Board**: Centered grid of cells with responsive sizing
- **Footer**: Simple instructions

### Responsive Design
- Desktop: Full-size cells (32px), comfortable spacing
- Tablet: Medium cells (28px)
- Mobile: Smaller cells (24px), compact layout

### Visual Design

**Color Palette**
- Background: `#1a1a2e` (deep navy)
- Header/Controls: `#16213e` (darker navy)
- Primary accent: `#e94560` (coral red)
- Secondary accent: `#0f3460` (medium blue)
- Cell unrevealed: `#2d3a4f` (slate gray)
- Cell revealed: `#1a1a2e` (dark)
- Cell hover: `#3d4f6f` (lighter slate)
- Flag color: `#ffc107` (amber yellow)
- Question mark: `#17a2b8` (info cyan)
- Numbers 1-8: Different colors for easy identification
  - 1: `#3498db` (blue)
  - 2: `#2ecc71` (green)
  - 3: `#e74c3c` (red)
  - 4: `#9b59b6` (purple)
  - 5: `#e67e22` (orange)
  - 6: `#1abc9c` (teal)
  - 7: `#2c3e50` (dark)
  - 8: `#7f8c8d` (gray)

**Typography**
- Font family: `'JetBrains Mono', 'Fira Code', monospace`
- Title: 28px, bold, letter-spacing 4px
- Controls: 18px
- Numbers in cells: 16px, bold

**Spacing System**
- Container padding: 20px
- Cell gap: 2px
- Control bar gap: 20px

**Visual Effects**
- Cell 3D raised effect for unrevealed cells (box-shadow)
- Smooth transition on hover (0.15s)
- Cell "press" animation on click
- Explosion animation on mine reveal (game over)
- Victory glow animation
- Reset button pulse on game end

### Components

**Difficulty Selector**
- Three buttons: Easy (9x9, 10 mines), Medium (16x16, 40 mines), Hard (30x16, 99 mines)
- Active state: coral red background
- Hover: slight brightness increase

**Mine Counter**
- Digital display style (LCD font)
- Shows remaining mines (total - flags placed)
- Can go negative if over-flagging

**Timer**
- Digital display style
- Starts on first click
- Stops on win/lose
- Format: MM:SS

**Reset Button**
- Shows current face emoji
- 🙂 Normal state
- 😮 While clicking
- 😎 Win state
- 💀 Lose state
- Click to reset current difficulty

**Cell States**
- Unrevealed: Raised 3D appearance, clickable
- Revealed: Flat, shows number or empty
- Flagged:🚩 icon, right-click to cycle
- Question: ❓ icon
- Mine (revealed on lose): 💣 icon with red background
- Clicked mine (game over): 💣 icon with bright red

## Functionality Specification

### Core Features

**Board Generation**
- Random mine placement after first click (first click never hits mine)
- Calculate adjacent mine counts for all cells
- Store board as 2D array

**Cell Interactions**
- Left click: Reveal cell
  - If mine: Game over, reveal all mines
  - If number: Show number
  - If empty (0): Flood-fill reveal adjacent empties
- Right click: Cycle marking
  - Unrevealed → Flagged → Question → Unrevealed
- Middle click / Ctrl+click on number: Chord (reveal adjacent if flags match count)

**Win Condition**
- All non-mine cells revealed
- Auto-flag remaining mines on win

**Lose Condition**
- Click on mine
- Reveal all mines, show which were incorrectly flagged

**Timer Logic**
- Starts on first cell reveal
- Updates every second
- Stops on win or lose
- Displays in MM:SS format (max 99:59)

**Game Reset**
- Click reset button: Restart same difficulty
- Change difficulty: Generate new board

### User Interactions and Flows
1. Page loads → Show easy difficulty board (unrevealed)
2. User selects difficulty → Generate new board
3. User clicks cell → Start timer → Reveal cell(s)
4. User right-clicks → Toggle flag/question mark
5. Game ends (win/lose) → Stop timer, show result, update face
6. User clicks reset → New game, same difficulty

### Edge Cases
- Prevent right-click context menu
- Handle rapid clicking
- Prevent interaction after game ends
- First click protection (relocate mine if needed)

## Acceptance Criteria

### Visual Checkpoints
- [ ] Title displays "MINESWEEPER" with proper styling
- [ ] Three difficulty buttons visible and functional
- [ ] Mine counter shows correct remaining count
- [ ] Timer starts at 00:00 and counts up
- [ ] Reset button shows appropriate emoji
- [ ] Grid renders correctly for each difficulty
- [ ] Cells have 3D raised appearance
- [ ] Numbers display in correct colors
- [ ] Flag emoji displays correctly
- [ ] Hover effects work smoothly

### Functional Checkpoints
- [ ] Left-click reveals cells
- [ ] Right-click cycles flag/question
- [ ] Flood-fill works for empty cells
- [ ] Timer starts on first click
- [ ] Win detected when all safe cells revealed
- [ ] Lose detected when mine clicked
- [ ] All mines revealed on game over
- [ ] Reset button works
- [ ] Difficulty change creates new board
- [ ] First click never hits mine
