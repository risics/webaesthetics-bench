# Virtual Classroom Platform - Online Collaboration Page

## 1. Project Overview

**Project Name:** VirtualClass Live
**Type:** Single-page web application (HTML/CSS/JS)
**Core Functionality:** A virtual classroom collaboration interface featuring real-time whiteboard drawing, participant management with chat, simulated screen sharing, and recording controls.
**Target Users:** Students, teachers, and educational institutions conducting online classes

---

## 2. UI/UX Specification

### Layout Structure

```
+----------------------------------------------------------+
|  Header Bar (60px)                                        |
|  [Logo] VirtualClass Live    [Participants] [Recording]  |
+----------------------------------------------------------+
|  Main Content Area                                        |
|  +---------------------------+  +----------------------+ |
|  |                           |  |   Right Sidebar      | |
|  |   Main Canvas Area       |  |   (300px width)      | |
|  |   (Whiteboard +          |  |   +----------------+ | |
|  |    Screen Share overlay) |  |   | Participants   | | |
|  |                           |  |   | Tab            | | |
|  |                           |  |   +----------------+ | |
|  |                           |  |   | Chat Tab       | | |
|  |                           |  |   +----------------+ | |
|  +---------------------------+  +----------------------+ |
+----------------------------------------------------------+
|  Toolbar (50px) - Drawing tools, colors, actions         |
+----------------------------------------------------------+
```

### Responsive Breakpoints
- Desktop: >= 1200px (full layout)
- Tablet: 768px - 1199px (collapsible sidebar)
- Mobile: < 768px (stacked layout, drawer navigation)

### Visual Design

**Color Palette:**
- Primary Background: #0a0a0f (deep space black)
- Secondary Background: #12121a (panel dark)
- Tertiary Background: #1a1a25 (card surface)
- Primary Accent: #7c3aed (electric violet)
- Secondary Accent: #06b6d4 (cyan glow)
- Success/Recording: #ef4444 (crimson pulse)
- Text Primary: #f8fafc (snow white)
- Text Secondary: #94a3b8 (slate gray)
- Border/Divider: #2d2d3d (muted purple-gray)
- Whiteboard: #ffffff
- Chat Incoming: #7c3aed20
- Chat Outgoing: #06b6d420

**Typography:**
- Font Family: 'Inter', system-ui, -apple-system, sans-serif
- Header Title: 20px, weight 600
- Section Headers: 14px, weight 600, letter-spacing 0.5px
- Body Text: 14px, weight 400
- Small/Meta: 12px, weight 400
- Chat Messages: 13px, weight 400

**Spacing System:**
- Base unit: 4px
- Component padding: 12px - 16px
- Section gaps: 16px - 24px
- Border radius: 8px (cards), 6px (buttons), 4px (inputs)

**Visual Effects:**
- Glassmorphism panels: backdrop-filter blur(12px)
- Subtle glow on active elements: box-shadow with accent color
- Recording indicator: pulsing red dot animation (1.5s ease-in-out infinite)
- Smooth transitions: 200ms ease for all interactive states
- Canvas shadows: inset 0 2px 10px rgba(0,0,0,0.3)

### Components

**Header Bar:**
- Logo with subtle gradient text effect
- "VirtualClass Live" title
- Participant count badge (pill shape)
- Recording status indicator with pulsing dot

