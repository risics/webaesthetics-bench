# Minesweeper Game Specification

## Project Overview
- **Project name**: Minesweeper
- **Type**: Browser-based puzzle game
- **Core functionality**: Classic Minesweeper with multi-difficulty, flagging mechanics, win/loss detection, timer, and game reset
- **Target users**: Casual gamers seeking a nostalgic puzzle experience

## UI/SPEC.md

### Layout Structure
- **Header**: Game title and difficulty selector
- **Game Info Bar**: Mine counter, reset button (smiley face), timer
- **Game Board**: Grid of clickable cells
- **Footer**: Instructions/help text

**Responsive breakpoints**:
- Desktop: Full-size cells (30px), centered layout
- Mobile: Smaller cells (24px), full-width board

### Visual Design

**Color Palette**:
- Background: `#f0f0f0` (light gray)
- Header/Info bar: `#c0c0c0` (medium gray)
- Unrevealed cells: `#d2d2d2` (cell gray)
- Revealed cells: `#e0e0e0` (light reveal)
- Mines: `#ff0000` (red)
- Flags: `#ff0000` (red flag icon)
- Numbers: Blue(1), Green(2), Red(3), Purple(4), Maroon(5), Teal(6), Black(7), Gray(8)

**Typography**:
- Font: 'Segoe UI', Arial, sans-serif
- Cell numbers: Bold, 16px
- Timer/Counter: Monospace style, 20px

**Spacing**:
- Cell size: 30px × 30px
- Cell gap: 1px
- Board padding: 10px
- Info bar height: 50px

**Visual effects**:
- Sunken 3D effect on unrevealed cells
- Pressed state on click
- Cell revealed animation (subtle fade)
- Explosion effect on mine hit (red background)

### Components

**Difficulty Selector**:
- Dropdown or buttons: Easy (9×9, 10 mines), Medium (16×16, 40 mines), Expert (30×16, 99 mines)
- Active state highlight

**Mine Counter**:
- 3-digit LED-style display showing remaining mines (total - flagged)
- Red text on dark background

**Reset Button (Smiley)**:
- 🙂 Normal state
- 😮 While mouse is pressed on a cell
- 😎 Win state
- 😵 Loss state
- Click to reset current difficulty

**Timer**:
- 3-digit LED-style display
- Counts up from 000 to 999 seconds
- Starts on first cell click
- Stops on win/loss

**Cell States**:
- Unrevealed: 3D raised appearance
- Revealed (empty): Flat, light colored
- Revealed (number): Shows colored number 1-8
- Revealed (mine): Red background with mine icon
- Flagged: Red flag icon overlay
- Question marked: Question mark overlay

**Board Grid**:
- Dynamic size based on difficulty
- Cells are square

### Functionality Specification

**Core Features**:

1. **Board Generation**:
   - Random mine placement after first click (first click never hits mine)
   - Calculate adjacent mine numbers for all cells
   - Different grid sizes per difficulty

2. **Cell Interaction**:
   - Left click: Reveal cell
     - If mine: Game over, reveal all mines
     - If number: Show number
     - If empty (0 adjacent): Auto-reveal all connected empty cells and their borders
   - Right click: Cycle marking
     - Unrevealed → Flagged → Question Mark → Unrevealed
   - Middle click / Ctrl+click on revealed number: Chord (reveal all adjacent if flag count matches)

3. **Flag System**:
   - Right-click to toggle flag on unrevealed cells
   - Flag count decrements mine counter
   - Question mark for uncertain cells

4. **Win Detection**:
   - All non-mine cells revealed
   - Timer stops
   - Smiley changes to 😎

5. **Loss Detection**:
   - Mine revealed
   - All mines shown (unflagged mines as mine icon, incorrectly flagged as X'd out)
   - Timer stops
   - Smiley changes to 😵

6. **Timer**:
   - Starts on first cell reveal
   - Counts seconds (0-999)
   - Stops on game end

7. **Reset**:
   - Click smiley to reset board
   - Timer resets to 000
   - Mine counter resets
   - Board regenerates

### User Interactions and Flows
1. User selects difficulty → Board generates (mines not placed yet)
2. User clicks first cell → Mines placed (avoiding click position) → Timer starts → Cell reveals
3. User plays by revealing/flagging cells
4. Win or loss occurs → Timer stops → Smiley reflects state
5. User clicks smiley → Reset game

### Edge Cases
- First click always safe (mines generated after)
- Cannot flag revealed cells
- Cannot reveal flagged cells (must unflag first)
- Right-click on revealed cells does nothing
- Timer caps at 999
- Mine counter can go negative (if over-flagged)

## Acceptance Criteria
1. ✅ Three difficulty levels work correctly
2. ✅ First click is always safe
3. ✅ Auto-reveal (flood fill) works for empty cells
4. ✅ Flag and question mark cycle on right-click
5. ✅ Win detected when all non-mine cells revealed
6. ✅ Loss detected when mine clicked
7. ✅ Timer starts on first click, stops on game end
8. ✅ Reset button works and shows fresh smiley
9. ✅ Mobile-responsive design
10. ✅ No external dependencies beyond single HTML file