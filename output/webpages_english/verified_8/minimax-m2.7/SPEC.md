# Personal Website - Multi-Page Display System

## Project Overview
- **Project Name**: Personal Portfolio Website
- **Type**: Multi-page single HTML file with SPA-like navigation
- **Core Functionality**: A sleek personal portfolio featuring smooth page transitions, bilingual support (Chinese/English), and an elegant dark theme
- **Target Users**: Potential employers, collaborators, and professional contacts

## UI/UX Specification

### Layout Structure
- **Header**: Fixed navigation bar with logo, page links, and language toggle
- **Main Content**: Full-viewport sections with smooth scroll/switch navigation
- **Footer**: Minimal footer with social links and copyright
- **Responsive**: Mobile hamburger menu, adaptive grid layouts

### Navigation Pages
1. **Home** (`#home`) - Hero section with name, title, and brief intro
2. **About** (`#about`) - Personal information, skills, and background
3. **Projects** (`#projects`) - Project showcase with cards
4. **Contact** (`#contact`) - Contact form and information

### Visual Design

#### Color Palette
- **Background**: `#0a0a0f` (deep navy-black)
- **Surface**: `#12121a` (card backgrounds)
- **Primary**: `#e8c547` (golden yellow - accent)
- **Secondary**: `#7b8cde` (soft lavender blue)
- **Text Primary**: `#f0f0f0` (off-white)
- **Text Secondary**: `#8a8a9a` (muted gray)
- **Border**: `#2a2a3a` (subtle borders)

#### Typography
- **Headings**: "Playfair Display", serif (for names/titles)
- **Body**: "Source Sans Pro", sans-serif
- **Chinese Font**: "Noto Sans SC", sans-serif
- **Base Size**: 16px, scale ratio 1.25

#### Spacing System
- **Base unit**: 8px
- **Section padding**: 80px vertical, 40px horizontal
- **Card padding**: 24px
- **Component gaps**: 16px, 24px, 32px

#### Visual Effects
- **Cards**: Subtle glow on hover, `rgba(232, 197, 71, 0.1)` border glow
- **Page transitions**: Smooth fade/slide animations (0.4s ease)
- **Navigation**: Underline animation on hover
- **Buttons**: Scale 1.05 on hover with glow effect

### Components

#### Navigation Bar
- Logo/Name on left
- Page links center with animated underline
- Language toggle (CN/EN) on right
- Mobile: Hamburger menu with slide-in drawer

#### Hero Section
- Large name display with gradient text
- Animated typing effect for title
- Subtle particle or geometric background
- CTA buttons for contact and projects

#### About Section
- Profile photo placeholder with decorative frame
- Two-column layout: intro text + skills grid
- Skills displayed as styled tags/badges
- Timeline for education/experience

#### Projects Section
- Filterable project cards (optional)
- Cards with image, title, description, tech stack, links
- Hover effect reveals additional info
- Grid layout: 3 columns desktop, 2 tablet, 1 mobile

#### Contact Section
- Contact form (name, email, message)
- Social media links with icons
- Email/phone display

#### Language Toggle
- Smooth transition between languages
- Persists language choice in localStorage
- All text content switches dynamically

## Functionality Specification

### Core Features
1. **SPA Navigation**: Hash-based routing with smooth transitions
2. **Language Switching**: Full i18n support for CN/EN
3. **Responsive Design**: Mobile-first approach
4. **Contact Form**: Client-side validation
5. **Project Filtering**: By technology tags
6. **Scroll Animations**: Elements animate on scroll

### User Interactions
- Click nav link → smooth scroll to section
- Click language toggle → instant language switch
- Hover cards → lift and glow effect
- Submit form → validation and success message
- Mobile menu → slide-in overlay

### Data Handling
- All content stored in JS objects
- Language strings in bilingual object
- Form data logged to console (demo)
- Language preference in localStorage

### Edge Cases
- Empty form submission → error messages
- Invalid email → format validation
- All sections accessible without JS (graceful degradation)
- Long content → proper overflow handling

## Acceptance Criteria
1. ✅ Navigation between all 4 pages works smoothly
2. ✅ Language toggle switches all text between Chinese/English
3. ✅ Language preference persists across page reloads
4. ✅ Projects display in responsive grid
5. ✅ Contact form validates input before submission
6. ✅ Mobile hamburger menu works correctly
7. ✅ All animations are smooth (60fps target)
8. ✅ No external dependencies except fonts/icons CDN
9. ✅ Single index.html file under 50KB