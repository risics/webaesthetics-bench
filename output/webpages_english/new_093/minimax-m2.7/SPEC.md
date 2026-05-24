# Sudoku Game - Specification

## Project Overview
- **Project name**: Sudoku Master
- **Type**: Interactive browser-based puzzle game
- **Core functionality**: A fully-featured Sudoku game with difficulty selection, timer, conflict detection, hints, validation, and completion celebration
- **Target users**: Casual puzzle enthusiasts of all skill levels

## UI/UX Specification

### Layout Structure
- **Header**: Game title and branding
- **Controls Bar**: Difficulty selector, New Game button, timer display
- **Main Game Area**: 9x9 Sudoku grid centered
- **Action Buttons**: Hint, Validate, Erase, Notes toggle
- **Footer**: Minimal branding

**Responsive Breakpoints**:
- Mobile: < 480px (smaller cells, stacked controls)
- Tablet: 480px - 768px
- Desktop: > 768px (comfortable spacing)

### Visual Design

**Color Palette**:
- Background: `#0f0f1a` (deep midnight)
- Surface: `#1a1a2e` (dark card)
- Primary: `#e94560` (vibrant coral-red)
- Secondary: `#16213e` (navy accent)
- Accent: `#0f3460` (deep blue)
- Text Primary: `#eaeaea`
- Text Secondary: `#8892b0`
- Grid lines: `#2d3561`
- Fixed cells: `#c5c6e7` (muted lavender)
- User input: `#e94560` (coral)
- Conflict highlight: `#ff5252` (bright red)
- Success: `#4ade80` (green)
- Selected cell: `#e94560` with 20% opacity background

**Typography**:
- Primary font: `'Outfit', sans-serif` (Google Fonts)
- Grid numbers: 24px bold on desktop, 18px on mobile
- Title: 2.5rem bold
- Controls: 1rem

**Spacing**:
- Grid gap: 2px (thin inner lines)
- Section padding: 24px
- Button spacing: 12px

**Visual Effects**:
- Cells: subtle inner shadow on hover
- Selected cell: glowing border effect
- Buttons: scale transform on hover (1.05), smooth transitions
- Completion modal: confetti animation
- Timer: gentle pulse when running

### Components

**Sudoku Grid**:
- 9x9 grid with 3x3 box borders (thicker lines)
- Pre-filled cells: lighter background, non-editable
- Empty cells: dark background, editable
- Selected cell: highlighted with primary color glow
- Related cells (same row/col/box): subtle highlight
- Conflict cells: red background with shake animation

**Difficulty Selector**:
- Dropdown or button group: Easy, Medium, Hard, Expert
- Visual indicator of selected level

**Timer Display**:
- Format: MM:SS (minutes:seconds)
- Counts up from 00:00
- Pauses when modal is open

**Action Buttons**:
- Hint: Reveals one correct cell (disabled if no cells empty)
- Validate: Checks current state, highlights errors
- Erase: Clears selected cell
- Notes: Toggles pencil mark mode

**Number Pad** (optional, can also use keyboard):
- 1-9 buttons for input
- Clear button

**Completion Modal**:
- Centered overlay with blur backdrop
- Congratulations message
- Final time display
- Play Again button
- Confetti animation

## Functionality Specification

### Core Features

1. **Difficulty Selection**:
   - Easy: 38-42 clues given
   - Medium: 30-34 clues given
   - Hard: 25-29 clues given
   - Expert: 20-24 clues given

2. **Sudoku Grid Interaction**:
   - Click to select cell
   - Keyboard 1-9 to enter number
   - Backspace/Delete to clear
   - Arrow keys to navigate
   - Visual feedback on selection

3. **Conflict Detection**:
   - Real-time validation as user inputs
   - Highlights all conflicting cells in red
   - Conflicts in row, column, and 3x3 box

4. **Timer**:
   - Starts on first cell interaction
   - Displays MM:SS format
   - Stops on puzzle completion

5. **Hint System**:
   - Reveals one random empty cell with correct answer
   - Disabled when puzzle is complete or no empty cells

6. **Answer Validation**:
   - Checks entire grid
   - Shows all incorrect cells
   - Does not reveal correct values

7. **Notes Mode (Pencil Marks)**:
   - Toggle to enter small candidate numbers
   - Visual distinction from final answers

8. **Completion Detection**:
   - Triggers when all 81 cells are correctly filled
   - Shows celebration modal with time

### User Interactions
- Click cell → select it
- Type number → enter in selected cell
- Click Validate → highlight errors
- Click Hint → reveal one correct answer
- Click New Game → reset with new puzzle

### Edge Cases
- Clicking pre-filled cells: selects but cannot edit
- Entering duplicate number: show conflict, allow anyway
- Completing with conflicts: still validates fully
- Rapid input: debounce not needed, direct update

## Acceptance Criteria

1. Grid renders correctly with 9x9 cells and 3x3 box borders
2. Difficulty selection generates appropriate number of clues
3. Timer starts on first input, stops on completion
4. Conflicts highlight immediately when detected
5. Hint reveals correct answer for one empty cell
6. Validate highlights all incorrect cells
7. Completion modal appears when puzzle is solved correctly
8. All animations are smooth (60fps)
9. Works on mobile and desktop browsers
10. No external dependencies except Google Fonts CDN