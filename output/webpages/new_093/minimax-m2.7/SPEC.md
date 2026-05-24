# Sudoku Game Specification

## 1. Project Overview
- **Project name**: Sudoku Master
- **Type**: Single-page browser game
- **Core functionality**: A fully playable Sudoku game with difficulty selection, timer, conflict detection, hints, and completion celebration
- **Target users**: Casual puzzle game enthusiasts

## 2. UI/UX Specification

### Layout Structure
- **Container**: Centered max-width 600px, responsive
- **Header**: Game title + difficulty selector + timer
- **Main**: 9x9 Sudoku grid
- **Footer**: Number input pad + action buttons (Hint, Check, New Game)

### Visual Design

#### Color Palette
- Background: `#1a1a2e` (deep navy)
- Card/Panel: `#16213e` (dark blue)
- Grid background: `#0f3460` (medium blue)
- Fixed numbers: `#e8e8e8` (light gray)
- User input: `#4fc3f7` (cyan)
- Selected cell: `#ff6b35` (orange glow)
- Same number highlight: `#2d4a6e` (muted blue)
- Conflict/error: `#ff4757` (red)
- Success: `#2ed573` (green)
- Button primary: `#ff6b35` (orange)
- Button secondary: `#4a6fa5` (steel blue)

#### Typography
- Font family: `'Segoe UI', 'SF Pro Display', sans-serif`
- Title: 32px, bold, letter-spacing 4px
- Timer: 24px, monospace feel
- Grid numbers: 28px, bold
- Buttons: 14px, uppercase

#### Spacing
- Grid cell: 40px × 40px
- Cell borders: 1px solid `#0f3460`
- Thick borders (3x3 box): 3px solid `#4a6fa5`
- Section gaps: 20px
- Button padding: 12px 24px

#### Visual Effects
- Cell hover: subtle brightness increase
- Selected cell: orange box-shadow glow
- Conflict cells: red pulsing animation
- Buttons: hover scale(1.05) + brightness
- Completion: confetti animation + modal fade-in

### Components

#### Header
- Title: "SUDOKU" with subtle text-shadow
- Difficulty dropdown: Easy / Medium / Hard / Expert
- Timer display: MM:SS format, starts on first input

#### Sudoku Grid
- 9×9 grid with thick borders every 3 cells
- Pre-filled numbers are darker and non-editable
- User numbers are cyan colored
- Click to select cell, click number to fill
- Right-click or double-click to clear

#### Number Pad
- Numbers 1-9 in a row
- Clear button (X)
- Only available numbers shown (optional enhancement)

#### Action Buttons
- **Hint**: Reveals one correct cell
- **Check**: Validates entire board, shows errors
- **New Game**: Resets with new puzzle

#### Completion Modal
- Centered overlay with blur backdrop
- Shows completion time
- "Play Again" button
- Confetti animation in background

## 3. Functionality Specification

### Core Features

#### Difficulty Levels
- Easy: 38-42 given numbers
- Medium: 30-34 given numbers
- Hard: 25-29 given numbers
- Expert: 20-24 given numbers

#### Timer
- Starts when user first inputs a number
- Pauses when modal is shown
- Resets on new game
- Format: MM:SS

#### Cell Selection
- Click to select
- Highlights same numbers across grid
- Highlights row, column, and 3x3 box
- Arrow keys for navigation

#### Number Input
- Click number pad or press 1-9
- Backspace/Delete or 0 to clear
- Pre-filled cells are locked

#### Conflict Detection
- Real-time highlighting of conflicting cells
- Same number in row, column, or 3x3 box
- Red color + subtle animation

#### Hint System
- Reveals one random empty cell
- Limited to 3 hints per game
- Shows remaining hints count

#### Check Solution
- Validates entire grid
- Shows all errors highlighted
- If complete and correct, triggers win state

#### Win State
- Timer stops
- Confetti animation
- Modal with time and "Play Again"

### Data Handling
- Generated puzzle stored in array
- User progress stored separately
- No persistence (refresh resets)

### Edge Cases
- Clicking pre-filled cells: cell selected but not editable
- Invalid input (letters, special chars): ignored
- Hint on full board: no action
- Check on incomplete: shows errors only

## 4. Acceptance Criteria

1. ✓ Page loads with grid and difficulty selector
2. ✓ Selecting difficulty generates new puzzle
3. ✓ Timer starts on first input
4. ✓ Clicking cells selects them with visual feedback
5. ✓ Entering numbers updates cells
6. ✓ Conflicts are detected and highlighted in real-time
7. ✓ Hint button reveals one correct cell (max 3)
8. ✓ Check button highlights all errors
9. ✓ Completing puzzle correctly shows celebration modal
10. ✓ New Game button resets everything
11. ✓ Responsive on mobile (touch-friendly)
12. ✓ No console errors
