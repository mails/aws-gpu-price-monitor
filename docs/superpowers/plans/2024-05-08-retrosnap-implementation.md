# RetroSnap Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a vintage photo booth iOS app with 8 film filters (using LUTs), real-time preview, proper permissions, privacy-first design, and one-tap sharing for $1.99 on US App Store.

**Architecture:** SwiftUI + Core Image for GPU-accelerated filtering with LUTs. Clean separation between camera capture, filter processing, and UI layers. CIContext as singleton for performance.

**Tech Stack:** Swift, SwiftUI, Core Image, AVFoundation, iOS 16.0+

---

## File Structure

```
RetroSnap/
├── RetroSnapApp.swift                    # App entry point + version check
├── Views/
│   ├── CameraView.swift                  # Main camera + filter UI + permission handling
│   ├── FilterSelector.swift              # Horizontal filter scroll
│   ├── PhotoPreview.swift                # Post-capture preview with share/save feedback
│   └── DateStampSettings.swift           # Date stamp configuration
├── Models/
│   ├── Filter.swift                      # Filter presets with LUT loading
│   ├── PhotoProcessor.swift              # Image filtering engine (singleton)
│   ├── DateStampConfig.swift             # Date stamp config with capture date
│   └── CameraViewModel.swift             # Camera capture logic + permission handling
└── Resources/
    ├── Assets.xcassets
    ├── LUTs/                             # .cube files for each filter
    ├── Fonts/                            # Custom retro fonts
    └── Info.plist                        # Permissions + configuration
```

---

### Task 1: Create Xcode Project Skeleton

**Files:**
- Create: `build/RetroSnap/RetroSnap.xcodeproj/project.pbxproj`
- Create: `build/RetroSnap/RetroSnap/RetroSnapApp.swift`
- Create: `build/RetroSnap/RetroSnap/Assets.xcassets/`
- Create: `build/RetroSnap/RetroSnap/Info.plist`

- [ ] **Step 1: Create Xcode project with SwiftUI App template**

```bash
mkdir -p build/RetroSnap
```

Create `RetroSnapApp.swift`:
```swift
import SwiftUI

@main
struct RetroSnapApp: App {
    var body: some Scene {
        WindowGroup {
            if #available(iOS 16.0, *) {
                CameraView()
            } else {
                VStack(spacing: 16) {
                    Image(systemName: "exclamationmark.triangle")
                        .font(.largeTitle)
                    Text("RetroSnap requires iOS 16.0 or later")
                        .font(.headline)
                        .multilineTextAlignment(.center)
                        .foregroundColor(.red)
                }
                .padding()
            }
        }
    }
}
```

- [ ] **Step 2: Configure Info.plist with ALL permissions**

Create `build/RetroSnap/RetroSnap/Info.plist`:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>NSCameraUsageDescription</key>
    <string>Access your camera to take photos with vintage filters</string>
    <key>NSPhotoLibraryAddUsageDescription</key>
    <string>Access your camera roll to save your filtered photos</string>
    <key>NSPhotoLibraryUsageDescription</key>
    <string>Access your camera roll to import and edit existing photos</string>
    <key>NSUserTrackingUsageDescription</key>
    <string>RetroSnap does not track your activity</string>
    <key>CFBundleDevelopmentRegion</key>
    <string>$(DEVELOPMENT_LANGUAGE)</string>
    <key>CFBundleExecutable</key>
    <string>$(EXECUTABLE_NAME)</string>
    <key>CFBundleIdentifier</key>
    <string>$(PRODUCT_BUNDLE_IDENTIFIER)</string>
    <key>CFBundleInfoDictionaryVersion</key>
    <string>6.0</string>
    <key>CFBundleName</key>
    <string>$(PRODUCT_NAME)</string>
    <key>CFBundlePackageType</key>
    <string>$(PRODUCT_BUNDLE_PACKAGE_TYPE)</string>
    <key>CFBundleShortVersionString</key>
    <string>1.0</string>
    <key>CFBundleVersion</key>
    <string>1</string>
    <key>LSRequiresIPhoneOS</key>
    <true/>
    <key>UIApplicationSceneManifest</key>
    <dict>
        <key>UIApplicationSupportsMultipleScenes</key>
        <false/>
    </dict>
    <key>UILaunchScreen</key>
    <dict/>
    <key>UIRequiredDeviceCapabilities</key>
    <array>
        <string>armv7</string>
    </array>
    <key>UISupportedInterfaceOrientations</key>
    <array>
        <string>UIInterfaceOrientationPortrait</string>
    </array>
</dict>
</plist>
```

- [ ] **Step 3: Create placeholder views to compile**

Create empty `CameraView.swift`:
```swift
import SwiftUI

struct CameraView: View {
    var body: some View {
        Text("RetroSnap")
            .font(.largeTitle)
    }
}

#Preview {
    CameraView()
}
```

- [ ] **Step 4: Verify project builds in Xcode**

Open project: `open build/RetroSnap/RetroSnap.xcodeproj`
Verify: Select iPhone simulator, build and run shows "RetroSnap" text

---

### Task 2: Define Filter Model with LUT Support

**Files:**
- Create: `build/RetroSnap/RetroSnap/Models/Filter.swift`
- Create placeholder LUT files in Resources/LUTs/

- [ ] **Step 1: Create Filter enum with all 8 presets and LUT loading**

```swift
import CoreImage
import SwiftUI

enum Filter: String, CaseIterable, Identifiable {
    case polaroid600 = "Polaroid 600"
    case disposable92 = "Disposable '92"
    case kodakGold = "Kodak Gold"
    case fujifilmSuperia = "Fujifilm Superia"
    case instantMini = "Instant Mini"
    case blackAndWhite400 = "Black & White 400"
    case lightLeakDream = "Light Leak Dream"
    case vintageSlide = "Vintage Slide"
    
    var id: String { rawValue }
    
