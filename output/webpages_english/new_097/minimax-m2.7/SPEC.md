# Pomodoro Timer Application - Specification

## Project Overview
- **Project Name**: FocusFlow Pomodoro Timer
- **Project Type**: Single-page web application (index.html)
- **Core Functionality**: A multi-mode Pomodoro timer with task logging, customizable settings, and session notifications
- **Target Users**: Professionals and students who use the Pomodoro technique for productivity

## UI/UX Specification

### Layout Structure

```
┌─────────────────────────────────────────────────────────┐
│                      HEADER                              │
│              "FocusFlow" branding                       │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   ┌─────────────────────────────────────────────────┐    │
│   │              TIMER DISPLAY                        │    │
│   │           MM:SS format (large)                   │    │
│   │         [Progress Ring Around Timer]              │    │
│   └─────────────────────────────────────────────────┘    │
│                                                          │
│            [ Focus ] [ Short Break ] [ Long Break ]       │
│                     (mode tabs)                          │
│                                                          │
│              [ ▶ START ]  [ ⟲ RESET ]                    │
│                                                          │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   ┌──────────────────┐  ┌────────────────────────────┐   │
│   │   TODAY'S TASKS   │  │      SESSION STATS        │   │
│   │                   │  │                            │   │
│   │  ☐ Task 1 (2🍅)   │  │   Pomodoros: 4            │   │
│   │  ☑ Task 2 (4🍅)   │  │   Focus Time: 1h 40m      │   │
│   │  [+ Add Task]     │  │   Sessions: 3             │   │
│   └──────────────────┘  └────────────────────────────┘   │
│                                                          │
├─────────────────────────────────────────────────────────┤
│   [ ⚙ SETTINGS ]              [ 📊 Statistics ]         │
└─────────────────────────────────────────────────────────┘
```

### Responsive Breakpoints
- **Desktop**: > 768px (two-column layout for tasks and stats)
- **Mobile**: ≤ 768px (single column, stacked layout)

### Visual Design

#### Color Palette
- **Primary**: `#FF6B6B` (Coral Red - timer accent, active states)
- **Secondary**: `#4ECDC4` (Teal - short break mode)
- **Accent**: `#95E1D3` (Mint - long break mode)
- **Background**: `#1A1A2E` (Deep Navy)
- **Surface**: `#16213E` (Dark Blue)
- **Card Background**: `#0F3460` (Navy Blue)
- **Text Primary**: `#FFFFFF`
- **Text Secondary**: `#A0A0B0`
- **Success**: `#2ECC71`
- **Warning**: `#F39C12`

#### Typography
- **Font Family**: `'Poppins', sans-serif` (Google Fonts)
- **Timer Display**: 72px, bold, letter-spacing: 4px
- **Headings (H1)**: 28px, semibold
- **Headings (H2)**: 18px, semibold
- **Body**: 14px, regular
- **Small/Labels**: 12px, medium, uppercase

#### Spacing System
- **Base unit**: 8px
- **Margins**: 16px, 24px, 32px
- **Padding**: 12px, 16px, 24px
- **Border radius**: 12px (cards), 8px (buttons), 50% (circular)

#### Visual Effects
- **Card shadows**: `0 8px 32px rgba(0, 0, 0, 0.3)`
- **Button hover**: scale(1.02) with 0.2s ease transition
- **Progress ring**: conic-gradient with stroke animation
- **Timer glow**: `0 0 40px rgba(255, 107, 107, 0.4)` when running
- **Mode transition**: 0.3s ease background-color transition

### Components

#### 1. Timer Display
- Large circular progress ring (200px diameter)
- MM:SS format in center
- Ring color matches current mode
- Pulsing glow animation when active

#### 2. Mode Selector Tabs
- Three tabs: Focus (25min), Short Break (5min), Long Break (15min)
- Active tab has underline indicator and bold text
- Hover state with subtle background

