# API Debugger - Specification

## 1. Project Overview

**Project Name:** API Debugger
**Type:** Single-page web application (API debugging tool)
**Core Functionality:** A lightweight, browser-based HTTP client for testing and debugging APIs with request history, parameter editing, and response visualization.
**Target Users:** Developers, QA engineers, and anyone working with APIs

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────────────┐
│  Header: Logo + Title                                           │
├──────────────┬──────────────────────────────────────────────────┤
│              │  Request Panel (Top)                             │
│   History    │  ┌─────────────────────────────────────────────┐  │
│   Sidebar    │  │ Method Dropdown | URL Input | Send Button   │  │
│   (250px)    │  └─────────────────────────────────────────────┘  │
│              │  ┌─────────────────────────────────────────────┐  │
│   - Recent   │  │ Tabs: Params | Headers | Body | Auth       │  │
│     requests │  │                                             │  │
│   - Click    │  │ Tab Content Area                           │  │
│     to load  │  │                                             │  │
│              │  └─────────────────────────────────────────────┘  │
│              ├──────────────────────────────────────────────────┤
│              │  Response Panel (Bottom)                          │
│              │  ┌─────────────────────────────────────────────┐  │
│              │  │ Status | Time | Size                        │  │
│              │  │ Tabs: Body | Headers | Raw                  │  │
│              │  │                                             │  │
│              │  │ Response Content Area                       │  │
│              │  └─────────────────────────────────────────────┘  │
└──────────────┴──────────────────────────────────────────────────┘
```

### Responsive Breakpoints
- Desktop (>1024px): Full sidebar + main content layout
- Tablet (768-1024px): Collapsible sidebar
- Mobile (<768px): Full-width stacked layout, sidebar as overlay

### Visual Design

**Color Palette:**
- Background Primary: `#0d1117` (deep navy black)
- Background Secondary: `#161b22` (card backgrounds)
- Background Tertiary: `#21262d` (input fields, elevated surfaces)
- Border Color: `#30363d` (subtle borders)
- Text Primary: `#e6edf3` (main text)
- Text Secondary: `#8b949e` (muted text)
- Text Tertiary: `#6e7681` (placeholders)
- Accent Primary: `#58a6ff` (links, active states)
- Accent Success: `#3fb950` (2xx responses)
- Accent Warning: `#d29922` (3xx responses)
- Accent Error: `#f85149` (4xx/5xx responses)
- Accent Purple: `#a371f7` (Auth section accent)

**Typography:**
- Font Family: `'JetBrains Mono', 'Fira Code', monospace` for code/URLs
- Font Family: `'Inter', -apple-system, sans-serif` for UI text
- Header: 18px semi-bold
- Body: 14px regular
- Small/Labels: 12px medium
- Code/URLs: 13px regular monospace

**Spacing System:**
- Base unit: 4px
- XS: 4px
- SM: 8px
- MD: 16px
- LG: 24px
- XL: 32px

**Visual Effects:**
- Card shadow: `0 1px 3px rgba(0,0,0,0.3)`
- Focus ring: `0 0 0 2px #58a6ff40`
- Border radius: 6px (cards), 4px (inputs/buttons)
- Transitions: 150ms ease-out

### Components

**Method Dropdown:**
- Options: GET (green), POST (blue), PUT (orange), PATCH (purple), DELETE (red), OPTIONS (gray), HEAD (gray)
- Colored indicator dot matching response color coding

**URL Input:**
- Full-width input with monospace font
- Placeholder: "Enter request URL"
- Auto-prefix http:// if no protocol

**Send Button:**
- Primary blue background `#238636` → hover `#2ea043`
- Text: "Send" with arrow icon
- Loading state: spinner + "Sending..."
- Disabled when URL empty

**Tab Bar:**
- Horizontal tabs with bottom border indicator
- Active tab: accent blue text + blue bottom border (2px)
- Inactive: secondary text color
- Badge on Params/Headers showing count of filled items

**Key-Value Editor (Params/Headers):**
- Grid layout: Key input | Value input | Delete button
- Checkbox to enable/disable each row
- "Add new row" button at bottom
- Empty state: placeholder text