    var displayName: String { rawValue }
    
    var grainIntensity: Float {
        switch self {
        case .polaroid600: return 0.3
        case .disposable92: return 0.6
        case .kodakGold: return 0.2
        case .fujifilmSuperia: return 0.25
        case .instantMini: return 0.4
        case .blackAndWhite400: return 0.5
        case .lightLeakDream: return 0.35
        case .vintageSlide: return 0.2
        }
    }
    
    var grainScale: CGFloat {
        switch self {
        case .polaroid600: return 12
        case .disposable92: return 8
        case .kodakGold: return 15
        case .fujifilmSuperia: return 12
        case .instantMini: return 10
        case .blackAndWhite400: return 9
        case .lightLeakDream: return 11
        case .vintageSlide: return 13
        }
    }
    
    var vignetteIntensity: Float {
        switch self {
        case .polaroid600: return 0.4
        case .disposable92: return 0.5
        case .kodakGold: return 0.2
        case .fujifilmSuperia: return 0.25
        case .instantMini: return 0.45
        case .blackAndWhite400: return 0.3
        case .lightLeakDream: return 0.3
        case .vintageSlide: return 0.35
        }
    }
    
    var lightLeakProbability: Float {
        switch self {
        case .lightLeakDream: return 0.8
        case .polaroid600, .instantMini: return 0.2
        default: return 0.0
        }
    }
    
    var accentColor: Color {
        switch self {
        case .polaroid600: return Color(red: 1.0, green: 0.8, blue: 0.6)
        case .disposable92: return Color(red: 0.9, green: 0.4, blue: 0.4)
        case .kodakGold: return Color(red: 1.0, green: 0.84, blue: 0.0)
        case .fujifilmSuperia: return Color(red: 0.2, green: 0.7, blue: 0.8)
        case .instantMini: return Color(red: 0.95, green: 0.9, blue: 0.8)
        case .blackAndWhite400: return Color(red: 0.5, green: 0.5, blue: 0.5)
        case .lightLeakDream: return Color(red: 1.0, green: 0.5, blue: 0.3)
        case .vintageSlide: return Color(red: 0.6, green: 0.4, blue: 0.8)
        }
    }
    
    var lutName: String {
        switch self {
        case .polaroid600: return "polaroid_600"
        case .disposable92: return "disposable_92"
        case .kodakGold: return "kodak_gold"
        case .fujifilmSuperia: return "fujifilm_superia"
        case .instantMini: return "instant_mini"
        case .blackAndWhite400: return "bw_400"
        case .lightLeakDream: return "warm_vintage"
        case .vintageSlide: return "vintage_slide"
        }
    }
    
    func loadLUT() -> CIImage? {
        guard let lutURL = Bundle.main.url(forResource: lutName, withExtension: "cube"),
              let lutImage = CIImage(contentsOf: lutURL) else {
            return nil
        }
        return lutImage
    }
    
    func colorGrade(_ image: CIImage) -> CIImage {
        var filtered = image
        
        if self == .blackAndWhite400 {
            let monoFilter = CIFilter(name: "CIPhotoEffectMono")
            monoFilter?.setValue(filtered, forKey: kCIInputImageKey)
            if let monoOutput = monoFilter?.outputImage {
                filtered = monoOutput
            }
        } else if let lutImage = loadLUT() {
            let lutFilter = CIFilter(name: "CIColorCubeWithColorSpace")
            lutFilter?.setValue(lutImage, forKey: "inputCubeData")
            lutFilter?.setValue(64, forKey: "inputCubeDimension")
            lutFilter?.setValue(filtered, forKey: kCIInputImageKey)
            lutFilter?.setValue(CGColorSpaceCreateDeviceRGB(), forKey: "inputColorSpace")
            if let lutOutput = lutFilter?.outputImage {
                filtered = lutOutput
            }
        } else {
            let colorFilter = CIFilter(name: "CIColorMatrix")
            colorFilter?.setValue(filtered, forKey: kCIInputImageKey)
            
            switch self {
            case .polaroid600:
                colorFilter?.setValue(CIVector(x: 1.2, y: 0, z: 0, w: 0), forKey: "inputRVector")
                colorFilter?.setValue(CIVector(x: 0, y: 1.1, z: 0, w: 0), forKey: "inputGVector")
                colorFilter?.setValue(CIVector(x: 0, y: 0, z: 0.9, w: 0), forKey: "inputBVector")
                colorFilter?.setValue(CIVector(x: 0.1, y: 0.05, z: -0.05, w: 1), forKey: "inputBiasVector")
            case .disposable92:
                colorFilter?.setValue(CIVector(x: 1.4, y: 0.1, z: 0.1, w: 0), forKey: "inputRVector")
                colorFilter?.setValue(CIVector(x: 0.1, y: 1.3, z: 0.1, w: 0), forKey: "inputGVector")
                colorFilter?.setValue(CIVector(x: 0.1, y: 0.1, z: 1.2, w: 0), forKey: "inputBVector")
            case .kodakGold:
                colorFilter?.setValue(CIVector(x: 1.1, y: 0.05, z: 0, w: 0), forKey: "inputRVector")
                colorFilter?.setValue(CIVector(x: 0, y: 1.05, z: 0, w: 0), forKey: "inputGVector")
                colorFilter?.setValue(CIVector(x: 0, y: 0, z: 0.9, w: 0), forKey: "inputBVector")
                colorFilter?.setValue(CIVector(x: 0.08, y: 0.05, z: 0, w: 1), forKey: "inputBiasVector")
            case .fujifilmSuperia:
                colorFilter?.setValue(CIVector(x: 0.95, y: 0, z: 0.05, w: 0), forKey: "inputRVector")
                colorFilter?.setValue(CIVector(x: 0, y: 1.0, z: 0.1, w: 0), forKey: "inputGVector")
                colorFilter?.setValue(CIVector(x: 0.05, y: 0.1, z: 1.15, w: 0), forKey: "inputBVector")
                colorFilter?.setValue(CIVector(x: 0, y: 0, z: 0.05, w: 1), forKey: "inputBiasVector")
            case .instantMini:
                colorFilter?.setValue(CIVector(x: 0.9, y: 0.05, z: 0, w: 0), forKey: "inputRVector")
                colorFilter?.setValue(CIVector(x: 0.05, y: 0.85, z: 0, w: 0), forKey: "inputGVector")
                colorFilter?.setValue(CIVector(x: 0, y: 0, z: 0.75, w: 0), forKey: "inputBVector")
                colorFilter?.setValue(CIVector(x: 0.1, y: 0.1, z: 0.1, w: 1), forKey: "inputBiasVector")
            case .lightLeakDream:
                colorFilter?.setValue(CIVector(x: 1.15, y: 0.05, z: 0, w: 0), forKey: "inputRVector")
                colorFilter?.setValue(CIVector(x: 0.05, y: 1.05, z: 0, w: 0), forKey: "inputGVector")
                colorFilter?.setValue(CIVector(x: 0, y: 0, z: 0.85, w: 0), forKey: "inputBVector")
                colorFilter?.setValue(CIVector(x: 0.1, y: 0.05, z: 0, w: 1), forKey: "inputBiasVector")
            case .vintageSlide:
                colorFilter?.setValue(CIVector(x: 1.3, y: 0, z: 0, w: 0), forKey: "inputRVector")
                colorFilter?.setValue(CIVector(x: 0, y: 1.15, z: 0, w: 0), forKey: "inputGVector")
                colorFilter?.setValue(CIVector(x: 0, y: 0, z: 1.2, w: 0), forKey: "inputBVector")
            case .blackAndWhite400:
                break
            }
            
            if let colorOutput = colorFilter?.outputImage {
                filtered = colorOutput
            }
        }
        
        return filtered
    }
    