**Main Canvas Area:**
- White background (#ffffff) with subtle shadow
- Canvas element for drawing (HTML5 Canvas API)
- Screen share overlay (positioned absolute, toggleable visibility)
- Screen share shows a simulated browser window mockup

**Right Sidebar (300px):**
- Tab switcher: Participants | Chat
- Tab indicator with sliding animation

**Participants Tab:**
- Participant list with avatars
- Avatar: circle with initials, gradient background
- Role badge (Teacher/Student) with colored indicator
- Online status dot (green for active)
- "You" indicator for current user

**Chat Tab:**
- Message list (scrollable, max-height calc)
- Message bubbles with sender name, timestamp
- Different background for own vs others' messages
- Input field with send button
- Auto-scroll to bottom on new message

**Toolbar:**
- Tool buttons: Pen, Eraser, Text, Shapes (Rectangle, Circle, Line)
- Color picker: 8 preset colors + custom color input
- Stroke width slider (1-10px)
- Clear canvas button
- Undo button
- Screen share toggle button

**Button States:**
- Default: semi-transparent background
- Hover: background lightens, subtle glow
- Active/Selected: accent color background, stronger glow
- Disabled: 50% opacity, no pointer events

---

## 3. Functionality Specification

### Core Features

**1. Shared Whiteboard Drawing**
- Freehand drawing with mouse/touch
- Tool selection: Pen, Eraser, Text, Rectangle, Circle, Line
- Color selection with 8 preset colors + custom picker
- Stroke width adjustment (1-10px)
- Clear canvas functionality
- Undo last action (maintain action history stack)
- Real-time drawing rendered on HTML5 Canvas

**2. Participant List**
- Display 4-5 mock participants with names, avatars, roles
- Current user marked with "You" badge
- Teacher role shown with special indicator
- Online status indication
- Participant count in header badge

**3. Chat System**
- Text input for sending messages
- Display sender name, message content, timestamp
- Auto-generate realistic mock messages periodically
- Different styling for own vs received messages
- Auto-scroll to latest message
- Enter key to send message

**4. Screen Area Sharing Simulation**
- Toggle button to show/hide screen share overlay
- Mock browser window design with address bar
- "Shared Screen" label in corner
- Smooth fade in/out transition (300ms)
- Screen share shows content placeholder

**5. Recording Status Indicator**
- Pulsing red dot animation when recording
- "Recording" / "Not Recording" text label
- Click to toggle recording state (visual only)
- Recording duration timer (starts when recording)

### User Interactions and Flows

1. **Drawing Flow:**
   - Select tool → Choose color → Adjust stroke → Draw on canvas
   - Eraser removes drawn content
   - Undo reverses last action
   - Clear removes all content

2. **Chat Flow:**
   - Type message in input → Press Enter or click Send
   - Message appears in chat list with timestamp
   - Auto-scroll to new message
   - Receive simulated responses periodically

3. **Screen Share Flow:**
   - Click screen share button in toolbar
   - Overlay appears over canvas with fade animation
   - Click again to hide

4. **Recording Flow:**
   - Click recording indicator in header
   - State toggles between recording/not recording
   - Timer displays elapsed time when recording

### Data Handling
- All data stored in JavaScript memory (no persistence)
- Canvas drawings stored as drawing actions array for undo
- Chat messages stored in messages array
- Participant data as static mock array

### Edge Cases
- Empty chat: Show placeholder "No messages yet"
- Long messages: Word wrap with max-width
- Canvas resize: Maintain aspect ratio and content
- Rapid tool switching: Cancel pending draw operations

---

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with purple/cyan accents applied correctly
- [ ] Glassmorphism effect visible on sidebar
- [ ] Recording indicator pulses with red dot animation
- [ ] Tab switching has sliding indicator animation
- [ ] Toolbar buttons show hover/active states
- [ ] Chat bubbles have distinct own vs others styling

### Functional Checkpoints
- [ ] Can draw on canvas with pen tool
- [ ] Can erase content with eraser tool
- [ ] Color picker changes pen color
- [ ] Stroke slider adjusts line width
- [ ] Clear button removes all canvas content
- [ ] Undo reverses last drawing action
- [ ] Screen share overlay toggles visibility
- [ ] Recording state toggles and shows timer
- [ ] Chat messages can be sent and appear in list
- [ ] Participants list shows all mock participants
- [ ] Tab switching works between Participants/Chat

### Technical Checkpoints
- [ ] Single HTML file with all CSS/JS inline
- [ ] No external dependencies except CDN fonts
- [ ] No console errors on page load
- [ ] Responsive behavior on window resize
- [ ] Canvas maintains drawing after tool switch
