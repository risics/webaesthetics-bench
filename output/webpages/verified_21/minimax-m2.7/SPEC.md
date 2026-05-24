# Music Streaming Player - Specification

## 1. Project Overview

- **Project Name**: SonicWave Music Player
- **Type**: Single-page music streaming web application
- **Core Functionality**: A premium music player with waveform visualization, intelligent search, synchronized lyrics, and collaborative playlist features
- **Target Users**: Music enthusiasts who want a visually immersive and socially interactive listening experience

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────┐
│  HEADER: Logo + Search Bar + User Profile              │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  MAIN CONTENT AREA                                      │
│  ┌─────────────────────────────────────────────────┐   │
│  │  NOW PLAYING SECTION                            │   │
│  │  - Album Art (centered, large)                   │   │
│  │  - Track Title + Artist                          │   │
│  │  - Waveform Visualization (full width)           │   │
│  │  - Progress Bar + Time Display                   │   │
│  │  - Playback Controls                             │   │
│  │  - Volume Control                                 │   │
│  └─────────────────────────────────────────────────┘   │
│                                                         │
│  ┌──────────────────────┐ ┌────────────────────────┐   │
│  │  LYRICS PANEL        │ │  PLAYLIST PANEL       │   │
│  │  - Time-synced lyrics│ │  - Collaborative list │   │
│  │  - Auto-scroll       │ │  - Add/remove tracks  │   │
│  │  - Highlight current │ │  - Drag to reorder    │   │
│  └──────────────────────┘ └────────────────────────┘   │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Responsive Breakpoints
- Desktop: > 1200px (3-column layout)
- Tablet: 768px - 1200px (2-column layout)
- Mobile: < 768px (stacked layout)

### Visual Design

**Color Palette**
- Background Primary: `#0a0a0f` (deep space black)
- Background Secondary: `#12121a` (midnight blue-black)
- Background Tertiary: `#1a1a24` (dark slate)
- Accent Primary: `#00d4ff` (electric cyan)
- Accent Secondary: `#ff3366` (hot pink)
- Accent Gradient: `linear-gradient(135deg, #00d4ff 0%, #ff3366 100%)`
- Text Primary: `#ffffff`
- Text Secondary: `#8888aa` (muted lavender)
- Text Tertiary: `#555566`
- Success: `#00ff88` (neon green)
- Warning: `#ffaa00`
- Waveform Active: `#00d4ff`
- Waveform Inactive: `#333344`

**Typography**
- Font Family Primary: `'Inter', -apple-system, BlinkMacSystemFont, sans-serif`
- Font Family Display: `'Space Grotesk', monospace` (for numbers/timestamps)
- Heading 1: 32px, 700 weight
- Heading 2: 24px, 600 weight
- Heading 3: 18px, 600 weight
- Body: 14px, 400 weight
- Small: 12px, 400 weight
- Micro: 10px, 500 weight (timestamps)

**Spacing System**
- Base unit: 4px
- xs: 4px
- sm: 8px
- md: 16px
- lg: 24px
- xl: 32px
- xxl: 48px

**Visual Effects**
- Card shadows: `0 8px 32px rgba(0, 0, 0, 0.4)`
- Glow effect: `0 0 20px rgba(0, 212, 255, 0.3)`
- Border radius: 12px (cards), 8px (buttons), 4px (small elements)
- Transitions: 300ms cubic-bezier(0.4, 0, 0.2, 1)
- Waveform animation: continuous subtle pulse

### Components

**Header**
- Logo: "SonicWave" text with gradient
- Search bar: pill-shaped, magnifying glass icon, dropdown autocomplete
- User avatar: circular, 40px

**Album Art Display**
- Size: 320px x 320px on desktop, 240px on mobile
- Border radius: 16px
- Box shadow: `0 16px 48px rgba(0, 0, 0, 0.6)`
- Subtle glow animation on play

