# RetroSnap - Design Specification

**Date:** 2024-05-08  
**Price:** $1.99 (one-time purchase)  
**Target Market:** US App Store  
**Category:** Photo & Video

## Overview

RetroSnap is a simple, focused vintage photo booth app that authentically emulates film photography from the 80s, 90s, and 2000s. It prioritizes a clean user experience with no ads, no subscriptions, and one-tap sharing to social platforms.

## Core Principles

1. **Simple > Complex** - 8 curated presets, not 100 mediocre ones
2. **Authentic feel** - Film grain, light leaks, and subtle imperfections
3. **Fast workflow** - Shoot → Apply → Share in seconds
4. **Privacy first** - No tracking, no data collection, no analytics

## Features

### MVP (Minimum Viable Product)

#### Camera Screen
- Real-time camera preview with live filter preview (not placeholder)
- Horizontal scroll filter selector with:
  - Filter thumbnails (50x50 circular)
  - Selected state: scaled 110% + white border
  - Filter name display above selector
- Large shutter button (80x80 circular)
- Reset button in preview corner (resets filter AND date stamp to defaults)
- Camera permission handling (graceful denial handling)
- Front/back camera toggle (optional bonus, but improves UX)

#### 8 Film Presets
1. **Polaroid 600** - Warm tones, slight vignetting, classic Polaroid look
2. **Disposable '92** - High contrast, saturated colors, heavy grain
3. **Kodak Gold** - Warm, rich colors, soft grain
4. **Fujifilm Superia** - Cool tones, teal tint, sharp
5. **Instant Mini** - Soft focus, faded colors, instant film look
6. **Black & White 400** - Classic monochrome, high grain + vignette
7. **Light Leak Dream** - Random light leaks (varying colors/locations) + warm tones
8. **Vintage Slide** - Vibrant, contrasty slide film emulation

**Filter Implementation Note:** Use 3D LUT (.cube files) for authentic film emulation, not just color matrices.

#### Photo Capture & Review
- Capture photo with selected filter (retains original date stamp)
- Preview screen with:
  - Apply different filter to already-captured photo
  - Save to camera roll (with success/error feedback)
  - Direct share sheet (Instagram, TikTok, Messages, etc.)
  - Delete option
- Proper image orientation handling (fix rotated photos)

#### Date Stamp Settings
- Toggle date stamp on/off
- Position selector:
  - Bottom Left
  - Bottom Right
  - Center
- 3 retro font styles (authentic Western retro aesthetic):
  - Classic Typewriter - 1970s office typewriter style (custom font)
  - Digital LCD - 1990s disposable camera LCD digits (custom font)
  - Handwritten - Casual marker-style, not "East Asian" calligraphy
- Date format options with region labels:
  - US (MM/DD/YYYY)
  - EU (DD/MM/YYYY)
  - YYYY.MM.DD
- Date stamp uses CAPTURE DATE, not real-time date when previewing/sharing

### Technical Architecture

#### Stack
- **Language:** Swift
- **UI Framework:** SwiftUI
- **Minimum iOS Version:** iOS 16.0
- **Device Support:** iPhone only (initially)

#### Structure
```
RetroSnap/
├── RetroSnapApp.swift
├── Views/
│   ├── CameraView.swift          # Main camera screen
│   ├── FilterSelector.swift      # Horizontal filter scroll
│   ├── PhotoPreview.swift        # Post-capture preview
│   └── DateStampSettings.swift   # Date stamp settings
├── Models/
│   ├── Filter.swift              # Filter preset definitions with LUT
│   ├── PhotoProcessor.swift      # Image filtering engine (singleton)
│   ├── DateStampConfig.swift     # Date stamp settings with capture date
│   └── CameraViewModel.swift     # Camera capture logic
├── Resources/
│   ├── Assets.xcassets
│   ├── LUTs/                     # .cube files for each filter
│   ├── Fonts/                    # Custom retro fonts
│   └── sample-images/            # For App Store screenshots
```

#### Image Processing Pipeline
1. Capture CMSampleBuffer from camera with correct orientation
2. Convert to CIImage
3. Apply filter pipeline with 3D LUT:
   - Color lookup table (LUT) from .cube file
   - Film grain overlay (per-filter intensity/scale)
   - Vignetting
   - Light leak (if enabled, random colors/locations)
4. Apply date stamp (if enabled, using CAPTURE DATE)
5. Convert to UIImage for display/saving

#### Filter Implementation
- Use Core Image for GPU-accelerated processing with CIColorCubeWithColorSpace
- CIContext as singleton for performance
- Each filter defined by:
  - 3D LUT .cube file (64x64x64)
  - Grain intensity (0.0 - 1.0)
  - Grain scale (per-filter noise scaling)
  - Vignette intensity (0.0 - 1.0)
  - Light leak probability (0.0 - 1.0) + randomization options

#### Privacy Implementation
- NSUserTrackingUsageDescription: "RetroSnap does not track your activity"
- No analytics/crash reporting
- No network calls
- No third-party SDKs

## App Store Metadata

### Name Options
- **Primary:** RetroSnap
- **Alternatives:** VintageCam, FilmBooth, RetroPhoto

### Subtitle
"Authentic film camera vibes"

### Description
```
Transform your photos into vintage film masterpieces with RetroSnap. 8 carefully crafted film presets that capture the authentic look and feel of classic photography.

Tired of apps that spam you with ads or force you into subscriptions? RetroSnap is a one-time purchase, no strings attached.

Features:
• 8 film presets (Polaroid, Disposable, Kodak, Fujifilm & more)
• Real-time filter preview
• One-tap sharing to Instagram, TikTok, and more
• Customizable date stamps
• No ads, no subscriptions
• 100% privacy-first, no tracking

Just point, shoot, and share!
```

### Keywords
vintage camera, photo editor, film camera, polaroid, disposable camera, retro photo, photo filters, film aesthetic, 90s camera, photo booth

### Categories
- Primary: Photo & Video
- Secondary: Entertainment

### Age Rating
4+ (no objectionable content)

## Pricing & Monetization

- **Price:** $1.99 USD one-time purchase
- **No IAPs:** All features included upfront
- **No subscriptions:** Pay once, keep forever
- **No ads:** Clean, distraction-free experience

## App Store Permissions

User-friendly permission descriptions for Info.plist:

- **Camera:** "Access your camera to take photos with vintage filters"
- **Photos Add:** "Access your camera roll to save your filtered photos"
- **Photos Read:** "Access your camera roll to import and edit existing photos" (for future roadmap)
- **User Tracking:** "RetroSnap does not track your activity" (required even when not tracking)

## Success Metrics

- Launch with 50+ first-day downloads
- 4.5+ star rating
- At least one organic review mentioning "authentic film look"
- Repeat usage (users opening app multiple times)

## Test Checklist

- [ ] Camera permission granted/denied flows
- [ ] All 8 filters render correctly
- [ ] Date stamp position/format/font switching
- [ ] Photo orientation correct for all capture modes
- [ ] Save to library with feedback
- [ ] Share sheet works for Instagram/TikTok
- [ ] Reset button resets both filter and date config
- [ ] Light leak randomness works in Light Leak Dream
- [ ] Memory management (no leaks with multiple captures)

## Non-Goals (What We Won't Do)

- No manual adjustment tools (brightness, contrast, etc.)
- No social features or feed
- No cloud storage or sync
- No subscription model
- No video recording (initially)
- No iPad support (initially)
- No analytics/crashlytics/tracking

## Future Roadmap (Post-Launch)

- Version 1.1: More filter packs as free updates
- Version 1.2: Light leak customization
- Version 1.3: Import existing photos from library
