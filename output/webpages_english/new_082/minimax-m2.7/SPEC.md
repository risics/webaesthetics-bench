# RSS Feed Reader - Specification

## Project Overview
- **Project name**: FeedFlow RSS Reader
- **Type**: Single-page web application
- **Core functionality**: A modern, visually rich RSS feed reader with feed management, grouping, article browsing, full-text reading, and read/unread tracking
- **Target users**: News enthusiasts, researchers, and anyone who wants to aggregate content from multiple sources

---

## UI/UX Specification

### Layout Structure

**Three-Column Layout**:
1. **Left Sidebar (260px)** - Feed source management and groups
2. **Center Panel (380px)** - Article list with previews
3. **Main Content Area (flexible)** - Full-text article reader

**Header Bar (52px)** - App title, search, and theme toggle

**Responsive Breakpoints**:
- Desktop: Full three-column layout (>1200px)
- Tablet: Two-column with collapsible sidebar (768px-1200px)
- Mobile: Single column with hamburger menu (<768px)

### Visual Design

**Color Palette - Dark Theme (Primary)**:
- Background Primary: `#0d1117` (deep space black)
- Background Secondary: `#161b22` (card surfaces)
- Background Tertiary: `#21262d` (elevated elements)
- Border Color: `#30363d`
- Text Primary: `#e6edf3`
- Text Secondary: `#8b949e`
- Text Muted: `#6e7681`
- Accent Primary: `#58a6ff` (bright blue)
- Accent Secondary: `#1f6feb` (deep blue)
- Accent Gradient: `linear-gradient(135deg, #58a6ff 0%, #a371f7 100%)` (blue to purple)
- Success: `#3fb950`
- Warning: `#d29922`
- Error: `#f85149`
- Unread Indicator: `#58a6ff`
- Read State: `#6e7681`

**Color Palette - Light Theme**:
- Background Primary: `#ffffff`
- Background Secondary: `#f6f8fa`
- Background Tertiary: `#eaeef2`
- Border Color: `#d0d7da`
- Text Primary: `#1f2328`
- Text Secondary: `#656d76`
- Text Muted: `#8c959f`
- Accent Primary: `#0969da`
- Accent Secondary: `#0550ae`

**Typography**:
- Font Family: `'IBM Plex Sans', -apple-system, BlinkMacSystemFont, sans-serif` (Google Fonts)
- Heading 1: 28px, weight 600
- Heading 2: 22px, weight 600
- Heading 3: 18px, weight 500
- Body: 15px, weight 400, line-height 1.6
- Small: 13px, weight 400
- Monospace: `'IBM Plex Mono', monospace` for URLs

**Spacing System**:
- Base unit: 4px
- XS: 4px
- SM: 8px
- MD: 16px
- LG: 24px
- XL: 32px
- XXL: 48px

**Visual Effects**:
- Card shadow (dark): `0 8px 24px rgba(0, 0, 0, 0.4)`
- Card shadow (light): `0 8px 24px rgba(0, 0, 0, 0.08)`
- Hover transition: `all 0.2s cubic-bezier(0.4, 0, 0.2, 1)`
- Border radius (small): 6px
- Border radius (medium): 10px
- Border radius (large): 16px

### Components

**1. Sidebar**
- App logo/title at top
- "Add Feed" button with plus icon
- Search/filter feeds input
- Grouped feed list with collapsible sections
- Each feed item shows: favicon, title, unread count badge
- Settings gear icon at bottom

**2. Article List**
- Article cards with:
  - Feed favicon (16px)
  - Feed name + time ago
  - Article title (bold, truncate at 2 lines)
  - Snippet preview (3 lines max, faded overflow)
  - Unread indicator dot (left edge)
- "Mark all as read" button at top
- Empty state illustration when no articles
- Loading skeleton animation

**3. Article Reader**
- Back button to close reader on mobile
- Article header with:
  - Feed name and favicon
  - Publication date
  - Original link button
