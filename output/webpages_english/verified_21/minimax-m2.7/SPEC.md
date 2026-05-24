# Music Streaming System Player Page Specification

## 1. Project Overview

**Project Name:** Resonance - Collaborative Music Streaming Player
**Project Type:** Single-page web application (SPA)
**Core Functionality:** A music streaming player with waveform visualization, track search with autocomplete, time-synchronized lyrics, and collaborative playlist management
**Target Users:** Music enthusiasts who want to share and discover music with friends

## 2. UI/UX Specification

### Layout Structure

```
+------------------------------------------------------------------+
|  HEADER (Logo + Search Bar + User Avatar)                        |
+------------------------------------------------------------------+
|  MAIN CONTENT                                                     |
|  +----------------------------------------+  +-----------------+ |
|  |  NOW PLAYING SECTION                   |  |  PLAYLIST       | |
|  |  - Album Art (300x300)                 |  |  PANEL          | |
|  |  - Waveform Visualization              |  |                 | |
|  |  - Playback Controls                   |  |  - Track List   | |
|  |  - Track Info                          |  |  - Collaborators | |
|  +----------------------------------------+  |  - Add/Remove    | |
|  +----------------------------------------+  +-----------------+ |
|  |  LYRICS PANEL                          |                       |
|  |  - Time-synced lyrics display          |                       |
|  |  - Current line highlighting           |                       |
|  +----------------------------------------+------------------------|
+------------------------------------------------------------------+
|  FOOTER (Volume + Queue + Additional Controls)                    |
+------------------------------------------------------------------+
```

### Responsive Breakpoints
- **Desktop:** > 1200px (full layout as shown)
- **Tablet:** 768px - 1200px (playlist panel below player)
- **Mobile:** < 768px (single column, collapsible panels)

### Visual Design