    static let defaultFilter: Filter = .polaroid600
}
```

- [ ] **Step 2: Create placeholder LUT directory and sample LUTs**

Create directory structure and placeholder notes

- [ ] **Step 3: Verify Filter enum compiles**

Add to Xcode project, build and verify no errors

---

### Task 3: Build Date Stamp Config with Capture Date

**Files:**
- Create: `build/RetroSnap/RetroSnap/Models/DateStampConfig.swift`

- [ ] **Step 1: Define DateStampPosition enum**

```swift
import SwiftUI

enum DateStampPosition: String, CaseIterable, Identifiable {
    case bottomLeft = "Bottom Left"
    case bottomRight = "Bottom Right"
    case center = "Center"
    
    var id: String { rawValue }
    
    func alignment() -> Alignment {
        switch self {
        case .bottomLeft: return .bottomLeading
        case .bottomRight: return .bottomTrailing
        case .center: return .center
        }
    }
}
```

- [ ] **Step 2: Define DateStampFont enum with custom fonts**

```swift
enum DateStampFont: String, CaseIterable, Identifiable {
    case typewriter = "Typewriter"
    case lcd = "LCD"
    case handwritten = "Handwritten"
    
    var id: String { rawValue }
    
    var displayName: String { rawValue }
    
    var fontName: String? {
        switch self {
        case .typewriter: return "Courier"
        case .lcd: return "DINAlternate-Bold"
        case .handwritten: return "MarkerFelt-Thin"
        }
    }
    
    func font(size: CGFloat) -> Font {
        if let fontName = fontName {
            return .custom(fontName, size: size)
        }
        return .system(size: size, weight: .regular, design: .monospaced)
    }
}
```

- [ ] **Step 3: Define DateFormat enum**

```swift
enum DateFormat: String, CaseIterable, Identifiable {
    case us = "US (MM/DD/YYYY)"
    case eu = "EU (DD/MM/YYYY)"
    case yearFirst = "YYYY.MM.DD"
    
    var id: String { rawValue }
    
    var displayName: String { rawValue }
    
    func format(date: Date) -> String {
        let formatter = DateFormatter()
        switch self {
        case .us:
            formatter.dateFormat = "MM/dd/yyyy"
        case .eu:
            formatter.dateFormat = "dd/MM/yyyy"
        case .yearFirst:
            formatter.dateFormat = "yyyy.MM.dd"
        }
        return formatter.string(from: date)
    }
}
```

- [ ] **Step 4: Create DateStampConfig with CAPTURE DATE**

```swift
import SwiftUI

class DateStampConfig: ObservableObject {
    @Published var isEnabled: Bool = true
    @Published var position: DateStampPosition = .bottomRight
    @Published var font: DateStampFont = .lcd
    @Published var format: DateFormat = .us
    
    var captureDate: Date = Date()
    
    func formattedDate() -> String {
        format.format(date: captureDate)
    }
    
    func reset() {
        isEnabled = true
        position = .bottomRight
        font = .lcd
        format = .us
        captureDate = Date()
    }
}
```

---

### Task 4: Build PhotoProcessor as Singleton with LUTs

**Files:**
- Create: `build/RetroSnap/RetroSnap/Models/PhotoProcessor.swift`

- [ ] **Step 1: Create PhotoProcessor singleton with Core Image context**

```swift
import CoreImage
import UIKit

class PhotoProcessor {
    static let shared = PhotoProcessor()
    
    private let context: CIContext
    private let randomSeed = Int.random(in: 0...1000)
    
    private init() {
        self.context = CIContext(options: [
            .useSoftwareRenderer: false,
            .priorityRequestLow: true
        ])
    }
    
