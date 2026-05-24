# Batch Image Compression Tool - Specification

## 1. Project Overview

- **Project Name**: BatchPix - Batch Image Compression Tool
- **Project Type**: Single-page web application (index.html)
- **Core Functionality**: A client-side batch image compression tool that allows users to upload multiple images, configure compression parameters, preview before/after results, and download all compressed images as a ZIP archive.
- **Target Users**: Photographers, designers, web developers, and anyone needing to reduce image file sizes for web or storage.

## 2. UI/UX Specification

### Layout Structure

**Page Sections (top to bottom)**:
1. **Header** - Fixed height 70px, contains logo and title
2. **Upload Zone** - Flexible height ~300px, drag-and-drop area with file input
3. **Controls Panel** - 80px height, compression configuration controls
4. **Comparison View** - Flexible height, shows before/after comparison with image grid
5. **Footer** - 50px height, action buttons (Download All, Clear All)

**Grid System**:
- Responsive grid using CSS Grid
- 3 columns on desktop (>1200px), 2 columns on tablet (768-1200px), 1 column on mobile (<768px)
- Card-based layout for each image

**Responsive Breakpoints**:
- Mobile: <768px
- Tablet: 768px - 1200px
- Desktop: >1200px

### Visual Design

**Color Palette**:
- Background: `#0a0a0f` (deep charcoal)
- Surface: `#14141a` (dark card)
- Surface Elevated: `#1c1c24` (hover states, inputs)
- Primary: `#6366f1` (indigo)
- Primary Hover: `#818cf8` (lighter indigo)
- Accent: `#22c55e` (green - success states)
- Warning: `#f59e0b` (amber - compression active)
- Error: `#ef4444` (red)
- Text Primary: `#f1f1f4` (off-white)
- Text Secondary: `#71717a` (muted gray)
- Border: `#27272a` (subtle border)
- Drop Zone Border: `#3f3f46` (dashed border)

**Typography**:
- Font Family: `"Outfit", sans-serif` (Google Fonts)
- Headings: 600 weight
- Body: 400 weight
- Logo: 700 weight, 1.5rem
- Section titles: 600 weight, 1.125rem
- Body text: 400 weight, 0.875rem
- Small/stats: 400 weight, 0.75rem

**Spacing System**:
- Base unit: 4px
- xs: 4px, sm: 8px, md: 16px, lg: 24px, xl: 32px, 2xl: 48px
- Card padding: 16px
- Card gap: 16px
- Section margin: 24px

**Visual Effects**:
- Card border-radius: 12px
- Button border-radius: 8px
- Card box-shadow: `0 4px 24px rgba(0,0,0,0.3)`
- Hover transitions: 200ms ease
- Progress bars: smooth animation

### Components

**Header**:
- Left: Logo icon (SVG compression symbol) + "BatchPix" title
- No navigation needed

**Upload Zone**:
- Dashed border (`#3f3f46`), 2px dashed
- Border radius: 16px
- Hover: border color changes to primary
- Icon: upload cloud icon centered (SVG)
- Text: "Drop images here or click to upload"
- Subtext: "Supports PNG, JPG, JPEG, WebP • Batch up to 50 images"
- Hidden file input for click-to-upload
- Drag active state: background pulse animation

**Compression Controls Panel**:
- Horizontal layout with flex-wrap
- Controls:
  1. Quality slider (1-100, default 80)
  2. Output format selector (original, webp, jpeg, png)
  3. Max width/height input (optional resize)
  4. "Compress All" button (primary)
  5. "Download All" button (accent, disabled until compressed)

**Image Cards**:
- Size: responsive within grid
- Thumbnail preview with object-fit: contain
- Overlay on hover showing stats
- Stats displayed:
  - Original size
  - Compressed size
  - Savings percentage (green if positive)
  - Dimensions
- Individual download button (top-right corner)
- Remove button (top-left corner, appears on hover)

**Comparison View**:
- Side-by-side or slider comparison (toggle)
- Shows original on left, compressed on right
- File size comparison bar
- Click to expand to lightbox modal

**Progress Indicator**:
- Overall progress bar at top of comparison section
- Individual progress per image (ring or bar)
- Animated stripes during compression

