# Survey Builder Editor - Specification

## 1. Project Overview

- **Project name**: Survey Builder Editor
- **Type**: Interactive web application (single HTML file)
- **Core functionality**: A questionnaire/survey builder allowing users to create, edit, reorder, and publish surveys with real-time preview
- **Target users**: Survey designers, educators, researchers, businesses needing to collect feedback

## 2. UI/UX Specification

### Layout Structure

- **Container**: Full viewport height, flexbox layout
- **Left Panel (Editor)**: 60% width, scrollable, houses question list and editing tools
- **Right Panel (Preview)**: 40% width, fixed position, live survey preview
- **Header**: 60px height, contains app title and action buttons
- **Responsive breakpoints**:
  - Desktop (>1024px): Side-by-side panels
  - Tablet/Mobile (<1024px): Stacked layout with tab switching

### Visual Design

**Color Palette**:
- Primary: `#1a1a2e` (deep navy background)
- Secondary: `#16213e` (panel backgrounds)
- Accent: `#e94560` (coral red for CTAs and highlights)
- Success: `#0f9b6e` (teal green)
- Surface: `#0f3460` (card backgrounds)
- Text Primary: `#ffffff`
- Text Secondary: `#a0a0b0`
- Border: `#2a2a4a`
- Drag highlight: `#e9456033` (semi-transparent accent)

**Typography**:
- Font family: 'Segoe UI', system-ui, sans-serif
- Heading (H1): 24px, weight 700
- Heading (H2): 18px, weight 600
- Body: 14px, weight 400
- Small/Caption: 12px, weight 400

**Spacing System**:
- Base unit: 8px
- Margins: 8px, 16px, 24px, 32px
- Padding: 8px, 12px, 16px, 24px
- Border radius: 6px (small), 10px (medium), 16px (large)

**Visual Effects**:
- Card shadows: `0 4px 20px rgba(0,0,0,0.3)`
- Hover transitions: 200ms ease
- Drag ghost opacity: 0.85
- Subtle gradient overlays on header

### Components

**Header Bar**:
- App title "Survey Builder" on left
- "Preview" toggle button
- "Publish" button (accent color) on right
- Height: 60px, background: primary with bottom border

**Question Card**:
- White/surface background with shadow
- Drag handle (6 dots icon) on left
- Question type badge
- Question text input (contenteditable)
- Answer options area (varies by type)
- Delete button (trash icon) on hover
- States: default, hover (elevated shadow), dragging (opacity + scale)

**Question Type Selector**:
- Dropdown or segmented control
- Types: Single Choice, Multiple Choice, Fill-in-Blank, Rating
- Icons for each type

**Option Item (for choice questions)**:
- Radio/checkbox indicator
- Text input for option text
- Remove button on hover
- Add option button at bottom

**Rating Question**:
- 5 stars displayed
- Clickable/selectable stars
- Label input for low/high labels

**Fill-in-Blank**:
- Text area input
- Placeholder text option

**Add Question Button**:
- Full-width dashed border button
- "+" icon with "Add Question" text
- Hover: solid border, background tint

**Preview Panel**:
- Header: "Preview" label
- Renders each question as read-only
- Submit button at bottom
- Empty state when no questions

**Publish Modal**:
- Centered overlay with backdrop blur
- Survey link display (copyable)
- Copy button
- Close button
- Success animation on copy

## 3. Functionality Specification

### Core Features

**Question Management**:
- Add new questions (default type: single choice)
- Delete questions with confirmation
- Drag-and-drop reordering (using native HTML5 drag-and-drop API)
- Edit question text inline

**Question Types**:
1. **Single Choice**: Radio buttons, one correct answer
2. **Multiple Choice**: Checkboxes, multiple selections allowed
3. **Fill-in-the-Blank**: Free text input (textarea)
4. **Rating**: 5-star rating scale

**Answer Options** (for choice questions):
- Minimum 2 options, maximum 6 options
- Add/remove options dynamically
- Edit option text inline

**Drag-and-Drop Reordering**:
- Visual feedback during drag (ghost element, drop zones)
- Smooth animation on drop
- Update question order in data model

**Real-time Preview**:
- Updates instantly as questions are edited
- Fully functional survey rendering
- Interactive inputs (can select answers)

**Survey Publishing**:
- Generate unique survey link (simulated)
- Copy-to-clipboard functionality
- Modal confirmation with link display

### User Interactions and Flows

1. **Adding a Question**:
   - Click "Add Question" button
   - New question card appears at bottom
   - Default type: single choice with 2 empty options
   - Focus moves to question text input

2. **Editing a Question**:
   - Click on question text to edit
   - Change question type via dropdown
   - Modify options as needed

3. **Reordering Questions**:
   - Grab drag handle
   - Drag to new position
   - Drop to confirm

4. **Deleting a Question**:
   - Click trash icon
   - Question removed immediately (no confirmation for simplicity)

5. **Publishing Survey**:
   - Click "Publish" button
   - Modal appears with generated link
   - Click "Copy Link" to copy to clipboard
   - Close modal

### Data Handling

- Survey data stored in JavaScript array
- Each question object structure:
  ```javascript
  {
    id: string (uuid),
    type: 'single' | 'multiple' | 'fill' | 'rating',
    text: string,
    options: string[] (for choice types),
    ratingLabelLow: string,
    ratingLabelHigh: string
  }
  ```
- Auto-save to localStorage (optional enhancement)

### Edge Cases

- Empty survey (no questions): Show empty state in preview
- Question with no text: Use placeholder "Untitled question"
- Minimum 2 options for choice questions (prevent deleting below 2)
- Rating always has exactly 5 stars

## 4. Acceptance Criteria

### Visual Checkpoints

- [ ] Header displays title and action buttons correctly
- [ ] Editor panel shows question cards in vertical list
- [ ] Preview panel renders all questions in real-time
- [ ] Question cards have visible drag handle and type badge
- [ ] Delete button appears on card hover
- [ ] Add Question button has dashed border styling
- [ ] Drag feedback shows ghost element and valid drop zones
- [ ] Publish modal appears centered with backdrop

### Functional Checkpoints

- [ ] Can add new questions of any type
- [ ] Can delete questions
- [ ] Can drag and drop to reorder questions
- [ ] Can edit question text inline
- [ ] Can change question type
- [ ] Single choice shows radio buttons
- [ ] Multiple choice shows checkboxes
- [ ] Fill-in-blank shows textarea
- [ ] Rating shows 5 interactive stars
- [ ] Preview updates instantly on any edit
- [ ] Publish generates and displays a link
- [ ] Copy button copies link to clipboard

### Technical Checkpoints

- [ ] Single index.html file, no external dependencies except CDN
- [ ] All CSS inline in style tag
- [ ] All JavaScript inline in script tag
- [ ] No npm or build tools required
- [ ] Works in modern browsers (Chrome, Firefox, Safari, Edge)