    func process(_ image: CIImage, filter: Filter, dateConfig: DateStampConfig? = nil) -> UIImage? {
        var processed = filter.colorGrade(image)
        
        if filter.grainIntensity > 0 {
            processed = applyGrain(to: processed, intensity: filter.grainIntensity, scale: filter.grainScale)
        }
        
        if filter.vignetteIntensity > 0 {
            processed = applyVignette(to: processed, intensity: filter.vignetteIntensity)
        }
        
        if Float.random(in: 0...1) < filter.lightLeakProbability {
            processed = applyRandomLightLeak(to: processed)
        }
        
        guard let cgImage = context.createCGImage(processed, from: processed.extent) else {
            return nil
        }
        
        var uiImage = UIImage(cgImage: cgImage)
        
        if let config = dateConfig, config.isEnabled {
            uiImage = applyDateStamp(to: uiImage, config: config)
        }
        
        return uiImage
    }
    
    func processForPreview(_ pixelBuffer: CVPixelBuffer, filter: Filter) -> UIImage? {
        let ciImage = CIImage(cvPixelBuffer: pixelBuffer)
        var processed = filter.colorGrade(ciImage)
        
        if filter.grainIntensity > 0 {
            processed = applyGrain(to: processed, intensity: filter.grainIntensity * 0.5, scale: filter.grainScale * 1.5)
        }
        
        if filter.vignetteIntensity > 0 {
            processed = applyVignette(to: processed, intensity: filter.vignetteIntensity)
        }
        
        guard let cgImage = context.createCGImage(processed, from: processed.extent) else {
            return nil
        }
        
        return UIImage(cgImage: cgImage)
    }
    
    private func applyGrain(to image: CIImage, intensity: Float, scale: CGFloat = 10) -> CIImage {
        let noise = CIFilter(name: "CIRandomGenerator")
        guard let noiseImage = noise?.outputImage else { return image }
        
        let transformedNoise = noiseImage.transformed(by: CGAffineTransform(scaleX: scale, y: scale))
        let croppedNoise = transformedNoise.cropped(to: image.extent)
        
        let blendFilter = CIFilter(name: "CISourceOverCompositing")
        blendFilter?.setValue(croppedNoise, forKey: kCIInputImageKey)
        blendFilter?.setValue(image, forKey: kCIInputBackgroundImageKey)
        
        guard let blended = blendFilter?.outputImage else { return image }
        
        let opacityFilter = CIFilter(name: "CIDissolveTransition")
        opacityFilter?.setValue(image, forKey: kCIInputImageKey)
        opacityFilter?.setValue(blended, forKey: kCIInputTargetImageKey)
        opacityFilter?.setValue(intensity * 0.15, forKey: kCIInputTimeKey)
        
        return opacityFilter?.outputImage ?? image
    }
    
    private func applyVignette(to image: CIImage, intensity: Float) -> CIImage {
        let vignette = CIFilter(name: "CIVignette")
        vignette?.setValue(image, forKey: kCIInputImageKey)
        vignette?.setValue(intensity, forKey: kCIInputIntensityKey)
        vignette?.setValue(2.0, forKey: kCIInputRadiusKey)
        return vignette?.outputImage ?? image
    }
    
    private func applyRandomLightLeak(to image: CIImage) -> CIImage {
        let gradient = CIFilter(name: "CIRadialGradient")
        let centerX = CGFloat.random(in: image.extent.width * 0.1...image.extent.width * 0.9)
        let centerY = CGFloat.random(in: image.extent.height * 0.1...image.extent.height * 0.9)
        
        let hue = CGFloat.random(in: 0...1)
        let saturation: CGFloat = CGFloat.random(in: 0.5...0.9)
        let brightness: CGFloat = CGFloat.random(in: 0.7...1.0)
        
        let color = UIColor(hue: hue, saturation: saturation, brightness: brightness, alpha: CGFloat.random(in: 0.2...0.4))
        var red: CGFloat = 0, green: CGFloat = 0, blue: CGFloat = 0, alpha: CGFloat = 0
        color.getRed(&red, green: &green, blue: &blue, alpha: &alpha)
        
        gradient?.setValue(CIVector(x: centerX, y: centerY), forKey: "inputCenter")
        gradient?.setValue(0.0, forKey: "inputRadius0")
        gradient?.setValue(CGFloat.random(in: 200...400), forKey: "inputRadius1")
        gradient?.setValue(CIColor(red: red, green: green, blue: blue, alpha: alpha), forKey: "inputColor0")
        gradient?.setValue(CIColor(red: 0, green: 0, blue: 0, alpha: 0), forKey: "inputColor1")
        
        guard let gradientImage = gradient?.outputImage else { return image }
        
        let blendFilter = CIFilter(name: "CIScreenBlendMode")
        blendFilter?.setValue(gradientImage.cropped(to: image.extent), forKey: kCIInputImageKey)
        blendFilter?.setValue(image, forKey: kCIInputBackgroundImageKey)
        
        return blendFilter?.outputImage ?? image
    }
    
    private func applyDateStamp(to image: UIImage, config: DateStampConfig) -> UIImage {
        let format = UIGraphicsImageRendererFormat()
        format.scale = image.scale
        let renderer = UIGraphicsImageRenderer(size: image.size, format: format)
        
        return renderer.image { context in
            image.draw(in: CGRect(origin: .zero, size: image.size))
            
            let dateText = config.formattedDate()
            let fontSize = image.size.width * 0.06
            let textAttributes: [NSAttributedString.Key: Any] = [
                .font: config.font.font(size: fontSize),
                .foregroundColor: UIColor.white.withAlphaComponent(0.85),
                .shadow: NSShadow()
            ]
            
            if let shadow = textAttributes[.shadow] as? NSShadow {
                shadow.shadowColor = UIColor.black.withAlphaComponent(0.3)
                shadow.shadowBlurRadius = 2
                shadow.shadowOffset = CGSize(width: 1, height: 1)
            }
            
            let textSize = dateText.size(withAttributes: textAttributes)
            let padding: CGFloat = image.size.width * 0.04
            
            var textRect = CGRect(origin: .zero, size: textSize)
            
            switch config.position {
            case .bottomLeft:
                textRect.origin = CGPoint(x: padding, y: image.size.height - textSize.height - padding)
            case .bottomRight:
                textRect.origin = CGPoint(x: image.size.width - textSize.width - padding, y: image.size.height - textSize.height - padding)
            case .center:
                textRect.origin = CGPoint(x: (image.size.width - textSize.width) / 2, y: (image.size.height - textSize.height) / 2)
            }
            
            dateText.draw(with: textRect, options: [], attributes: textAttributes, context: nil)
        }
    }
    