- Article title (Heading 1)
- Full article content with proper typography
- Images with max-width: 100%
- "Mark as read/unread" toggle button
- "Open original" button

**4. Feed/Group Modals**
- Add Feed Modal: URL input, feed preview, group selection
- Add Group Modal: Name input
- Edit/Delete options for feeds and groups

**5. Component States**
- Default, Hover, Active, Focus for all interactive elements
- Loading spinners for async operations
- Disabled state with reduced opacity

---

## Functionality Specification

### Core Features

**1. Feed Source Management**
- Add RSS/Atom feed by URL
- Auto-detect feed title and favicon
- Parse and validate feed structure
- Edit feed title and group assignment
- Delete feed (with confirmation)
- Refresh individual feed or all feeds

**2. Feed Grouping**
- Create custom groups (e.g., "Tech News", "Blogs")
- Assign feeds to groups
- Collapse/expand group sections
- Reorder groups via drag indicator (visual only)

**3. Article List Browsing**
- Display articles from selected feed/group/all
- Sort by newest first
- Show unread count per feed/group
- Click to read article (marks as read)
- Pull-to-refresh gesture on mobile
- Infinite scroll with loading indicator

**4. Full-Text Article Reading**
- Extract article content from feed or fetch via CORS proxy
- Display formatted content with images
- Responsive typography
- Navigate to original article

**5. Read/Unread Status**
- Visual indicator for unread articles (blue dot)
- Click article to mark as read
- Manual toggle read/unread status
- "Mark all as read" for feed/group
- Persist read status in localStorage

**6. Data Persistence**
- Store feeds, groups, articles in localStorage
- Store read/unread status
- Store last refresh timestamp
- Auto-restore on page load

### User Interactions and Flows

**Adding a Feed**:
1. Click "Add Feed" button
2. Enter/paste feed URL
3. System fetches and parses feed
4. Preview shows feed title and article count
5. Select group (optional) and confirm
6. Feed appears in sidebar

**Reading Articles**:
1. Click feed/group in sidebar
2. Article list loads in center panel
3. Click article to open in main reader
4. Article auto-marks as read
5. Click toggle to change read status

### Data Handling

**Feed Storage Schema (localStorage)**:
```json
{
  "feeds": [
    {
      "id": "uuid",
      "url": "https://...",
      "title": "Feed Title",
      "favicon": "https://.../favicon.ico",
      "groupId": "uuid or null",
      "lastFetched": "ISO date",
      "articles": [...]
    }
  ],
  "groups": [
    {
      "id": "uuid",
      "name": "Group Name",
      "order": 0
    }
  ],
  "readStatus": {
    "articleId": true/false
  },
  "settings": {
    "theme": "dark|light"
  }
}
```

**Article Schema**:
```json
{
  "id": "uuid",
  "title": "Article Title",
  "link": "https://...",
  "content": "Full article HTML",
  "excerpt": "Short summary",
  "author": "Author Name",
  "date": "ISO date",
  "feedId": "feed uuid"
}
```

### Edge Cases
- Invalid URL: Show error message, don't add feed
- Feed fetch failure: Show error, offer retry
- Empty feed: Show "No articles" state
- CORS blocked feeds: Use proxy fallback
- Duplicate feed URL: Prevent addition, show warning
- Very long article titles: Truncate with ellipsis
- Missing article content: Show excerpt or "Read more"

---

## Acceptance Criteria

1. Three-column layout renders correctly with proper proportions
2. Dark/light theme toggle works and persists
3. Can add a feed by URL and see it in sidebar
4. Can create groups and assign feeds
5. Article list shows articles with proper preview
6. Clicking article opens full content in reader
7. Unread articles show blue indicator dot
8. Mark as read/unread persists after refresh
9. All data persists in localStorage
10. Responsive design works on mobile
11. Empty states display appropriately
12. Loading states show during fetch operations