# Planetary Ecosystem Simulator - Specification

## 1. Project Overview
- **Project Name**: Planet Ecosystem Simulator
- **Type**: Interactive web visualization (single HTML file)
- **Core Functionality**: A miniature planet ecosystem demonstrating water cycles, tree growth, clouds, and rainfall with physics-based simulations
- **Target Users**: Educational/demonstration purposes

## 2. UI/UX Specification

### Layout Structure
- **Canvas Area**: Full viewport, containing the planet sphere
- **Control Panel**: Fixed position, bottom-left, semi-transparent dark panel
- **Info Display**: Top-right corner showing current planet stats
- **Responsive**: Single breakpoint - scales with viewport

### Visual Design

#### Color Palette
- **Background**: Deep space gradient `#0a0a1a` to `#1a1a2e`
- **Planet Base (Dry)**: `#8B7355` (dusty brown)
- **Planet Base (Earth-like)**: `#4a7c59` (forest green)
- **Planet Base (Water World)**: `#1a4a6e` (deep ocean blue)
- **Water**: `#4fa4d4` with `#7cc8e8` highlights
- **Clouds**: `#e8e8f0` with `#ffffff` highlights
- **Trees**: `#2d5a27` (trunk) and `#4a8c3f` (foliage)
- **UI Panel**: `rgba(20, 20, 40, 0.85)`
- **Accent**: `#7cb3d4`
- **Text**: `#e0e8f0`

#### Typography
- **Font**: 'Orbitron' from Google Fonts (futuristic feel)
- **Fallback**: 'Segoe UI', sans-serif
- **Headings**: 14px bold uppercase
- **Body/Values**: 12px regular

#### Visual Effects
- Planet has subtle glow/shadow in space
- Water droplets have trails when falling
- Clouds drift across planet surface
- Trees sway gently
- Smooth transitions between planet states

### Components

#### Planet Sphere
- Circular planet rendered on canvas
- Multiple layers: core, land, water, atmosphere
- Rotates slowly on its axis
- States: Barren → Earth-like → Water World

#### Water Droplets
- Spawn from clouds or at random
- Fall with gravity simulation
- Accumulate as groundwater or runoff
- Affected by planet surface angle

#### Trees
- Procedurally generated shapes
- Lifecycle: Seed → Sprout → Growing → Mature → Dying
- Require water to grow
- Produce oxygen (affects cloud formation)
- Die if water level too low

#### Clouds
- Float across upper hemisphere
- Form from evaporation
- Trigger rainfall when dense enough
- Affect planet temperature

#### Control Panel
- Water level slider (0-100%)
- Planet state selector buttons
- Play/Pause simulation button
- Speed control (0.5x, 1x, 2x)
- Reset button

#### Info Display
- Current water percentage
- Tree count
- Cloud coverage %
- Current season/state

## 3. Functionality Specification

### Core Features

#### Water Cycle System
- Evaporation: Water surface converts to vapor (cloud formation)
- Precipitation: Clouds release water as droplets
- Collection: Water flows to lowest points
- Groundwater: Absorbed by planet surface, trees drink from it

#### Gravity Simulation
- Droplets accelerate downward (9.8 m/s² scaled)
- Droplets curve slightly based on planet rotation
- Splash effect on impact

#### Tree Lifecycle
- **Seed**: Dormant, needs water to sprout
- **Sprout**: Small stem, grows over 5 seconds if watered
- **Growing**: Full tree shape, takes 10 seconds to mature
- **Mature**: Full size, produces clouds/oxygen, can reproduce
- **Dying**: Brown leaves if no water for 15 seconds, dies if longer

#### Cloud & Rain System
- Clouds spawn from high water areas
- Move across planet with wind
- Darken when about to rain
- Release droplets when saturation reached
- Rain splashes on ground, adds to water level

#### Planet State Transitions
- **Barren** (< 20% water): Dusty, no trees, no clouds
- **Earth-like** (20-60% water): Green, trees grow, moderate clouds
- **Water World** (> 60% water): Mostly ocean, few trees, many clouds

### User Interactions
- Click on planet to spawn water droplet
- Drag slider to manually adjust water level
- Click buttons to force state changes
- Hover over trees to see their status

### Data Handling
- All state in memory (no persistence)
- Stats calculated each frame
- Smooth interpolation for transitions

### Edge Cases
- Max 50 trees (performance)
- Max 100 active droplets
- Min/Max water caps at 0% and 100%
- Trees die if water = 0 for extended time

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Planet renders as sphere with visible layers
- [ ] Water appears as blue areas on planet surface
- [ ] Clouds drift smoothly across top
- [ ] Rain droplets fall with gravity
- [ ] Trees visible and swaying
- [ ] UI panel displays and is interactive
- [ ] Smooth transitions between planet states

### Functional Checkpoints
- [ ] Water slider changes planet water level
- [ ] State buttons change planet appearance
- [ ] Play/Pause stops/starts simulation
- [ ] Speed control affects simulation rate
- [ ] Trees grow when watered
- [ ] Trees die when water depleted
- [ ] Clouds form from evaporation
- [ ] Rain falls from dense clouds
- [ ] Clicking planet spawns water droplet

### Performance
- [ ] Runs at 60fps on modern browser
- [ ] No memory leaks over time
- [ ] Responsive to user input