**Body Editor:**
- Content-type selector: JSON, Form Data, Raw, None
- Textarea with syntax highlighting for JSON
- Line numbers for JSON mode
- Format/Prettify button for JSON

**Auth Section:**
- Auth Type selector: None, Bearer Token, Basic Auth, API Key
- Dynamic fields based on type:
  - Bearer: Token input
  - Basic: Username + Password
  - API Key: Key name + Value + Add to: Header/Query
- Warning icon when auth is active

**Response Panel:**
- Status badge: colored by status code range
- Response time in ms
- Response size in KB
- Response tabs: Pretty (formatted JSON), Headers, Raw

**History Sidebar:**
- Grouped by date: "Today", "Yesterday", older dates
- Each item shows: Method badge + URL (truncated) + timestamp
- Hover: highlight background
- Click: load request into editor
- Delete button on hover
- Clear all button at top

## 3. Functionality Specification

### Core Features

**Request Building:**
- Select HTTP method from dropdown
- Enter URL with query parameter support
- Add/remove/edit query parameters via Params tab (synced with URL)
- Add/remove/edit headers via Headers tab
- Set request body via Body tab (POST/PUT/PATCH only)
- Configure authentication via Auth tab
- All changes reflect immediately in request preview

**Request Sending:**
- Send button triggers fetch() request
- CORS proxy support for cross-origin requests (use corsproxy.io or allorigins)
- Request timeout: 30 seconds
- Loading state with cancel option
- Error handling for network failures

**Response Display:**
- Parse JSON responses with syntax highlighting
- Display response headers in table format
- Show raw response text
- Calculate and display response time
- Calculate and display response size
- Handle binary responses (show size only)

**History Management:**
- Auto-save successful requests to history
- Store: method, URL, params, headers, body, auth, timestamp
- Persist in localStorage
- Maximum 100 entries (FIFO)
- Click to reload any history item
- Clear individual or all history

### User Interactions and Flows

1. **New Request Flow:**
   - User selects method → enters URL → configures params/headers/body/auth → clicks Send
   - Response appears below → request auto-saved to history

2. **History Recall Flow:**
   - User clicks history item → all fields populate → user can modify and re-send

3. **Edit Existing Flow:**
   - User modifies any parameter → tab indicator shows unsaved changes
   - Send updates history entry

### Data Handling

**localStorage Schema:**
```json
{
  "apiDebuggerHistory": [
    {
      "id": "uuid",
      "timestamp": 1234567890,
      "method": "GET",
      "url": "https://api.example.com/users",
      "params": [{"key": "page", "value": "1", "enabled": true}],
      "headers": [{"key": "Accept", "value": "application/json", "enabled": true}],
      "body": "",
      "bodyType": "none",
      "auth": {"type": "none"}
    }
  ]
}
```

### Edge Cases
- Empty URL: Disable send button
- Invalid URL: Show validation error
- CORS errors: Display helpful message with CORS proxy suggestion
- Timeout: Show timeout error after 30s
- Large responses: Truncate display at 1MB, show warning
- Invalid JSON in body: Show validation error before send
- No network: Show offline indicator

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme renders correctly with specified colors
- [ ] All tabs are clickable and switch content
- [ ] Method dropdown shows colored badges
- [ ] History sidebar scrolls independently
- [ ] Response syntax highlighting works for JSON
- [ ] Status badge shows correct color for status codes

### Functional Checkpoints
- [ ] Can send GET request and receive response
- [ ] Can send POST request with JSON body
- [ ] Query params sync with URL
- [ ] Headers can be added/removed/toggled
- [ ] Auth credentials are included in request
- [ ] History saves requests automatically
- [ ] History items can be clicked to load
- [ ] History persists after page refresh
- [ ] Clear history works correctly
- [ ] Response time and size are accurate
- [ ] JSON responses are formatted/pretty-printed

### Error Handling Checkpoints
- [ ] Empty URL shows disabled send button
- [ ] Invalid URL shows error message
- [ ] Network errors display helpful message
- [ ] CORS errors suggest solutions