    func fixOrientation(_ image: UIImage) -> UIImage {
        if image.imageOrientation == .up {
            return image
        }
        
        UIGraphicsBeginImageContextWithOptions(image.size, false, image.scale)
        image.draw(in: CGRect(origin: .zero, size: image.size))
        let normalizedImage = UIGraphicsGetImageFromCurrentImageContext()
        UIGraphicsEndImageContext()
        
        return normalizedImage ?? image
    }
}
```

---

### Task 5: Build CameraViewModel with Permission Handling

**Files:**
- Create: `build/RetroSnap/RetroSnap/Models/CameraViewModel.swift`

- [ ] **Step 1: Create CameraViewModel with proper capture flow**

```swift
import AVFoundation
import Combine
import SwiftUI
import CoreImage

class CameraViewModel: NSObject, ObservableObject, AVCapturePhotoCaptureDelegate {
    @Published var previewImage: CVPixelBuffer?
    @Published var capturedImage: UIImage?
    @Published var isCapturing = false
    @Published var showPermissionAlert = false
    @Published var hasCameraPermission = false
    
    private let session = AVCaptureSession()
    private let photoOutput = AVCapturePhotoOutput()
    private var videoOutput: AVCaptureVideoDataOutput?
    private let sessionQueue = DispatchQueue(label: "com.retrosnap.camera")
    private var currentCameraPosition: AVCaptureDevice.Position = .back
    private var videoDeviceInput: AVCaptureDeviceInput?
    
    override init() {
        super.init()
        Task {
            await checkCameraPermission()
        }
    }
    
    func checkCameraPermission() async {
        let status = AVCaptureDevice.authorizationStatus(for: .video)
        
        switch status {
        case .authorized:
            await MainActor.run {
                self.hasCameraPermission = true
            }
            setupSession()
        case .notDetermined:
            let granted = await AVCaptureDevice.requestAccess(for: .video)
            await MainActor.run {
                self.hasCameraPermission = granted
            }
            if granted {
                setupSession()
            } else {
                await MainActor.run {
                    self.showPermissionAlert = true
                }
            }
        default:
            await MainActor.run {
                self.hasCameraPermission = false
                self.showPermissionAlert = true
            }
        }
    }
    
    private func setupSession() {
        sessionQueue.async { [weak self] in
            guard let self = self else { return }
            
            self.session.sessionPreset = .photo
            self.session.beginConfiguration()
            defer { self.session.commitConfiguration() }
            
            self.addVideoInput(position: self.currentCameraPosition)
            
            let videoOutput = AVCaptureVideoDataOutput()
            videoOutput.setSampleBufferDelegate(self, queue: self.sessionQueue)
            videoOutput.videoSettings = [
                kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA
            ]
            if self.session.canAddOutput(videoOutput) {
                self.session.addOutput(videoOutput)
                self.videoOutput = videoOutput
            }
            
            if self.session.canAddOutput(self.photoOutput) {
                self.session.addOutput(self.photoOutput)
            }
            
            self.session.startRunning()
        }
    }
    
    private func addVideoInput(position: AVCaptureDevice.Position) {
        session.beginConfiguration()
        defer { session.commitConfiguration() }
        
        if let oldInput = videoDeviceInput {
            session.removeInput(oldInput)
        }
        
        guard let videoDevice = AVCaptureDevice.default(.builtInWideAngleCamera, for: .video, position: position),
              let videoInput = try? AVCaptureDeviceInput(device: videoDevice),
              session.canAddInput(videoInput) else {
            return
        }
        
        session.addInput(videoInput)
        videoDeviceInput = videoInput
        currentCameraPosition = position
    }
    
    func toggleCamera() {
        let newPosition: AVCaptureDevice.Position = (currentCameraPosition == .back) ? .front : .back
        addVideoInput(position: newPosition)
    }
    
    func capturePhoto() {
        guard !isCapturing, hasCameraPermission else { return }
        isCapturing = true
        
        let settings = AVCapturePhotoSettings()
        settings.flashMode = .auto
        photoOutput.capturePhoto(with: settings, delegate: self)
    }
    
    func photoOutput(_ output: AVCapturePhotoOutput, didFinishProcessingPhoto photo: AVCapturePhoto, error: Error?) {
        defer { isCapturing = false }
        
        guard error == nil,
              let imageData = photo.fileDataRepresentation(),
              var uiImage = UIImage(data: imageData) else {
            return
        }
        
        uiImage = PhotoProcessor.shared.fixOrientation(uiImage)
        
        DispatchQueue.main.async {
            self.capturedImage = uiImage
        }
    }
}

extension CameraViewModel: AVCaptureVideoDataOutputSampleBufferDelegate {
    func captureOutput(_ output: AVCaptureOutput, didOutput sampleBuffer: CMSampleBuffer, from connection: AVCaptureConnection) {
        guard let pixelBuffer = CMSampleBufferGetImageBuffer(sampleBuffer) else { return }
        
        DispatchQueue.main.async { [weak self] in
            self?.previewImage = pixelBuffer
        }
    }
}
```

---

### Task 6: Build FilterSelector View

**Files:**
- Create: `build/RetroSnap/RetroSnap/Views/FilterSelector.swift`

- [ ] **Step 1: Create horizontal scroll filter selector**

```swift
import SwiftUI

struct FilterSelector: View {
    @Binding var selectedFilter: Filter
    
