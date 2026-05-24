# Image Batch Compressor - Specification

## 1. Project Overview

**Project Name:** CompressKit
**Project Type:** Single-page web application (index.html)
**Core Functionality:** A batch image compression tool that allows users to upload multiple images, configure compression settings, preview compression results side-by-side, and download all compressed images as a ZIP package.
**Target Users:** Designers, photographers, developers, and anyone needing to reduce image file sizes for web optimization or storage.

## 2. UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────────┐
│  Header (Logo + Title)                                      │
├─────────────────────────────────────────────────────────────┤
│  Upload Zone (Drag & Drop + Click to Browse)                │
├───────────────────────┬─────────────────────────────────────┤
│  Compression Settings │  Stats Overview                     │
│  - Quality slider     │  - Total files                     │
│  - Output format      │  - Original size                   │
│  - Resize option      │  - Compressed size                 │
│                       │  - Reduction %                     │
├───────────────────────┴─────────────────────────────────────┤
│  Image Grid (Thumbnails with comparison modal)               │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐            │
│  │ Preview │ │ Preview │ │ Preview │ │ Preview │            │
│  │  Info   │ │  Info   │ │  Info   │ │  Info   │            │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘            │
├─────────────────────────────────────────────────────────────┤
│  Action Bar (Compress All + Download ZIP + Clear)           │
└─────────────────────────────────────────────────────────────┘
```

### Responsive Breakpoints
- Desktop: > 1024px (4 columns)
- Tablet: 768px - 1024px (3 columns)
- Mobile: < 768px (1 column)

### Visual Design

**Color Palette:**
- Background: `#0a0a0f` (deep dark)
- Surface: `#14141c` (card background)
- Surface Elevated: `#1e1e2a` (hover/active states)
- Border: `#2a2a3a` (subtle borders)
- Primary: `#6366f1` (indigo)
- Primary Hover: `#818cf8`
- Accent: `#22d3ee` (cyan for success/savings)
- Text Primary: `#f1f5f9`
- Text Secondary: `#94a3b8`
- Text Muted: `#64748b`
- Error: `#f87171`
- Warning: `#fbbf24`

**Typography:**
- Font Family: "DM Sans", sans-serif (from Google Fonts)
- Headings: 700 weight
- Body: 400 weight
- Small/Labels: 500 weight
- Sizes: H1: 28px, H2: 20px, Body: 14px, Small: 12px

**Spacing System:**
- Base unit: 4px
- Component padding: 16px (4 units)
- Card padding: 20px (5 units)
- Grid gap: 16px
- Section gap: 24px

**Visual Effects:**
- Card shadow: `0 4px 24px rgba(0,0,0,0.4)`
- Border radius: 12px (cards), 8px (buttons), 6px (inputs)
- Transitions: 200ms ease-out
- Glow effect on primary buttons: `0 0 20px rgba(99,102,241,0.4)`

### Components

#### Upload Zone
- Dashed border (2px dashed #2a2a3a)
- Icon: Upload cloud icon (SVG)
- Text: "Drag & drop images here or click to browse"
- Hover: Border color changes to primary, background lightens
- Active (dragging): Primary border, subtle glow

#### Quality Slider
- Range: 1-100 (default: 80)
- Shows current value
- Track: #2a2a3a
- Filled track: gradient from primary to accent
- Thumb: White circle with primary glow

#### Output Format Select
- Options: Original, JPEG, PNG, WebP
- Styled dropdown with custom arrow

#### Resize Toggle
- Switch component
- Width/Height inputs appear when enabled

#### Image Card
- Thumbnail (object-fit: cover, aspect-ratio: 4/3)
- File name (truncated with ellipsis)
- Original size vs Compressed size
- Reduction percentage badge (green if > 0, red if error)
- Status indicator (pending/processing/complete/error)
- Hover: Slight lift, shows "Compare" button
- Click: Opens comparison modal

#### Comparison Modal
- Full-screen overlay with backdrop blur
- Side-by-side view: Original | Compressed
- Slider divider between images
- Labels showing file sizes
- Close button (X) top-right

#### Action Buttons
- Primary (Compress All): Filled primary color, glow
- Secondary (Download ZIP): Outlined with primary border
- Danger (Clear): Ghost style with error color on hover

## 3. Functionality Specification

### Core Features

**1. Batch Upload**
- Accept multiple images via drag-drop or file picker
- Supported formats: JPEG, PNG, WebP, GIF, BMP
- Max file size: 50MB per file
- Show upload progress feedback
- Validate files before adding to queue

**2. Compression Settings**
- Quality: 1-100 slider (default 80)
- Output format: Same as original, JPEG, PNG, WebP
- Resize option: Scale by percentage (50%, 75%) or custom dimensions
- Settings apply to all images in batch

**3. Compression Engine**
- Client-side compression using Canvas API
- Preserve EXIF data option (strips by default for smaller size)
- Show real-time progress during compression
- Individual file status updates

**4. Comparison View**
- Click any image to open full-screen comparison
- Drag slider to reveal original vs compressed
- Show file size difference
- Zoom capability on click

**5. Batch Download**
- Create ZIP archive using JSZip (CDN)
- Include all compressed images
- Filename format: original_name-compressed.ext
- Show download progress
- Fallback: Individual download buttons

### User Interactions

1. **Upload Flow:**
   - User drags images or clicks upload zone
   - Files appear in grid with "pending" status
   - Upload zone shows count of files added

2. **Compression Flow:**
   - User adjusts settings (optional, defaults work fine)
   - User clicks "Compress All"
   - Progress bar shows overall completion
   - Each image card updates status: pending → processing → complete/error
   - Stats update in real-time

3. **Comparison Flow:**
   - User clicks image card or "Compare" button
   - Modal opens with side-by-side view
   - User drags slider or clicks to compare
   - Click outside or X to close

4. **Download Flow:**
   - User clicks "Download ZIP"
   - Progress indicator shows ZIP creation status
   - Browser download starts automatically
   - Success toast notification

### Edge Cases

- Empty file rejected with error message
- Non-image file rejected with error
- Compression failure shows error state on card
- Very large images: Show warning, process anyway
- Browser doesn't support required APIs: Show compatibility message
- ZIP creation fails: Offer individual downloads as fallback

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with indigo accent renders correctly
- [ ] Upload zone has dashed border and hover effects
- [ ] Quality slider shows gradient track and glowing thumb
- [ ] Image cards display thumbnails with proper aspect ratio
- [ ] Comparison modal has blur backdrop and slider control
- [ ] Buttons have proper hover states and glow effects
- [ ] Responsive layout adjusts columns at breakpoints

### Functional Checkpoints
- [ ] Can upload images via drag-drop
- [ ] Can upload images via file picker
- [ ] Multiple images appear in grid
- [ ] Quality slider changes value and displays correctly
- [ ] Format dropdown shows all options
- [ ] Compress button processes all pending images
- [ ] Progress shown during compression
- [ ] Each image shows original vs compressed size
- [ ] Reduction percentage calculated and displayed
- [ ] Click image opens comparison modal
- [ ] Comparison slider works correctly
- [ ] Download ZIP creates valid ZIP file
- [ ] ZIP contains all compressed images
- [ ] Clear button removes all images
- [ ] Error states display properly
- [ ] Empty state shows when no images uploaded

### Technical Requirements
- Single index.html file
- All CSS inline in <style> tags
- All JavaScript inline in <script> tags
- JSZip loaded from CDN (cdnjs)
- Google Fonts loaded from CDN
- No local dependencies
- No build tools required