**Footer Actions**:
- "Download All as ZIP" button (accent, prominent)
- "Clear All" button (ghost/outline style)
- Total savings summary

**Modal/Lightbox**:
- Dark overlay backdrop
- Image zoom capability
- Arrow navigation between images
- Close on escape or click outside

### Animations & Interactions

**Hover States**:
- Cards: slight scale (1.02) + border highlight
- Buttons: background color shift + subtle scale (0.98)
- Drop zone: pulsing glow effect

**Loading States**:
- Compression: spinning progress ring
- Drag: background gradient animation
- Skeleton cards during initial load

**Transitions**:
- All interactive elements: 200ms ease
- Card appearing: fade-in + slide-up, staggered

### Typography

**Google Fonts Import**:
```
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&display=swap');
```

### Icons

Using inline SVG icons:
- Compression symbol (zigzag lines)
- Upload cloud
- Download arrow
- Trash can
- Checkmark
- Warning triangle
- Expand icon

## 3. Functionality Specification

### Core Features

**1. Batch Image Upload**
- Drag-and-drop support
- Click to open file dialog
- Accept: image/png, image/jpeg, image/jpg, image/webp
- Max 50 images per batch
- Display upload progress feedback
- Show thumbnail preview immediately

**2. Compression Configuration**
- Quality slider: 1-100 (default 80)
- Output format: original (maintain), webp, jpeg, png
- Max dimension: optional width/height constraint
- Preserve aspect ratio when resizing

**3. Image Compression**
- Client-side compression using Canvas API
- Display individual compression progress
- Show before/after file sizes
- Calculate percentage saved
- Support interrupt/cancel for long operations

**4. Before/After Comparison**
- Grid view of all compressed images
- Click to open detailed comparison modal
- Show original vs compressed side-by-side
- File size bar comparison
- Resolution/dimensions info

**5. Individual Actions**
- Download single compressed image
- Remove image from batch
- View expanded preview

**6. Batch Download**
- Download all compressed images as ZIP
- Use JSZip library (CDN)
- ZIP filename: "batchpix_YYYY-MM-DD_HHMMSS.zip"

### User Interactions & Flows

**Primary Flow**:
1. User drags images to upload zone OR clicks to select
2. Thumbnails appear in comparison section (placeholder initially)
3. User adjusts compression settings
4. User clicks "Compress All"
5. Progress indicators show compression status
6. Results populate with actual before/after data
7. User reviews results
8. User clicks "Download All as ZIP"

**Error Handling**:
- Invalid file type: show error toast, skip file
- File too large (>50MB): show warning, suggest compression
- Compression failure: show error on card, allow retry
- Empty state: prompt user to add images

### Data Handling

- All processing happens client-side (no server uploads)
- Images stored as base64 or blob URLs
- Original files kept until explicitly cleared
- Memory cleared on "Clear All"

### Edge Cases

- No images uploaded: disable compress/download buttons
- All images identical format: optimize format detection
- Very small images (<5KB): show "already optimized" message
- Zero savings: show "no improvement possible" (yellow warning)
- Browser tab close: warn if compression in progress

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with specified color palette applied
- [ ] "Outfit" font loaded and visible
- [ ] Header with logo and title centered
- [ ] Upload zone with dashed border visible
- [ ] Drag state shows visual feedback
- [ ] Control panel with slider and buttons visible
- [ ] Image cards display in responsive grid
- [ ] Cards show original size before compression
- [ ] Compression shows progress indicator
- [ ] Savings percentage displayed in green/red
- [ ] Download ZIP button enabled after compression
- [ ] Footer with action buttons visible

### Functional Checkpoints
- [ ] Drag-drop uploads images
- [ ] Click uploads images
- [ ] Quality slider adjusts compression level
- [ ] Format selector changes output type
- [ ] "Compress All" processes all images
- [ ] Progress shown during compression
- [ ] Before/after sizes displayed correctly
- [ ] Individual download works
- [ ] Individual remove works
- [ ] Comparison modal opens on card click
- [ ] "Download All as ZIP" creates valid ZIP file
- [ ] "Clear All" removes all images
- [ ] Responsive layout works at all breakpoints