#### 3. Control Buttons
- **Start/Pause**: Primary action, filled style
- **Reset**: Secondary action, outlined style
- States: default, hover, active, disabled

#### 4. Task List
- Scrollable list (max-height: 200px)
- Each task shows: checkbox, name, pomodoro count badge
- Add task input with + button
- Completed tasks have strikethrough and opacity 0.6

#### 5. Session Stats Panel
- Today's pomodoro count with tomato icon
- Total focus time formatted as Xh Ym
- Completed sessions count

#### 6. Settings Modal
- Overlay with centered modal
- Sliders for: Focus duration, Short break, Long break, Pomodoros until long break
- Save and Cancel buttons
- Slider values displayed next to each control

#### 7. Notification Toast
- Slides in from top-right
- Auto-dismiss after 5 seconds
- Close button on right
- Different colors for different session types

### Animations
- **Timer start**: Ring begins drawing clockwise
- **Mode switch**: Fade transition 0.3s
- **Task add**: Slide down + fade in
- **Task complete**: Strikethrough animation + fade
- **Notification**: Slide in from right, 0.4s ease-out

## Functionality Specification

### Core Features

#### 1. Timer Modes
- **Focus**: 25 minutes (default), range 15-60 min
- **Short Break**: 5 minutes (default), range 3-15 min
- **Long Break**: 15 minutes (default), range 10-30 min
- Long break triggers after 4 focus sessions (configurable)

#### 2. Timer Controls
- **Start**: Begins countdown from current time
- **Pause**: Freezes timer, can resume
- **Reset**: Returns to initial time for current mode

#### 3. Task Management
- Add new task with text input
- Mark task as complete (checkbox)
- Track pomodoro count per task (increments on focus completion)
- Delete task (X button on hover)
- Persist tasks in localStorage

#### 4. Session Tracking
- Increment pomodoro count when focus session completes
- Update total focus time
- Track completed sessions

#### 5. Settings
- Customize all timer durations
- Set pomodoros until long break (default: 4)
- Persist settings in localStorage

#### 6. Notifications
- Request notification permission on first load
- Show notification when any session ends
- Notification includes: session type, next action suggestion
- Audio alert (simple beep via Web Audio API)

### User Interactions and Flows

1. **Start Focus Session**:
   - User clicks "Start" → Timer begins → Ring animates → After 25min → Notification → Auto-switch to break (or wait for user)

2. **Complete Task**:
   - User clicks checkbox → Task marked complete → Visual feedback → Pomodoro count updates

3. **Add New Task**:
   - User types in input → Press Enter or click + → Task added to list → Input clears

4. **Change Mode**:
   - User clicks tab → Timer resets → Mode changes → UI updates with new colors

5. **Adjust Settings**:
   - User clicks settings icon → Modal opens → Adjust sliders → Save → Settings persist → Timer durations update

### Data Handling

- **localStorage keys**:
  - `focusflow_tasks`: JSON array of task objects
  - `focusflow_settings`: JSON object with timer durations
  - `focusflow_stats`: JSON object with daily stats

### Edge Cases
- Timer at 00:00 → Auto-stop, show notification, prompt for next action
- No tasks added → Still track pomodoros globally
- Browser refresh → Restore state from localStorage
- Notification permission denied → Fallback to in-app alerts
- Settings change during active timer → Reset timer with new duration

## Acceptance Criteria

1. ✓ Timer displays correctly in MM:SS format
2. ✓ All three modes work with correct default times
3. ✓ Start/Pause/Reset buttons function correctly
4. ✓ Progress ring animates smoothly during countdown
5. ✓ Tasks can be added, completed, and deleted
6. ✓ Pomodoro count increments on focus session completion
7. ✓ Settings modal opens and saves duration changes
8. ✓ Notifications fire at session end (with permission)
9. ✓ Data persists across page refresh
10. ✓ Responsive layout works on mobile
11. ✓ All animations are smooth (60fps target)
12. ✓ No console errors on load or interaction