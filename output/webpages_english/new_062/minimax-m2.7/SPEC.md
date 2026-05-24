# API Workbench - Specification Document

## 1. Project Overview

**Project Name**: API Workbench
**Project Type**: Single-page web application (vanilla HTML/CSS/JS)
**Core Functionality**: A professional API interface testing tool featuring HTTP request configuration, response viewing, collection/environment management, and history/favorites functionality
**Target Users**: API developers, QA engineers, and backend developers

## 2. UI/UX Specification

### Layout Structure

**Overall Layout**: Three-column responsive layout
- Left Sidebar (280px): Collections & History navigation
- Main Content (flexible): Request configuration and response viewer
- Right Panel (320px, collapsible): Environment variables and quick settings

**Header Bar** (60px height):
- Logo and app title on left
- Import/Export buttons on right
- Collapse sidebar toggle

### Visual Design

**Color Palette**:
- Primary Background: `#0d1117` (deep dark blue-black)
- Secondary Background: `#161b22` (card backgrounds)
- Tertiary Background: `#21262d` (input fields, hover states)
- Primary Accent: `#58a6ff` (links, active states, primary buttons)
- Success Green: `#3fb950` (2xx status codes)
- Warning Orange: `#d29922` (3xx status codes)
- Error Red: `#f85149` (4xx/5xx status codes)
- Text Primary: `#e6edf3`
- Text Secondary: `#8b949e`
- Text Muted: `#6e7681`
- Border Color: `#30363d`

**Typography**:
- Font Family: `'JetBrains Mono', 'Fira Code', 'SF Mono', monospace` for code/inputs
- UI Font: `'Inter', -apple-system, BlinkMacSystemFont, sans-serif`
- Heading Large: 20px, weight 600
- Heading Medium: 14px, weight 600
- Body Text: 13px, weight 400
- Code Text: 12px

**Spacing System**:
- Base unit: 4px
- XS: 4px, SM: 8px, MD: 16px, LG: 24px, XL: 32px
- Border radius: 6px (buttons), 8px (cards), 12px (panels)

**Visual Effects**:
- Card shadows: `0 1px 3px rgba(0,0,0,0.3)`
- Focus glow: `0 0 0 2px rgba(88,166,255,0.3)`
- Transitions: 150ms ease-out for all interactions
- Subtle gradient overlays on headers

### Components

**Method Selector Dropdown**:
- GET (green badge), POST (blue), PUT (orange), DELETE (red), PATCH (purple)
- Pill-shaped badges with method-specific colors
- States: default, hover (lighten 10%), active (darken 5%)

**URL Input Bar**:
- Full-width input with placeholder "Enter request URL"
- Send button (primary accent color) with loading spinner
- States: default, focus (blue glow border), sending (spinner animation)

**Tab System**:
- Horizontal tabs: Params, Headers, Body, Auth
- Active tab: accent color underline, bright text
- Inactive: muted text
- Badge count for params/headers

**Key-Value Editor** (for params, headers):
- Two-column layout (key | value)
- Checkbox to enable/disable each row
- Add row button at bottom
- Delete button on hover
- Empty state message when no items

**Body Editor**:
- Tab selector: none, form-data, x-www-form-urlencoded, raw, binary
- Syntax-highlighted textarea for raw JSON/XML
- Line numbers (subtle gray)

**Response Panel**:
- Status badge with code and text (color-coded)
- Response time in ms, response size in KB
- Tabs: Body, Headers, Cookies
- JSON tree view with collapsible nodes
- Copy button for response body

**Collections Tree**:
- Expandable folder structure
- Right-click context menu (rename, delete, duplicate)
- Drag-and-drop reordering
- Star icon for favorites
- Request method badge next to name

**History List**:
- Chronological list with date separators
- Method badge, URL preview (truncated), timestamp
- Hover reveals delete and favorite actions
- Infinite scroll with virtual scrolling

**Environment Panel**:
- Dropdown selector for active environment
- Add/Edit/Delete environments modal
- Key-value variable list with current value preview
- Variable highlighting in URL (e.g., {{base_url}})