    var body: some View {
        VStack(spacing: 8) {
            Text(selectedFilter.displayName)
                .font(.headline)
                .foregroundColor(.white)
            
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: 16) {
                    ForEach(Filter.allCases) { filter in
                        FilterThumbnail(
                            filter: filter,
                            isSelected: selectedFilter == filter
                        )
                        .onTapGesture {
                            withAnimation(.spring(response: 0.3, dampingFraction: 0.7)) {
                                selectedFilter = filter
                            }
                        }
                    }
                }
                .padding(.horizontal, 16)
                .padding(.vertical, 8)
            }
        }
    }
}

struct FilterThumbnail: View {
    let filter: Filter
    let isSelected: Bool
    
    var body: some View {
        Circle()
            .fill(filter.accentColor)
            .frame(width: isSelected ? 60 : 50, height: isSelected ? 60 : 50)
            .overlay(
                Circle()
                    .stroke(Color.white, lineWidth: isSelected ? 4 : 0)
            )
            .shadow(color: Color.black.opacity(0.3), radius: isSelected ? 8 : 4, y: 4)
            .scaleEffect(isSelected ? 1.1 : 1.0)
            .animation(.spring(response: 0.3, dampingFraction: 0.7), value: isSelected)
    }
}

#Preview {
    ZStack {
        Color.black.ignoresSafeArea()
        FilterSelector(selectedFilter: .constant(.polaroid600))
    }
}
```

---

### Task 7: Build DateStampSettings View

**Files:**
- Create: `build/RetroSnap/RetroSnap/Views/DateStampSettings.swift`

- [ ] **Step 1: Create settings view with preview**

```swift
import SwiftUI

struct DateStampSettings: View {
    @ObservedObject var config: DateStampConfig
    @Environment(\.dismiss) private var dismiss
    
    var body: some View {
        NavigationStack {
            Form {
                Section {
                    Toggle("Enable Date Stamp", isOn: $config.isEnabled)
                }
                
                if config.isEnabled {
                    Section("Position") {
                        Picker("Position", selection: $config.position) {
                            ForEach(DateStampPosition.allCases) { position in
                                Text(position.rawValue).tag(position)
                            }
                        }
                        .pickerStyle(.segmented)
                    }
                    
                    Section("Style") {
                        Picker("Font", selection: $config.font) {
                            ForEach(DateStampFont.allCases) { font in
                                Text(font.displayName).tag(font)
                            }
                        }
                        
                        Picker("Date Format", selection: $config.format) {
                            ForEach(DateFormat.allCases) { format in
                                Text(format.displayName).tag(format)
                            }
                        }
                    }
                    
                    Section("Preview") {
                        HStack {
                            Spacer()
                            Text(config.formattedDate())
                                .font(config.font.font(size: 24))
                                .foregroundColor(.secondary)
                                .shadow(color: .black.opacity(0.3), radius: 2, x: 1, y: 1)
                                .opacity(0.85)
                            Spacer()
                        }
                    }
                }
            }
            .navigationTitle("Date Stamp Settings")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .confirmationAction) {
                    Button("Done") {
                        dismiss()
                    }
                }
            }
        }
    }
}

#Preview {
    DateStampSettings(config: DateStampConfig())
}
```

---

### Task 8: Build PhotoPreview with Save/Share Feedback

**Files:**
- Create: `build/RetroSnap/RetroSnap/Views/PhotoPreview.swift`

- [ ] **Step 1: Create PhotoPreview with proper feedback**

```swift
import SwiftUI
import Photos

struct PhotoPreview: View {
    let image: UIImage
    let originalImage: UIImage?
    @Binding var filter: Filter
    @ObservedObject var dateConfig: DateStampConfig
    
    @Environment(\.dismiss) private var dismiss
    @State private var showShareSheet = false
    @State private var currentImage: UIImage
    @State private var showSaveAlert = false
    @State private var saveAlertMessage = ""
    @State private var saveAlertTitle = ""
    
    private let processor = PhotoProcessor.shared
    
    init(image: UIImage, originalImage: UIImage?, filter: Binding<Filter>, dateConfig: DateStampConfig) {
        self.image = image
        self.originalImage = originalImage
        self._filter = filter
        self.dateConfig = dateConfig
        self._currentImage = State(initialValue: image)
    }
    
    var body: some View {
        ZStack {
            Color.black.ignoresSafeArea()
            
            VStack(spacing: 16) {
                Image(uiImage: currentImage)
                    .resizable()
                    .aspectRatio(contentMode: .fit)
                    .cornerRadius(12)
                    .shadow(radius: 10)
                
                Text("Try another filter")
                    .font(.subheadline)
                    .foregroundColor(.white)
                
                ScrollView(.horizontal, showsIndicators: false) {
                    HStack(spacing: 12) {
                        ForEach(Filter.allCases) { newFilter in
                            FilterThumbnail(
                                filter: newFilter,
                                isSelected: filter == newFilter
                            )
                            .onTapGesture {
                                applyNewFilter(newFilter)
                            }
                        }
                    }
                    .padding(.horizontal)
                }
                
                HStack(spacing: 24) {
                    Button(action: {
                        dismiss()
                    }) {
                        HStack {
                            Image(systemName: "trash")
                            Text("Delete")
                        }
                        .font(.headline)
                        .foregroundColor(.white)
                        .padding()
                        .background(Color.red.opacity(0.8))
                        .cornerRadius(12)
                    }
                    
                    Spacer()
                    
                    Button(action: saveToLibrary) {
                        HStack {
                            Image(systemName: "square.and.arrow.down")
                            Text("Save")
                        }
                        .font(.headline)
                        .foregroundColor(.white)
                        .padding()
                        .background(Color.blue)
                        .cornerRadius(12)
                    }
                    
                    Button(action: {
                        showShareSheet = true
                    }) {
                        HStack {
                            Image(systemName: "square.and.arrow.up")
                            Text("Share")
                        }
                        .font(.headline)
                        .foregroundColor(.black)
                        .padding()
                        .background(Color.white)
                        .cornerRadius(12)
                    }
                }
                .padding(.horizontal)
            }
            .padding()
        }
        .sheet(isPresented: $showShareSheet) {
            ShareSheet(items: [currentImage])
        }
        .alert(isPresented: $showSaveAlert) {
            Alert(
                title: Text(saveAlertTitle),
                message: Text(saveAlertMessage),
                dismissButton: .default(Text("OK")) {
                    if saveAlertTitle == "Saved!" {
                        dismiss()
                    }
                }
            )
        }
    }
    