#### Color Palette
- **Background Primary:** #0a0a0f (deep space black)
- **Background Secondary:** #14141f (dark navy)
- **Background Tertiary:** #1e1e2e (elevated surfaces)
- **Accent Primary:** #7c3aed (electric violet)
- **Accent Secondary:** #a855f7 (soft purple)
- **Accent Gradient:** linear-gradient(135deg, #7c3aed 0%, #ec4899 100%)
- **Text Primary:** #f8fafc (bright white)
- **Text Secondary:** #94a3b8 (muted slate)
- **Text Muted:** #64748b (dim slate)
- **Success:** #10b981 (emerald)
- **Warning:** #f59e0b (amber)
- **Error:** #ef4444 (red)
- **Waveform Active:** #7c3aed (violet)
- **Waveform Inactive:** #3f3f5a (dark purple-gray)
- **Lyrics Active:** #f8fafc with glow effect
- **Lyrics Inactive:** #64748b

#### Typography
- **Font Family Primary:** 'Space Grotesk', sans-serif (headings, UI elements)
- **Font Family Secondary:** 'DM Sans', sans-serif (body text, lyrics)
- **Font Family Mono:** 'JetBrains Mono', monospace (timestamps, technical info)

**Font Sizes:**
- Display/Logo: 28px, weight 700
- Heading 1 (Track Title): 24px, weight 600
- Heading 2 (Section Titles): 18px, weight 600
- Body Large: 16px, weight 400
- Body: 14px, weight 400
- Caption/Small: 12px, weight 400
- Lyrics Active: 20px, weight 500
- Lyrics Inactive: 16px, weight 400

#### Spacing System
- Base unit: 4px
- XS: 4px
- SM: 8px
- MD: 16px
- LG: 24px
- XL: 32px
- XXL: 48px
- Section gap: 24px
- Card padding: 20px
- Border radius (small): 8px
- Border radius (medium): 12px
- Border radius (large): 16px
- Border radius (pill): 9999px

#### Visual Effects
- **Glassmorphism:** background: rgba(20, 20, 31, 0.8); backdrop-filter: blur(20px);
- **Card Shadow:** 0 8px 32px rgba(0, 0, 0, 0.4)
- **Glow Effect:** 0 0 20px rgba(124, 58, 237, 0.5) (for active elements)
- **Waveform Glow:** filter: drop-shadow(0 0 8px rgba(124, 58, 237, 0.6))
- **Smooth Transitions:** all 0.3s cubic-bezier(0.4, 0, 0.2, 1)
- **Lyrics Scroll:** smooth scroll behavior
- **Hover Scale:** transform: scale(1.02) on cards
- **Active Scale:** transform: scale(0.98) on press

### Components

#### Header
- Logo: "RESONANCE" text with gradient, subtle pulse animation
- Search Bar: pill-shaped, 400px width, with search icon and clear button
- User Avatar: 40px circle with online indicator dot

#### Search Autocomplete Dropdown
- Max height: 320px, overflow scroll
- Each result: album art (48px), track name, artist name
- Hover state: background #1e1e2e
- Keyboard navigation support (arrow keys, enter to select)
- Loading spinner during search

#### Now Playing Card
- Album art: 300x300px, 16px border-radius, subtle shadow
- Reflection effect below art
- Track title: single line, ellipsis overflow
- Artist name: secondary text color
- Album name: muted text

#### Waveform Visualization
- Canvas element: 100% width, 80px height
- Bar count: 120 bars
- Bar width: 3px, gap: 2px
- Active bars: gradient fill with glow
- Inactive bars: solid dark color
- Progress indicator line: 2px, accent color
- Hover: shows time tooltip

#### Playback Controls
- Circular buttons: 56px (play/pause), 44px (others)
- Play/Pause: filled accent background
- Previous/Next: ghost buttons with border
- Shuffle/Repeat: toggle states (active = accent color)
- Progress bar: thin line with draggable handle
- Time display: current / total in mono font

#### Volume Control
- Horizontal slider: 100px width
- Volume icon that changes based on level (mute/low/medium/high)
- Click icon to toggle mute

#### Lyrics Panel
- Container: fixed height with overflow scroll
- Each line: centered, 16px padding vertical
- Active line: larger font, white color, glow, smooth transition
- Inactive lines: smaller, muted, opacity 0.6
- Auto-scroll to keep active line centered
- Click on line to seek to that timestamp

#### Playlist Panel
- Header: "Playlist" title + collaborator avatars (stacked)
- Add collaborator button: dashed border circle
- Track list: scrollable, each item 64px height
- Track item: album art (48px), info stack, duration, remove button
- Currently playing indicator: accent border left
- Hover: shows remove button
- Drag handle for reordering (visual only)
- Empty state: illustration + "Add tracks to get started"

#### Collaborator Avatars
- Size: 32px circles
- Stacked with -8px overlap
- Max visible: 4, then "+N" indicator
- Online indicator: green dot

#### Footer Bar
- Mini track info (when collapsed)
- Global play/pause
- Queue button with count badge

### Animations
- Album art rotation: 20s linear infinite (when playing)
- Pulse animation on play button
- Waveform bars: subtle idle animation
- Lyrics: smooth scroll transition 0.4s
- Modal: fade + scale in 0.2s
- Toast notifications: slide in from right

## 3. Functionality Specification

### Core Features

#### 3.1 Waveform Visualization
- Generate simulated waveform data (amplitudes 0-100)
- Render as canvas bars with rounded tops
- Animate progress based on currentTime
- Click on waveform to seek to position
- Hover shows time tooltip
- Real-time update during playback

#### 3.2 Track Search with Autocomplete
- Debounced input (300ms)
- Search through mock track database
- Display results with album art, title, artist
- Keyboard navigation (up/down arrows, enter to select)
- Loading state with skeleton
- No results state
- Recent searches (localStorage)

#### 3.3 Time-Synchronized Lyrics Display
- Parse LRC format lyrics with timestamps
- Auto-scroll to current line
- Highlight active line with animation
- Click line to seek to timestamp
- Smooth transition between lines
- Handle instrumental sections

#### 3.4 Collaborative Playlist Management
- Add tracks to playlist
- Remove tracks (with confirmation animation)
- Reorder tracks (drag-drop visual)
- Show current collaborators
- Add collaborator by name (mock)
- Remove collaborator (mock)
- Playlist persistence (localStorage)

### User Interactions
- Click track in playlist to play
- Click play/pause to toggle
- Click waveform to seek
- Drag progress bar to seek
- Click volume icon to mute/unmute
- Drag volume slider
- Click lyrics line to seek
- Click shuffle/repeat to toggle modes
- Hover playlist track to reveal remove button

### Data Handling
- Mock track database with 10+ tracks
- Mock lyrics database (LRC format)
- localStorage for playlist persistence
- localStorage for recent searches
- No backend required

### Edge Cases
- Empty playlist: show empty state with prompt
- No search results: show "No tracks found" message
- No lyrics available: show "Lyrics not available" placeholder
- Track not found: graceful fallback
- Very long lyrics: proper scrolling
- Very long track titles: ellipsis truncation
- Rapid seek operations: debounce

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with violet accent colors renders correctly
- [ ] Album art displays with reflection effect
- [ ] Waveform shows animated bars with gradient
- [ ] Lyrics panel scrolls smoothly
- [ ] Active lyric line is highlighted and glowing
- [ ] Playlist shows tracks with proper styling
- [ ] Collaborator avatars stack correctly
- [ ] All hover/active states work
- [ ] Responsive layout works on mobile/tablet

### Functional Checkpoints
- [ ] Search shows autocomplete dropdown
- [ ] Selecting track from search adds to playlist and plays
- [ ] Play/pause button toggles playback state
- [ ] Waveform reflects current playback position
- [ ] Clicking waveform seeks to position
- [ ] Lyrics highlight matches current time
- [ ] Clicking lyric line seeks to that time
- [ ] Adding track to playlist works
- [ ] Removing track from playlist works
- [ ] Playlist persists across page reload
- [ ] Volume control works
- [ ] Shuffle and repeat toggles work
- [ ] Progress bar is draggable
- [ ] Previous/next track navigation works