**Buttons**:
- Primary: accent bg, white text, 6px radius
- Secondary: transparent, border, muted text
- Ghost: no border, hover reveals bg
- Icon buttons: 32x32px, centered icon

## 3. Functionality Specification

### Core Features

**HTTP Request Engine**:
- Methods: GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS
- Automatic URL encoding for query parameters
- Request timeout configuration (default 30s)
- Follow redirects option
- SSL verification toggle

**Request Configuration**:
- Query parameters with key-value editor
- Headers with key-value editor
- Body types: none, form-data, x-www-form-urlencoded, raw (JSON/XML/Text)
- Authentication: None, Bearer Token, Basic Auth, API Key

**Response Handling**:
- Parse and format JSON responses with syntax highlighting
- Display response headers in key-value table
- Show timing breakdown (DNS, TCP, TTFB, Download)
- Auto-detect content type and format appropriately
- Binary response download option

**Collection Management**:
- Create/rename/delete collections (folders)
- Create/rename/delete requests within collections
- Move requests between collections via drag-drop
- Export/import collections as JSON
- Persist to localStorage

**Environment Variables**:
- Multiple environments (Development, Staging, Production, Custom)
- Global variables available in all environments
- Environment-specific variable override
- Variable substitution in URL, headers, and body using {{variable}} syntax
- Secure storage for sensitive values

**History Management**:
- Auto-save all sent requests with timestamp
- Search history by URL or method
- Filter by status code range
- Clear history option
- Favorite any history item to save permanently

### User Interactions and Flows

**Send Request Flow**:
1. User selects HTTP method from dropdown
2. User enters URL (with optional {{variables}})
3. User configures params/headers/body as needed
4. User clicks Send button
5. Loading state shown, button shows spinner
6. On complete: status badge updates, response body populates
7. Request auto-saved to history

**Save to Collection Flow**:
1. User configures a request
2. User clicks "Save" icon in request bar
3. Modal appears: select collection, enter request name
4. Request saved and appears in collection tree

**Variable Substitution Flow**:
1. User opens environment panel
2. User selects or creates environment
3. User adds key-value pairs
4. Variables auto-replaced in requests when environment is active
5. Unresolved variables shown in warning color

### Data Handling

**Local Storage Schema**:
```
api_workbench:
  - collections: Array of collection objects
  - environments: Array of environment objects
  - activeEnvironment: string (environment ID)
  - history: Array of history items (max 100)
  - favorites: Array of favorite request IDs
  - settings: object with user preferences
```

**Request Object Schema**:
```json
{
  "id": "uuid",
  "name": "string",
  "method": "GET|POST|...",
  "url": "string",
  "params": [{"key": "", "value": "", "enabled": true}],
  "headers": [{"key": "", "value": "", "enabled": true}],
  "body": {"type": "none|raw|form-data", "content": ""},
  "auth": {"type": "none|bearer|basic|apikey", "config": {}},
  "collectionId": "uuid|null"
}
```

### Edge Cases

- Empty URL: show validation error, prevent send
- Invalid JSON body: highlight error, allow send anyway
- Network error: show error state with retry button
- Large response (>5MB): show truncation warning, offer download
- Timeout: show timeout message with duration
- Invalid variable syntax: highlight unresolved variables

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme renders correctly with specified colors
- [ ] All three columns display and are resizable/collapsible
- [ ] Method badges show correct colors
- [ ] JSON responses are syntax highlighted
- [ ] Status codes are color-coded correctly
- [ ] Tab switching is smooth with proper underline animation

### Functional Checkpoints
- [ ] Can send GET request and see response
- [ ] Can send POST request with JSON body
- [ ] Query parameters are properly appended to URL
- [ ] Headers are sent with request
- [ ] Environment variables are substituted correctly
- [ ] Collections persist after page reload
- [ ] History items are saved and displayable
- [ ] Favorites can be toggled and persist
- [ ] Import/export of collections works
- [ ] Response time and size display correctly

### Performance Checkpoints
- [ ] Initial page load under 2 seconds
- [ ] Request sending shows loading state immediately
- [ ] Large JSON responses render without freezing
- [ ] Sidebar scrolling is smooth with 100+ items