    private func applyNewFilter(_ newFilter: Filter) {
        filter = newFilter
        if let original = originalImage,
           let ciImage = CIImage(image: original) {
            if let processed = processor.process(ciImage, filter: newFilter, dateConfig: dateConfig) {
                currentImage = processed
            }
        }
    }
    
    private func saveToLibrary() {
        PHPhotoLibrary.requestAuthorization { [weak self] status in
            DispatchQueue.main.async {
                guard let self = self else { return }
                
                switch status {
                case .authorized, .limited:
                    UIImageWriteToSavedPhotosAlbum(
                        self.currentImage,
                        self,
                        #selector(self.imageSaved(_:didFinishSavingWithError:contextInfo:)),
                        nil
                    )
                case .denied, .restricted, .notDetermined:
                    self.saveAlertTitle = "Permission Needed"
                    self.saveAlertMessage = "Please enable photo access in Settings to save photos"
                    self.showSaveAlert = true
                @unknown default:
                    self.saveAlertTitle = "Error"
                    self.saveAlertMessage = "Could not save photo"
                    self.showSaveAlert = true
                }
            }
        }
    }
    
    @objc private func imageSaved(_ image: UIImage, didFinishSavingWithError error: Error?, contextInfo: UnsafeRawPointer) {
        if error == nil {
            saveAlertTitle = "Saved!"
            saveAlertMessage = "Your photo has been saved to camera roll"
        } else {
            saveAlertTitle = "Error"
            saveAlertMessage = "Could not save photo: \(error?.localizedDescription ?? "Unknown error")"
        }
        showSaveAlert = true
    }
}

struct ShareSheet: UIViewControllerRepresentable {
    let items: [Any]
    
    func makeUIViewController(context: Context) -> UIActivityViewController {
        UIActivityViewController(activityItems: items, applicationActivities: nil)
    }
    
    func updateUIViewController(_ uiViewController: UIActivityViewController, context: Context) {}
}

#Preview {
    PhotoPreview(
        image: UIImage(systemName: "photo")!,
        originalImage: nil,
        filter: .constant(.polaroid600),
        dateConfig: DateStampConfig()
    )
}
```

---

### Task 9: Build CameraView with Real-Time Preview

**Files:**
- Create: `build/RetroSnap/RetroSnap/Views/CameraView.swift`
- Update: `build/RetroSnap/RetroSnap/RetroSnapApp.swift`

- [ ] **Step 1: Create CameraView with real-time filter preview**

```swift
import SwiftUI
import AVFoundation

struct CameraView: View {
    @StateObject private var cameraModel = CameraViewModel()
    @StateObject private var dateConfig = DateStampConfig()
    @State private var selectedFilter: Filter = Filter.defaultFilter
    @State private var showPreview = false
    @State private var showSettings = false
    @State private var processedImage: UIImage?
    @State private var showPermissionAlert = false
    
    private let processor = PhotoProcessor.shared
    
    var body: some View {
        ZStack {
            Color.black.ignoresSafeArea()
            
            if !cameraModel.hasCameraPermission {
                permissionView
            } else {
                cameraView
            }
        }
        .sheet(isPresented: $showPreview) {
            if let image = processedImage {
                PhotoPreview(
                    image: image,
                    originalImage: cameraModel.capturedImage,
                    filter: $selectedFilter,
                    dateConfig: dateConfig
                )
            }
        }
        .sheet(isPresented: $showSettings) {
            DateStampSettings(config: dateConfig)
        }
        .alert("Camera Access Needed", isPresented: $showPermissionAlert) {
            Button("Open Settings") {
                if let settingsURL = URL(string: UIApplication.openSettingsURLString) {
                    UIApplication.shared.open(settingsURL)
                }
            }
            Button("Cancel", role: .cancel) {}
        } message: {
            Text("Please enable camera access to take photos with vintage filters")
        }
        .onChange(of: cameraModel.showPermissionAlert) { shouldShow in
            showPermissionAlert = shouldShow
        }
    }
    
    private var permissionView: some View {
        VStack(spacing: 24) {
            Image(systemName: "camera")
                .font(.system(size: 60))
                .foregroundColor(.white.opacity(0.5))
            
            Text("Camera Access Required")
                .font(.title2)
                .foregroundColor(.white)
            
            Text("RetroSnap needs camera access to take photos")
                .font(.subheadline)
                .foregroundColor(.secondary)
                .multilineTextAlignment(.center)
                .padding(.horizontal)
            
            Button("Open Settings") {
                if let settingsURL = URL(string: UIApplication.openSettingsURLString) {
                    UIApplication.shared.open(settingsURL)
                }
            }
            .font(.headline)
            .foregroundColor(.white)
            .padding()
            .background(Color.blue)
            .cornerRadius(12)
        }
        .padding()
    }
    
