# RSS Feed Reader - Specification

## 1. Project Overview
- **Project Name**: FeedFlow RSS Reader
- **Type**: Single-page web application
- **Core Functionality**: A modern RSS subscription reader with source management, article browsing, full-text reading, and read status tracking
- **Target Users**: Users who want to aggregate and read content from multiple RSS sources in one place

## 2. UI/UX Specification

### Layout Structure
- **Three-column layout**:
  - Left sidebar (280px): Feed groups and subscriptions
  - Middle panel (380px): Article list
  - Right panel (flex): Article content reader
- **Responsive**: On smaller screens, panels collapse to single-column with navigation

### Visual Design

#### Color Palette
- **Background**: `#0d1117` (deep space black)
- **Surface**: `#161b22` (card background)
- **Surface Elevated**: `#21262d` (hover states, active items)
- **Border**: `#30363d` (subtle borders)
- **Primary**: `#58a6ff` (links, active states)
- **Primary Hover**: `#79c0ff`
- **Accent**: `#f78166` (unread indicators, badges)
- **Success**: `#3fb950` (read status)
- **Text Primary**: `#e6edf3`
- **Text Secondary**: `#8b949e`
- **Text Muted**: `#6e7681`

#### Typography
- **Font Family**: `"SF Mono", "Fira Code", "JetBrains Mono", monospace` for UI elements
- **Reading Font**: `"Newsreader", "Georgia", serif` for article content
- **Heading sizes**: 24px (h1), 18px (h2), 15px (h3)
- **Body**: 14px
- **Small/Meta**: 12px

#### Spacing System
- Base unit: 8px
- Padding: 8px, 12px, 16px, 24px
- Border radius: 6px (small), 8px (medium), 12px (large)

#### Visual Effects
- Box shadows: `0 2px 8px rgba(0,0,0,0.3)` for elevated surfaces
- Transitions: 200ms ease for interactions
- Scrollbar: Custom styled to match theme
- Unread indicator: Left border accent `#f78166`

### Components

#### Left Sidebar - Feed Management
- **Header**: "Subscriptions" title + Add button
- **Groups**: Collapsible group headers with folder icon, item count badge
- **Feed Items**: Feed name with favicon, unread count badge
- **States**: Default, hover (`#21262d`), active (`#58a6ff` left border)
- **Add Feed Modal**: URL input, group selector, fetch button

#### Middle Panel - Article List
- **Header**: Current feed/group name, article count, filter dropdown
- **Article Cards**:
  - Feed favicon + name (top left)
  - Article title (bold, truncated to 2 lines)
  - Summary snippet (3 lines max)
  - Date + read time estimate (bottom)
  - Unread dot indicator
- **States**: Default, hover (elevated), selected (border highlight)
- **Empty State**: Illustration + "No articles" message

#### Right Panel - Article Reader
- **Header**: Article title, source, publish date, action buttons (mark read/unread, open original, share)
- **Content Area**: Full article text with proper typography, images, links
- **Empty State**: "Select an article to read" message

#### Top Bar
- Search input with icon
- Theme toggle (light/dark)
- Settings gear icon

## 3. Functionality Specification

### Core Features

#### Feed Subscription Management
- Add RSS feed by URL
- Auto-detect feed metadata (title, favicon, description)
- Create custom groups/folders
- Rename and delete feeds
- Drag to reorder feeds in groups
- OPML import/export (future enhancement)

#### Article Browsing
- Fetch and parse RSS/Atom feeds
- Display articles sorted by date (newest first)
- Filter by: All, Unread, Starred
- Search within articles
- Infinite scroll or pagination
- Pull-to-refresh gesture

#### Article Reading
- Full-text content display
- Estimated reading time
- Progress indicator for long articles
- Scroll position memory
- Open original article link

#### Read Status Management
- Automatic mark as read when opened
- Manual mark read/unread
- Global "mark all as read" per feed/group
- Visual distinction between read/unread articles
- Persist read status in localStorage

### User Interactions
- Click feed → load articles in middle panel
- Click article → display in reader panel
- Double-click article → mark as read
- Right-click feed → context menu (refresh, delete)
- Keyboard shortcuts:
  - `j/k` - Navigate articles
  - `o` or `Enter` - Open article
  - `m` - Toggle read status
  - `g` - Go to feed
  - `?` - Show shortcuts

### Data Handling
- All data stored in localStorage
- Feed cache with 15-minute refresh interval
- Automatic cleanup of articles older than 30 days
- Demo feeds pre-populated for testing

### Edge Cases
- Invalid RSS URL: Show error toast, don't save
- Network failure: Show cached content with "offline" indicator
- Empty feed: Show "No articles found" state
- Long content: Truncate with "Read more" option
- Missing favicon: Use default globe icon

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with specified color palette applied
- [ ] Three-column layout renders correctly
- [ ] Feed list shows with icons and unread badges
- [ ] Article cards display title, snippet, meta info
- [ ] Article reader shows full content with proper typography
- [ ] Unread articles have accent indicator
- [ ] Hover and active states work smoothly

### Functional Checkpoints
- [ ] Can add new RSS feed via URL
- [ ] Can create and assign feeds to groups
- [ ] Can browse and select articles
- [ ] Can read full article content
- [ ] Read status persists across sessions
- [ ] Can mark articles as read/unread
- [ ] Search filters articles correctly
- [ ] Keyboard navigation works

### Demo Data
Pre-populate with these RSS feeds:
1. BBC News - http://feeds.bbci.co.uk/news/rss.xml
2. TechCrunch - https://techcrunch.com/feed/
3. Smashing Magazine - https://www.smashingmagazine.com/feed/
