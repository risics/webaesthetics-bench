# Virtual Classroom Platform - Specification

## 1. Project Overview
- **Project Name**: CollabSpace Virtual Classroom
- **Type**: Interactive web application (single HTML file)
- **Core Functionality**: Real-time collaboration interface with whiteboard, chat, screen sharing simulation, and recording controls
- **Target Users**: Educators, students, and remote teams conducting virtual sessions

## 2. UI/UX Specification

### Layout Structure
- **Header Bar**: Fixed top, 60px height - contains logo, session title, recording indicator, and controls
- **Main Content Area**: Three-column layout below header
  - **Left Panel** (250px): Participant list + Chat sidebar
  - **Center Panel** (flexible): Shared whiteboard canvas
  - **Right Panel** (300px): Screen sharing simulation area
- **Footer**: Minimal, 40px - contains connection status and quick actions
- **Responsive**: Stacks panels vertically on screens < 1024px

### Visual Design

#### Color Palette
- **Background Dark**: #0d1117 (deep space black)
- **Panel Background**: #161b22 (charcoal)
- **Card Surface**: #21262d (slate)
- **Border/Divider**: #30363d (graphite)
- **Primary Accent**: #58a6ff (electric blue)
- **Secondary Accent**: #3fb950 (success green)
- **Warning/Record**: #f85149 (coral red)
- **Text Primary**: #e6edf3 (off-white)
- **Text Secondary**: #8b949e (muted gray)
- **Text Muted**: #484f58 (dim gray)

#### Typography
- **Font Family**: 'Inter', system-ui, -apple-system, sans-serif
- **Header Title**: 18px, font-weight 600
- **Panel Headers**: 13px, font-weight 600, uppercase tracking 0.5px
- **Body Text**: 14px, font-weight 400
- **Small/Meta**: 12px, font-weight 400
- **Chat Messages**: 13px

#### Spacing System
- **Base Unit**: 8px
- **Panel Padding**: 16px
- **Element Gap**: 12px
- **Border Radius**: 8px (panels), 6px (buttons), 4px (inputs)

#### Visual Effects
- **Panel Shadows**: 0 4px 12px rgba(0,0,0,0.4)
- **Glow Effects**: Box-shadow with accent colors for active states
- **Animations**: 200ms ease-out for hover transitions, 300ms for panel toggles
- **Recording Pulse**: Continuous red pulse animation (1.5s infinite)
- **Participant Avatar Glow**: Soft colored ring based on user status

### Components

#### Header Bar
- Logo icon (SVG)
- Session title (editable on click)
- Recording status indicator with pulse animation
- Mute audio, Video off, End call buttons
- Participant count badge

#### Whiteboard Panel
- Canvas element (full panel size minus toolbar)
- Drawing toolbar (vertical, left side of canvas):
  - Pen tool (default selected)
  - Highlighter tool
  - Eraser tool
  - Color picker (6 preset colors + custom)
  - Stroke width slider (1-10px)
  - Clear canvas button
- Active tool indicator (glow effect)
- Cursor coordinates display (bottom-left of canvas)

#### Participant List
- Section header "PARTICIPANTS" with online count
- Scrollable list of participant cards:
  - Avatar (colored circle with initials)
  - Name
  - Role badge (Host/Student)
  - Status indicator (green dot = active)
  - Audio/video status icons
- Current user highlighted with border

#### Chat Panel
- Section header "CHAT"
- Messages container (scrollable, reversed order newest at bottom)
- Message bubbles with:
  - Sender name (colored by user)
  - Timestamp
  - Message text
  - Own messages right-aligned, others left-aligned
- Input field with send button
- Typing indicator

#### Screen Sharing Panel
- Simulation area with placeholder content
- Label "SCREEN SHARING" header
- Animated "Shared Screen" display area
- Video thumbnail strip (3 small previews)
- "Start Sharing" / "Stop Sharing" toggle button

#### Recording Indicator
- Pulsing red dot when recording
- Duration timer (MM:SS format)
- "Recording" label
- Stop recording button (visible when active)

## 3. Functionality Specification

### Core Features

#### Whiteboard Drawing
- Freehand drawing with mouse/touch
- Pen tool: solid strokes, configurable color and width
- Highlighter: semi-transparent strokes
- Eraser: removes drawn paths
- Color selection: 6 preset colors (white, red, blue, green, yellow, purple) + custom picker
- Stroke width: 1px to 10px via slider
- Clear all: Confirmation before clearing
- Touch support for mobile/tablet

#### Participant Management
- Display 4 simulated participants with realistic names
- Each has random avatar color
- Show who is speaking (animated ring)
- Show mute/video status

#### Chat System
- Send message on Enter key or button click
- Display sender, timestamp, message
- Auto-scroll to newest message
- Simulated responses from participants after delay
- Messages persist in session (sessionStorage)

#### Screen Sharing Simulation
- Toggle button to start/stop sharing
- Animated placeholder when sharing
- 3 rotating thumbnail previews
- Visual indicator when sharing is active

#### Recording Indicator
- Start/Stop recording toggle in header
- Real-time duration timer
- Pulsing animation when active
- Red dot indicator

### User Interactions
- Drawing: mousedown to start, mousemove to draw, mouseup to end
- Color picker: click to select preset or open custom picker
- Chat: type and send, receive simulated responses
- Panels: hover states, smooth transitions
- Recording: click to toggle with visual feedback

### Edge Cases
- Empty chat: Show "No messages yet" placeholder
- Long messages: Word wrap with max-width
- Drawing outside canvas: Cancel stroke
- Touch and mouse: Handle both input types
- Resize: Canvas redraws maintaining content

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme applied consistently across all panels
- [ ] Three-column layout visible on desktop
- [ ] Recording indicator pulses red when active
- [ ] Whiteboard toolbar clearly visible with all tools
- [ ] Participant avatars display with colored circles
- [ ] Chat bubbles properly aligned (own vs others)
- [ ] Screen sharing area shows animated content when active

### Functional Checkpoints
- [ ] Drawing works smoothly on whiteboard canvas
- [ ] Color picker changes pen color
- [ ] Stroke width slider adjusts line thickness
- [ ] Eraser removes content
- [ ] Clear canvas removes all drawings
- [ ] Chat messages can be sent and appear in chat
- [ ] Simulated chat responses appear after sending
- [ ] Screen sharing toggle changes visual state
- [ ] Recording timer increments every second
- [ ] All hover states and animations work

### Technical Checkpoints
- [ ] Single HTML file with inline CSS and JS
- [ ] No external dependencies except fonts
- [ ] Responsive behavior on window resize
- [ ] No console errors on load
- [ ] Touch drawing works on mobile/tablet