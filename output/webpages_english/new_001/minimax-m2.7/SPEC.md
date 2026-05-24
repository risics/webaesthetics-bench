# CRM Contacts List Page Specification

## 1. Project Overview

- **Project name**: CRM Contacts List
- **Type**: Single-page web application (vanilla HTML/CSS/JS)
- **Core functionality**: A customer relationship management contacts page with filtering, view toggling, CRUD operations, and a slide-out drawer for contact details
- **Target users**: CRM users who need to manage customer contacts efficiently

## 2. UI/UX Specification

### Layout Structure

- **Header**: Fixed top bar with logo, title, and view toggle buttons
- **Main Content Area**:
  - Left sidebar (240px): Group filter panel
  - Content area: Contact list/card view
- **Slide-out Drawer**: Right side, 400px width, overlays content when open
- **Modal Dialogs**: Centered, for add/edit contact forms
- **Responsive breakpoints**:
  - Desktop: > 1024px (full layout)
  - Tablet: 768px - 1024px (collapsible sidebar)
  - Mobile: < 768px (drawer becomes full-width)

### Visual Design

**Color Palette**:
- Primary: `#1a1a2e` (dark navy)
- Secondary: `#16213e` (deep blue)
- Accent: `#e94560` (coral red)
- Background: `#0f0f1a` (near black)
- Surface: `#1a1a2e` (card backgrounds)
- Text Primary: `#eaeaea` (off-white)
- Text Secondary: `#8b8b9e` (muted gray)
- Border: `#2d2d44` (subtle borders)
- Success: `#4ade80` (green)
- Warning: `#fbbf24` (amber)

**Typography**:
- Font family: 'Inter', system-ui, sans-serif
- Headings:
  - H1: 28px, font-weight 700
  - H2: 20px, font-weight 600
  - H3: 16px, font-weight 600
- Body: 14px, font-weight 400
- Small: 12px, font-weight 400

**Spacing System**:
- Base unit: 4px
- XS: 4px
- SM: 8px
- MD: 16px
- LG: 24px
- XL: 32px
- XXL: 48px

**Visual Effects**:
- Card shadow: `0 4px 20px rgba(0, 0, 0, 0.3)`
- Drawer shadow: `-4px 0 30px rgba(0, 0, 0, 0.4)`
- Hover transitions: 200ms ease
- Border radius: 8px (cards), 12px (modals), 4px (inputs)
- Glassmorphism on header: `backdrop-filter: blur(10px)`

### Components

**Header Bar**:
- Logo/app name on left
- View toggle buttons (list/card) on right with icons
- Glassmorphism effect with semi-transparent background

**Sidebar Filter Panel**:
- Search input at top
- "All Contacts" option
- Group list with contact counts
- Add group button
- Active group highlighted with accent color

**Contact List View**:
- Table-like rows with avatar, name, email, phone, group, actions
- Hover effect on rows
- Action buttons: edit, delete, view details
- Alternating row backgrounds

**Contact Card View**:
- Grid layout (3 columns desktop, 2 tablet, 1 mobile)
- Card with avatar, name, email, phone, group badge
- Hover lift effect
- Quick action buttons on hover

**Contact Card Component**:
- Avatar (48px list, 64px card view)
- Name (bold)
- Email (muted)
- Phone
- Group badge (colored pill)
- Last contacted date

**Slide-out Drawer**:
- Header with contact name and close button
- Large avatar
- Full contact details (email, phone, address, group, notes)
- Activity timeline section
- Edit button fixed at bottom

**Modal Dialog (Add/Edit)**:
- Centered with backdrop overlay
- Form fields: name, email, phone, address, group (dropdown), notes (textarea)
- Save and Cancel buttons
- Validation states

**Buttons**:
- Primary: accent color background, white text
- Secondary: transparent with border
- Ghost: text only with hover background
- Icon buttons: circular, subtle background on hover

**Form Inputs**:
- Dark background with lighter border on focus
- Label above
- Error state with red border and message

## 3. Functionality Specification

### Core Features

**Contact Filtering**:
- Filter by group (sidebar selection)
- Search by name, email, or phone
- Real-time filtering as user types

**View Toggle**:
- List view: compact table format
- Card view: grid cards format
- Persists preference in localStorage

**CRUD Operations**:
- Create: Open modal form, validate, add to list
- Read: Display in list/card view, show details in drawer
- Update: Edit via modal, update display
- Delete: Confirmation dialog, remove from list

**Contact Groups**:
- Predefined groups: All, Work, Personal, Leads, Customers, Partners
- Groups displayed in sidebar with counts
- Color-coded badges

**Slide-out Drawer**:
- Opens on "View Details" action
- Shows full contact information
- Activity timeline placeholder
- Smooth slide animation (300ms)

### User Interactions and Flows

1. **Viewing Contacts**:
   - User sees list/card of all contacts
   - Can toggle between views
   - Can search contacts
   - Can filter by group

2. **Adding Contact**:
   - Click "Add Contact" button
   - Modal opens with empty form
   - Fill details, select group
   - Save adds to list

3. **Editing Contact**:
   - Click edit icon on contact
   - Modal opens with pre-filled data
   - Modify and save
   - List updates

4. **Deleting Contact**:
   - Click delete icon
   - Confirmation dialog appears
   - Confirm to delete

5. **Viewing Details**:
   - Click contact row/card or view details icon
   - Drawer slides in from right
   - Shows full contact info
   - Click close or outside to dismiss

### Data Handling

- Local storage for contacts persistence
- Sample data pre-loaded
- JSON structure for contacts

### Edge Cases

- Empty state when no contacts
- Empty search results message
- Confirmation before delete
- Form validation for required fields
- Email format validation
- Phone format validation

## 4. Acceptance Criteria

- [ ] Header displays app title and view toggle
- [ ] Sidebar shows all groups with counts
- [ ] Clicking group filters contacts
- [ ] Search filters contacts in real-time
- [ ] List view shows contacts in table format
- [ ] Card view shows contacts in grid format
- [ ] View preference persists on refresh
- [ ] Add contact modal opens and saves new contact
- [ ] Edit contact modal opens with data and updates
- [ ] Delete shows confirmation and removes contact
- [ ] Drawer opens with full contact details
- [ ] Drawer closes on X click or outside click
- [ ] All data persists in localStorage
- [ ] Responsive design works on all breakpoints
- [ ] No console errors
- [ ] Smooth animations throughout