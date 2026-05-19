# Party Trick - Reaction Recorder
## Design Spec
### Date: 2026-05-08

## Overview
- **App Name**: `Party Trick - Reaction Recorder`
- **Pricing**: $0.99 one-time purchase
- **Core Hook**: Record friends' reactions to fun sounds and share them
- **Key Principle**: Present as a "party sound board" for App Store approval, but true value is in the prank reaction recording

---

## 1. Product Strategy

### Positioning
- **Brand**: Fun, playful, party-focused
- **Target Users**: 16-30 year olds who like pranking friends and sharing on social media
- **Value Proposition**: 40+ high-quality sounds + one-tap recording + easy sharing = $0.99 value
- **App Store Keywords**: `party sounds`, `reaction recorder`, `sound effects`, `video share`, `custom sounds`
- **Forbidden Keywords**: `prank`, `scare`, `trick`

### Marketing Screenshots
1. Main sound board (bright, friendly UI)
2. Recording mode in action
3. Preview screen with sharing options
4-5. Social sharing examples

---

## 2. Feature Set

### Core Features
- ✅ 40-45 high-quality built-in sound effects (WAV format)
- ✅ Tap to play sound (no recording)
- ✅ Long-press to start 3-second countdown → play sound → continue recording
- ✅ Manual stop recording button
- ✅ Recording preview with export options
- ✅ Quick Deck (favorite sounds)
- ✅ Custom sound import (files/iCloud/record new)
- ✅ Social sharing (TikTok/Instagram/Messages)

### Export Options
- 📹 Pure video
- 🔊 Video + sound (synthesized together)
- 🖼️ Animated GIF

### Sound Categories
| Category | Description | Count |
|----------|-------------|-------|
| 🎉 Party Starter | Crowd cheers, party horns, whoops | 8 |
| 😂 Funny Reactions | Burps, laughs, silly sounds | 9 |
| 😱 Surprise | Sudden noises, dramatic sounds | 8 |
| 🤔 Awkward | Cringe, silence, nervous sounds | 7 |
| 🎬 Movie FX | Classic movie sound effects | 8 |

### Deferred Features
- ❌ Sound editing
- ❌ iCloud sync
- ❌ Recording history
- ❌ In-app purchases

---

## 3. User Flow

### Primary Flow (Long-Press Recording)
```
1. User browses sound categories
2. User finds a sound they want to use
3. **Long-press sound button**
4. 3-second countdown begins (subtle UI)
5. Sound plays automatically
6. Recording continues
7. User taps **Stop** button
8. Preview screen appears
9. User chooses export format
10. User shares to social media
```

### Secondary Flow (Just Playing)
```
1. User taps sound button
2. Sound plays (no recording)
3. Optionally add to Quick Deck
```

---

## 4. Visual Design

### Dual UI Mode
- **Main UI**: Bright, playful party theme
  - Colors: Orange, purple, teal accents
  - Friendly, clean aesthetic
  - Looks like a normal sound board app

- **Recording Mode UI**: Darker, "pro" look
  - Color shift to dark theme
  - Prominent red STOP button
  - Minimal chrome (no other distractions)

### Recording Indicator
- Small, subtle red indicator in status bar
- Not hidden entirely (for App Store compliance)
- But not prominent enough to spoil the prank

---

## 5. Technical Architecture

### File Structure (Planned)
```
PrankMaster/
├── PrankMasterApp.swift
├── Models/
│   ├── Sound.swift
│   ├── SoundCategory.swift
│   └── ExportOptions.swift
├── Views/
│   ├── ContentView.swift
│   ├── SoundboardView.swift
│   ├── SoundButton.swift
│   ├── RecordingView.swift
│   ├── PreviewExportView.swift
│   └── QuickDeckSection.swift
├── Services/
│   ├── AudioPlayer.swift
│   ├── Recorder.swift
│   └── Exporter.swift
└── Resources/
    └── Sounds/ (WAV files)
```

### Key Components
- **AudioPlayer**: AVAudioPlayer for sound playback
- **Recorder**: AVCaptureSession + AVCaptureMovieFileOutput
- **Exporter**: AVAssetExportSession + AVComposition for adding sound
- **Data Persistence**: UserDefaults for Quick Deck favorites

---

## 6. Success Criteria

### App Store
- Approved without rejection
- Good rating (4.3+ stars)

### Product-Market Fit
- Downloads: 1000+ first month
- Reviews mention recording/sharing as key value
- Users create content with it

### Technical Quality
- No crashes
- Recording works reliably
- Export completes successfully
- App size < 50MB

---

## 7. Notes

### App Store Compliance Strategy
- All recording is obvious to the person holding the phone
- Status bar indicator visible to the person using the app
- App copy never mentions "prank" or "scaring people"
- All marketing focuses on "party games" and "recording laughs"

### Custom Sound Import
- File types: WAV, MP3, M4A
- Sources: Files app, iCloud Drive
- Also allow recording new sounds within app
