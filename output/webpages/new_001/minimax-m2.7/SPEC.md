# CRM Contact Management System - Specification

## 1. Project Overview

- **Project Name**: CRM Contact Manager
- **Type**: Single-page web application
- **Core Functionality**: A contact management interface with group filtering, view switching (list/card), CRUD operations, and a detail drawer
- **Target Users**: Sales teams, customer support, business professionals managing client relationships

## 2. UI/UX Specification

### Layout Structure

- **Header** (64px height)
  - Logo/App name on left
  - View toggle (list/card) on right
  - Search bar centered

- **Main Content Area** (flex row)
  - **Sidebar** (240px width, collapsible on mobile)
    - Group filter list with contact counts
    - "All Contacts" option
    - Custom groups (VIP, Pending, Active, etc.)
  - **Content Area** (flex-grow)
    - Toolbar: Add contact button, sort options, contact count
    - Contact list or card grid based on view mode

- **Detail Drawer** (400px width, slides from right)
  - Contact avatar, name, basic info
  - Detailed information sections
  - Action buttons (edit, delete)

### Responsive Breakpoints
- Desktop: > 1024px (full layout)
- Tablet: 768px - 1024px (sidebar collapsible)
- Mobile: < 768px (single column, drawer full-width)

### Visual Design

#### Color Palette
- **Primary**: #2563EB (royal blue)
- **Primary Dark**: #1D4ED8
- **Primary Light**: #3B82F6
- **Secondary**: #64748B (slate gray)
- **Accent**: #10B981 (emerald green)
- **Danger**: #EF4444 (red)
- **Warning**: #F59E0B (amber)
- **Background**: #F8FAFC (light gray-blue)
- **Surface**: #FFFFFF
- **Text Primary**: #1E293B
- **Text Secondary**: #64748B
- **Border**: #E2E8F0

#### Typography
- **Font Family**: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif
- **Headings**:
  - H1: 28px, 700 weight
  - H2: 22px, 600 weight
  - H3: 18px, 600 weight
- **Body**: 14px, 400 weight
- **Small**: 12px, 400 weight
- **Monospace**: 'JetBrains Mono', monospace (for IDs)

#### Spacing System
- Base unit: 4px
- XS: 4px
- SM: 8px
- MD: 16px
- LG: 24px
- XL: 32px
- 2XL: 48px

#### Visual Effects
- **Border Radius**:
  - Small: 6px
  - Medium: 8px
  - Large: 12px
  - Full: 9999px (pills/circles)
- **Shadows**:
  - SM: 0 1px 2px rgba(0,0,0,0.05)
  - MD: 0 4px 6px -1px rgba(0,0,0,0.1)
  - LG: 0 10px 15px -3px rgba(0,0,0,0.1)
  - XL: 0 20px 25px -5px rgba(0,0,0,0.1)
- **Transitions**: 200ms ease-out (default)
- **Hover Lift**: translateY(-2px) with shadow increase

### Components

#### Contact Card (Card View)
- 280px width, auto height
- Avatar (64px circle) with initials fallback
- Name (H3), company, email
- Phone number
- Group badge
- Hover: lift effect with shadow

#### Contact Row (List View)
- Full width, 72px height
- Avatar (40px circle) on left
- Name, email, phone, company columns
- Group badge
- Action buttons on hover (edit, delete)

#### Sidebar Group Item
- 40px height, full width
- Group name with icon
- Contact count badge
- Active state: primary background tint

#### Detail Drawer
- Slide-in from right with overlay
- Close button (X) top right
- Sections: Basic Info, Contact Details, Tags, Notes
- Sticky action bar at bottom

#### Modal (Add/Edit Contact)
- Centered with backdrop blur
- 480px max-width
- Form fields with validation
- Cancel/Save buttons

#### Buttons
- Primary: Blue background, white text
- Secondary: White background, gray border
- Danger: Red background, white text
- Icon buttons: 36px square, rounded

#### Form Inputs
- 40px height
- 12px padding
- Focus: blue border with ring
- Error: red border with message

## 3. Functionality Specification

### Core Features

#### Contact Groups
- Predefined groups: All, VIP, Active, Pending, Inactive
- Filter contacts by group
- Contact count per group (real-time update)

#### View Modes
- **List View**: Table format with columns
- **Card View**: Grid of cards (3-4 per row)

#### Search
- Real-time search by name, email, phone, company
- Debounced input (300ms)
- Highlight matching text

#### CRUD Operations
- **Create**: Modal form with validation
- **Read**: Click contact to open drawer
- **Update**: Same modal as create, pre-filled
- **Delete**: Confirmation dialog

#### Contact Fields
- First Name (required)
- Last Name (required)
- Email (required, validated)
- Phone (optional)
- Company (optional)
- Position (optional)
- Group (dropdown)
- Tags (multi-select)
- Notes (textarea)
- Created Date (auto)

### User Interactions
- Click group → filter list
- Click view toggle → switch list/card
- Type in search → filter results
- Click contact card/row → open detail drawer
- Click add → open create modal
- Click edit → open edit modal
- Click delete → show confirmation
- Click overlay/backdrop → close drawer/modal

### Data Handling
- Local state management (no persistence)
- Sample data: 12 pre-populated contacts
- Unique ID generation for new contacts

### Edge Cases
- Empty state when no contacts match filter
- Form validation errors displayed inline
- Confirm before delete with contact name
- Close drawer/modal with Escape key
- Trap focus within modals

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Header displays logo, search, view toggle
- [ ] Sidebar shows all groups with counts
- [ ] List view shows table with all columns
- [ ] Card view shows responsive grid
- [ ] Detail drawer slides from right
- [ ] Modal appears centered with blur backdrop
- [ ] All hover states work correctly
- [ ] Mobile responsive layout

### Functional Checkpoints
- [ ] Group filter updates contact list
- [ ] View toggle switches between list/card
- [ ] Search filters contacts in real-time
- [ ] Add contact creates new entry
- [ ] Edit contact updates existing entry
- [ ] Delete removes contact with confirmation
- [ ] Drawer shows all contact details
- [ ] Empty states display appropriately
- [ ] Form validation works correctly