**Waveform Visualization**
- Canvas-based rendering
- 100 bars across the width
- Bar width: 3px, gap: 2px
- Height responds to audio frequency data
- Gradient fill from cyan to pink
- Progress overlay showing played portion

**Playback Controls**
- Previous: skip-backward icon
- Play/Pause: large central button (56px)
- Next: skip-forward icon
- Shuffle: curved arrows icon
- Repeat: loop icon (states: off, all, one)
- Button hover: scale 1.1 + glow

**Progress Bar**
- Height: 6px (expands to 8px on hover)
- Track color: `#333344`
- Progress color: gradient
- Draggable handle: 14px circle
- Time display: current / total

**Volume Control**
- Vertical slider style
- Speaker icon with levels (muted, low, medium, high)
- Click icon to toggle mute

**Lyrics Panel**
- Max height: 400px
- Scrollable container
- Each line: centered, 16px
- Current line: accent color, scale 1.05
- Auto-scroll to center current line
- Smooth scroll animation

**Playlist Panel**
- Track items: 64px thumbnail + title + artist + duration
- Hover: highlight background
- Currently playing: accent border left
- Remove button: appears on hover
- Add track button: floating action style
- Drag handle for reordering

**Search Autocomplete**
- Appears below search input
- Max 6 suggestions
- Shows track title + artist
- Keyboard navigation (up/down/enter)
- Highlight matching text

## 3. Functionality Specification

### Core Features

**Audio Playback**
- Play/Pause toggle
- Previous/Next track navigation
- Seek by clicking waveform or progress bar
- Volume control (0-100%)
- Shuffle mode
- Repeat modes: off, repeat all, repeat one

**Waveform Visualization**
- Real-time audio frequency visualization
- Click to seek to specific position
- Shows playback progress overlay
- Smooth animation at 60fps

**Search with Autocomplete**
- Debounced search (300ms delay)
- Searches track title and artist
- Shows max 6 results
- Keyboard navigation support
- Click or Enter to play selected track

**Time-Synced Lyrics**
- LRC format parser
- Auto-scroll to current line
- Highlight current line
- Smooth scroll animation
- Manual scroll override (pauses auto-scroll)

**Collaborative Playlist**
- Add tracks to playlist
- Remove tracks (with confirmation)
- Reorder tracks via drag and drop
- Display track metadata (title, artist, duration)
- Persist playlist to localStorage
- Visual indicator for current track

### User Interactions
- Click waveform → seek to position
- Drag progress bar → seek to position
- Click volume icon → toggle mute
- Drag volume slider → adjust volume
- Click search result → play track
- Click playlist track → play track
- Drag playlist track → reorder
- Hover playlist track → show remove button

### Data Handling
- Demo tracks: hardcoded array of track objects
- Track object: { id, title, artist, album, duration, albumArt, audioUrl, lyrics }
- Playlist: stored in localStorage
- Search: client-side filtering

### Edge Cases
- Empty search results: show "No tracks found"
- No lyrics: show "No lyrics available"
- Empty playlist: show "Add tracks to your playlist"
- Audio load error: show error state, skip to next
- Long track titles: truncate with ellipsis

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with cyan/pink accent colors renders correctly
- [ ] Album art displays with proper shadow and glow
- [ ] Waveform visualization animates smoothly
- [ ] Lyrics auto-scroll and highlight current line
- [ ] Playlist items show proper hover states
- [ ] Search autocomplete appears with results
- [ ] All buttons have hover/active states

### Functional Checkpoints
- [ ] Audio plays when play button clicked
- [ ] Waveform responds to audio in real-time
- [ ] Clicking waveform seeks to position
- [ ] Search filters tracks correctly
- [ ] Selecting search result plays track
- [ ] Lyrics scroll to current time
- [ ] Playlist tracks can be reordered
- [ ] Playlist persists after refresh
- [ ] Volume control works
- [ ] Shuffle and repeat modes function

### Demo Tracks
Include 3 demo tracks with:
- Valid audio URLs (using placeholder or royalty-free sources)
- Album artwork URLs
- Time-synced LRC lyrics