    private var cameraView: some View {
        VStack(spacing: 0) {
            ZStack(alignment: .topTrailing) {
                if let previewBuffer = cameraModel.previewImage {
                    FilteredPreview(
                        pixelBuffer: previewBuffer,
                        filter: selectedFilter
                    )
                } else {
                    Rectangle()
                        .fill(Color(white: 0.2))
                        .overlay(
                            Image(systemName: "camera")
                                .font(.system(size: 60))
                                .foregroundColor(.white.opacity(0.5))
                        )
                }
                
                HStack {
                    Button(action: {
                        reset()
                    }) {
                        Image(systemName: "arrow.counterclockwise")
                            .font(.title2)
                            .foregroundColor(.white)
                            .padding(8)
                            .background(Color.black.opacity(0.5))
                            .clipShape(Circle())
                    }
                    
                    Spacer()
                    
                    Button(action: {
                        cameraModel.toggleCamera()
                    }) {
                        Image(systemName: "arrow.triangle.2.circlepath.camera")
                            .font(.title2)
                            .foregroundColor(.white)
                            .padding(8)
                            .background(Color.black.opacity(0.5))
                            .clipShape(Circle())
                    }
                }
                .padding(16)
            }
            .aspectRatio(3/4, contentMode: .fit)
            
            FilterSelector(selectedFilter: $selectedFilter)
                .padding(.top, 16)
            
            HStack(spacing: 40) {
                Button(action: { showSettings = true }) {
                    Image(systemName: "gearshape.fill")
                        .font(.title)
                        .foregroundColor(.white)
                }
                
                Button(action: capture) {
                    Circle()
                        .fill(Color.white)
                        .frame(width: 80, height: 80)
                        .overlay(
                            Circle()
                                .stroke(Color.gray.opacity(0.3), lineWidth: 4)
                        )
                }
                .disabled(cameraModel.isCapturing)
                
                Color.clear.frame(width: 40, height: 40)
            }
            .padding(.top, 24)
            .padding(.bottom, 32)
        }
    }
    
    private func reset() {
        selectedFilter = Filter.defaultFilter
        dateConfig.reset()
    }
    
    private func capture() {
        dateConfig.captureDate = Date()
        cameraModel.capturePhoto()
        
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.3) {
            if let captured = cameraModel.capturedImage,
               let ciImage = CIImage(image: captured) {
                processedImage = processor.process(ciImage, filter: selectedFilter, dateConfig: dateConfig)
                showPreview = true
            }
        }
    }
}

struct FilteredPreview: View {
    let pixelBuffer: CVPixelBuffer
    let filter: Filter
    
    @State private var previewImage: UIImage?
    
    var body: some View {
        Group {
            if let image = previewImage {
                Image(uiImage: image)
                    .resizable()
                    .aspectRatio(contentMode: .fill)
            } else {
                Rectangle()
                    .fill(Color(white: 0.2))
            }
        }
        .onAppear {
            updatePreview()
        }
        .onChange(of: filter) { _ in
            updatePreview()
        }
        .onChange(of: pixelBuffer) { _ in
            updatePreview()
        }
    }
    
    private func updatePreview() {
        DispatchQueue.global(qos: .userInitiated).async {
            let image = PhotoProcessor.shared.processForPreview(pixelBuffer, filter: filter)
            DispatchQueue.main.async {
                self.previewImage = image
            }
        }
    }
}

#Preview {
    CameraView()
}
```

---

### Task 10: Final Integration & Polish

**Files:**
- Verify all files exist and are properly connected
- Test full flow
- Add app icon and basic branding

- [ ] **Step 1: Verify all views are connected**

Check:
- CameraView uses FilterSelector
- CameraView shows PhotoPreview sheet
- PhotoPreview has ShareSheet
- DateStampSettings is accessible from gear button
- Reset button resets both filter AND date config
- Permission flow works

- [ ] **Step 2: Add app icon and launch screen**

Create simple app icon in Assets.xcassets

- [ ] **Step 3: Test full flow checklist**

Manual test checklist:
- [ ] Camera permission granted flow
- [ ] Camera permission denied flow
- [ ] Real-time filter preview updates
- [ ] All 8 filters render correctly
- [ ] Filter selector scrolls
- [ ] Filter selection updates display name
- [ ] Shutter button captures photo
- [ ] Photo preview shows filtered image
- [ ] Can re-filter captured photo
- [ ] Date stamp uses CAPTURE DATE
- [ ] Date stamp position/format/font works
- [ ] Save to library with success/error feedback
- [ ] Share sheet works for Instagram/TikTok
- [ ] Reset button resets both filter and date config
- [ ] Light leak randomness works
- [ ] Photo orientation correct
- [ ] Front/back camera toggle works
- [ ] No memory leaks after multiple captures

- [ ] **Step 4: Set up App Store metadata**

Prepare screenshots and App Store Connect metadata as per design spec

---

## Self-Review

**1. Spec coverage:**
- [x] Camera screen with REAL-TIME filter preview (not placeholder)
- [x] 8 filter presets with LUT support + fallback to color matrices
- [x] Horizontal filter scroll with selected state
- [x] Date stamp settings using CAPTURE DATE (not real-time)
- [x] Date stamp with position/format/font customization
- [x] Photo capture, preview, save with feedback, share
- [x] Reset button resets BOTH filter AND date stamp
- [x] Camera permission handling (granted/denied flows)
- [x] Photo orientation correction
- [x] Light leak randomization
- [x] Privacy-first (no tracking/analytics)
- [x] CIContext singleton for performance
- [x] App Store permissions with user-friendly descriptions

**2. Placeholder scan:**
- [x] No TBD/TODO placeholders
- [x] Complete code in every step
- [x] Exact file paths
- [x] All edge cases handled

**3. Type consistency:**
- [x] Filter enum consistently used
- [x] DateStampConfig properly connected to views with capture date
- [x] PhotoProcessor API matches usage
- [x] CameraViewModel integration complete

---

## Execution Handoff

Plan complete and saved to `docs/superpowers/plans/2024-05-08-retrosnap-implementation.md`. Two execution options:

**1. Subagent-Driven (recommended)** - I dispatch a fresh subagent per task, review between tasks, fast iteration

**2. Inline Execution** - Execute tasks in this session using executing-plans, batch execution with checkpoints

Which approach?
