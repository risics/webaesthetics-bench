# API Debug Tool - Specification

## 1. Project Overview

- **Project Name**: API Debug Tool
- **Type**: Single-page web application (lightweight API debugging tool)
- **Core Functionality**: A clean, intuitive interface for composing HTTP requests, managing request history, and viewing responses
- **Target Users**: Developers and QA engineers testing APIs

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────────┐
│  Header: Logo + Title                                        │
├──────────────┬──────────────────────────────────────────────┤
│              │  Request Panel                                │
│   History    │  ┌──────────────────────────────────────────┐ │
│   Sidebar    │  │ Method + URL Input + Send Button        │ │
│              │  ├──────────────────────────────────────────┤ │
│   (240px)    │  │ Tab: Params | Headers | Body | Auth     │ │
│              │  │                                          │ │
│              │  │ Key-Value Editor                         │ │
│              │  └──────────────────────────────────────────┤ │
│              ├──────────────────────────────────────────────┤
│              │  Response Panel                              │
│              │  ┌──────────────────────────────────────────┐ │
│              │  │ Status + Time + Size                     │ │
│              │  ├──────────────────────────────────────────┤ │
│              │  │ Tab: Body | Headers                       │ │
│              │  │                                          │ │
│              │  │ Response Content (JSON/Text viewer)     │ │
│              │  └──────────────────────────────────────────┘ │
└──────────────┴──────────────────────────────────────────────┘
```

- **Header**: 56px height, fixed top
- **Sidebar**: 240px width, fixed left, scrollable
- **Main Content**: Flexible width, vertical split between request and response
- **Responsive**: Sidebar collapses to overlay on screens < 768px

### Visual Design

#### Color Palette
- **Background Dark**: `#0d1117` (main background)
- **Background Card**: `#161b22` (panels, cards)
- **Background Elevated**: `#21262d` (inputs, hover states)
- **Border**: `#30363d`
- **Text Primary**: `#e6edf3`
- **Text Secondary**: `#8b949e`
- **Text Muted**: `#6e7681`
- **Accent Blue**: `#58a6ff` (links, active states)
- **Accent Green**: `#3fb950` (success, 2xx status)
- **Accent Orange**: `#d29922` (warning, 3xx status)
- **Accent Red**: `#f85149` (error, 4xx/5xx status)
- **Accent Purple**: `#a371f7` (auth highlights)

#### Typography
- **Font Family**: `'JetBrains Mono', 'Fira Code', 'SF Mono', monospace` for code
- **Font Family UI**: `-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif`
- **Header**: 18px, weight 600
- **Body**: 14px, weight 400
- **Code/Input**: 13px, monospace
- **Small/Label**: 12px

#### Spacing System
- **Base unit**: 8px
- **Padding small**: 8px
- **Padding medium**: 16px
- **Padding large**: 24px
- **Gap**: 12px
- **Border radius**: 6px

#### Visual Effects
- **Box shadow (cards)**: `0 1px 3px rgba(0,0,0,0.3)`
- **Transition**: `all 0.15s ease`
- **Scrollbar**: Custom styled, 8px width, rounded

### Components

#### URL Bar
- Method dropdown: colored by method (GET=green, POST=blue, PUT=orange, DELETE=red, etc.)
- URL input: full-width text input with placeholder
- Send button: prominent, accent blue background

#### Tab Navigation
- 4 tabs: Params, Headers, Body, Auth
- Active tab: accent blue underline
- Hover: background lighten

#### Key-Value Editor
- Each row: Checkbox | Key Input | Value Input | Delete Button
- Add row button at bottom
- Checkbox to enable/disable individual items

#### History Sidebar
- Search/filter input at top
- Each history item: Method badge + truncated URL + timestamp
- Click to load into request editor
- Delete button on hover
- Clear all button at bottom

#### Response Panel
- Status badge: colored by status code range
- Response time in ms
- Response size in KB
- Body tab: JSON syntax highlighting, auto-formatted
- Headers tab: key-value display
- Copy button for response body

## 3. Functionality Specification

### Core Features

#### HTTP Request Composition
- Support methods: GET, POST, PUT, PATCH, DELETE, HEAD, OPTIONS
- URL input with validation
- Query parameters editor (key-value with enable toggle)
- Headers editor (key-value with enable toggle)
- Body editor with content types:
  - JSON (with syntax highlighting)
  - Form URL-encoded
  - Multipart form-data
  - Raw text

#### Authentication
- No Auth
- Bearer Token
- Basic Auth (username/password)
- API Key (header or query param)

#### Request Sending
- Build request from all parameters
- Show loading state during request
- Handle timeouts (30 second default)
- Handle network errors gracefully

#### Response Handling
- Display HTTP status code with color coding
- Show response headers
- Parse and format JSON responses with syntax highlighting
- Display raw text for non-JSON responses
- Show response time and size
- Handle binary responses (show size only)

#### History Management
- Store last 50 requests in localStorage
- Each entry: method, url, headers, body, timestamp, response status
- Search/filter history by URL
- Click to restore full request
- Delete individual entries
- Clear all history

### User Interactions
- Tab switching: instant, no page reload
- Enable/disable params: checkbox toggle
- Add row: click button, new empty row appears
- Delete row: click X, row fades out
- Send request: click button or Ctrl+Enter
- Load from history: click item, form populated
- Copy response: click copy button, visual feedback

### Edge Cases
- Empty URL: show validation error, don't send
- Invalid JSON in body: show error indicator
- Request timeout: show timeout message
- Network error: show connection error message
- Large response (>1MB): truncate with warning
- CORS errors: show helpful message
- Empty response: show "No content" message

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme renders correctly with specified colors
- [ ] URL bar is prominent and accessible at top of request panel
- [ ] All 4 tabs (Params/Headers/Body/Auth) are visible and switch content
- [ ] Key-value rows can be added, edited, disabled, deleted
- [ ] History sidebar shows items with method badges
- [ ] Response panel shows status code with appropriate color
- [ ] JSON responses are syntax highlighted
- [ ] Loading spinner appears during request
- [ ] Error states are clearly communicated

### Functional Checkpoints
- [ ] Can compose and send GET request with query params
- [ ] Can compose and send POST request with JSON body
- [ ] Can add custom headers
- [ ] Bearer token auth adds Authorization header
- [ ] History saves requests to localStorage
- [ ] Can restore request from history
- [ ] Can delete individual history items
- [ ] Can clear all history
- [ ] Copy button copies response to clipboard
- [ ] Keyboard shortcut Ctrl+Enter sends request

### Browser Compatibility
- Modern browsers (Chrome, Firefox, Safari, Edge)
- ES6+ JavaScript features
- CSS Grid and Flexbox
