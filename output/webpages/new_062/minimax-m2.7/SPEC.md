# API Interface Testing Tool - Specification

## 1. Project Overview
- **Project Name**: API Workbench
- **Type**: Single-page web application (vanilla HTML/CSS/JS)
- **Core Functionality**: A comprehensive API testing tool with HTTP request builder, response viewer, collections, environment variables, history, and favorites
- **Target Users**: Developers and QA engineers testing REST APIs

## 2. UI/UX Specification

### Layout Structure
- **Header**: Fixed top bar with app logo, environment selector, and settings
- **Left Sidebar** (280px): Collections tree, History, Favorites tabs
- **Main Content Area**: Request builder and response viewer (split pane)
- **Right Panel** (300px, collapsible): Environment variables editor

### Visual Design

#### Color Palette
- **Background Dark**: #1a1a2e (main bg)
- **Background Medium**: #16213e (panels)
- **Background Light**: #0f3460 (cards, inputs)
- **Primary Accent**: #e94560 (buttons, active states)
- **Secondary Accent**: #00d9ff (highlights, links)
- **Success**: #00c853
- **Error**: #ff5252
- **Warning**: #ffc107
- **Text Primary**: #ffffff
- **Text Secondary**: #a0a0a0
- **Border**: #2a2a4a

#### Typography
- **Font Family**: 'JetBrains Mono', 'Fira Code', monospace (code), 'Inter', sans-serif (UI)
- **Headings**: 18px bold
- **Body**: 14px regular
- **Code**: 13px monospace

#### Spacing System
- Base unit: 8px
- Margins: 8px, 16px, 24px, 32px
- Padding: 8px, 12px, 16px
- Border radius: 6px

### Components

#### HTTP Method Selector
- Dropdown with color-coded methods: GET (green), POST (blue), PUT (orange), DELETE (red), PATCH (purple)
- Width: 120px

#### URL Input
- Full-width text input with placeholder
- Dark background (#0f3460)
- Send button (Primary accent, e94560)

#### Request Configuration Tabs
- Params (query parameters as key-value)
- Headers (key-value)
- Body (raw JSON, form-data, x-www-form-urlencoded)
- Auth (None, Bearer Token, Basic Auth)

#### Response Viewer
- Status code badge (colored by status type)
- Response time display
- Response size display
- Tabs: Pretty (formatted JSON), Raw, Headers
- Syntax highlighted JSON

#### Sidebar Tabs
- Collections: Folder structure for organizing requests
- History: Chronological list of sent requests
- Favorites: Starred requests for quick access

#### Environment Variables Panel
- Key-value pairs editor
- Variable substitution in URL ({{variable}})

## 3. Functionality Specification

### Core Features

#### HTTP Request Builder
- Support methods: GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS
- URL input with environment variable substitution
- Query parameters editor (key-value with enable/disable toggle)
- Headers editor (key-value with enable/disable toggle)
- Body editor with content-type selection
- Authentication helpers (Bearer token, Basic auth)

#### Response Viewer
- Display HTTP status code with description
- Show response time (ms) and size (bytes/KB)
- Pretty-print JSON with syntax highlighting
- Raw response view
- Response headers display
- Copy response functionality

#### Collections Management
- Create/rename/delete collections
- Create/rename/delete folders within collections
- Save requests to collections
- Drag-and-drop organization

#### Environment Variables
- Create multiple environments (Development, Staging, Production)
- Define variables per environment
- Quick environment switch in header
- Variable substitution in URLs, headers, and body

#### History
- Auto-save all sent requests
- Timestamp display
- Click to restore request
- Clear history option

#### Favorites
- Star/unstar requests
- Quick access from sidebar
- Persist in localStorage

### Data Handling
- All data stored in localStorage
- Collections, environments, history, favorites persisted
- No server communication (pure client-side)

## 4. Acceptance Criteria

1. User can select HTTP method and enter URL
2. User can add query parameters and headers
3. User can write JSON body for POST/PUT requests
4. User can send request and see response
5. Response displays status, time, size, and formatted body
6. User can create collections and save requests
7. User can create environments with variables
8. Variables are substituted in requests
9. History shows past requests
10. User can favorite requests for quick access
11. All UI interactions are smooth and responsive
12. Dark theme is consistently applied throughout
