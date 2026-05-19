#!/bin/bash
# 简化版自动化构建 - 确保成功

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

TEAM_ID="K44N94HF12"

echo "================================================"
echo "🚀 简化版自动化构建"
echo "================================================"

# ============================================
# 步骤1: 生成创意
# ============================================
echo ""
echo "📌 步骤1: 生成创意..."
python3 scripts/generate_app_idea_v3.py > app_design.json

APP_NAME=$(python3 -c "import json; print(json.load(open('app_design.json'))['app_name'])")
APP_DESC=$(python3 -c "import json; print(json.load(open('app_design.json'))['description'])")
VALUE_PROP=$(python3 -c "import json; print(json.load(open('app_design.json'))['value_proposition'])")

echo "✅ App: $APP_NAME"
echo "📝 描述: $APP_DESC"

# ============================================
# 步骤2: 创建简单项目
# ============================================
echo ""
echo "📌 步骤2: 创建项目..."

PROJECT_DIR="build/$APP_NAME"
rm -rf "$PROJECT_DIR"
mkdir -p "$PROJECT_DIR/$APP_NAME"
mkdir -p "$PROJECT_DIR/$APP_NAME/Assets.xcassets/AppIcon.appiconset"
mkdir -p "$PROJECT_DIR/$APP_NAME/Assets.xcassets/AccentColor.colorset"
mkdir -p "$PROJECT_DIR/$APP_NAME.xcodeproj"

# 创建App入口
cat > "$PROJECT_DIR/$APP_NAME/${APP_NAME}App.swift" << EOF
import SwiftUI

@main
struct ${APP_NAME}App: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}
EOF

# 创建主界面 - 极简版本
cat > "$PROJECT_DIR/$APP_NAME/ContentView.swift" << EOF
import SwiftUI

struct ContentView: View {
    @State private var count = 0

    var body: some View {
        VStack(spacing: 40) {
            Spacer()

            Image(systemName: "leaf.circle.fill")
                .font(.system(size: 100))
                .foregroundStyle(.green)

            VStack(spacing: 8) {
                Text("${APP_NAME}")
                    .font(.largeTitle)
                    .fontWeight(.bold)

                Text("${VALUE_PROP}")
                    .font(.subheadline)
                    .foregroundStyle(.secondary)
                    .multilineTextAlignment(.center)
                    .padding(.horizontal)
            }

            Spacer()

            Text("计数: \(count)")
                .font(.system(size: 72, weight: .bold, design: .rounded))

            Button(action: { count += 1 }) {
                Text("点击 +1")
                    .font(.title2)
                    .fontWeight(.semibold)
                    .foregroundStyle(.white)
                    .frame(width: 200, height: 60)
                    .background(Color.green)
                    .cornerRadius(16)
            }

            Spacer()
        }
        .padding()
    }
}

#Preview {
    ContentView()
}
EOF

# 创建Assets
cat > "$PROJECT_DIR/$APP_NAME/Assets.xcassets/Contents.json" << 'EOF'
{"info":{"author":"xcode","version":1}}
EOF

cat > "$PROJECT_DIR/$APP_NAME/Assets.xcassets/AppIcon.appiconset/Contents.json" << 'EOF'
{"images":[{"idiom":"universal","platform":"ios","size":"1024x1024"}],"info":{"author":"xcode","version":1}}
EOF

cat > "$PROJECT_DIR/$APP_NAME/Assets.xcassets/AccentColor.colorset/Contents.json" << 'EOF'
{"colors":[{"idiom":"universal"}],"info":{"author":"xcode","version":1}}
EOF

# ============================================
# 步骤3: 使用xcodebuild创建项目
# ============================================
echo ""
echo "📌 步骤3: 生成Xcode项目..."

# 清理旧项目
rm -rf "$PROJECT_DIR/$APP_NAME.xcodeproj"

# 使用xcodebuild创建
xcodebuild -create-xcproject \
    -name "$APP_NAME" \
    -platform iOS \
    -language Swift \
    -output "$PROJECT_DIR/$APP_NAME.xcodeproj" \
    2>&1 || true

# 如果创建失败，手动创建
if [ ! -f "$PROJECT_DIR/$APP_NAME.xcodeproj/project.pbxproj" ]; then
    echo "手动创建项目文件..."

    # 确保目录存在
    mkdir -p "$PROJECT_DIR/$APP_NAME.xcodeproj"

    cat > "$PROJECT_DIR/$APP_NAME.xcodeproj/project.pbxproj" << 'PBXEOF'
// !$*UTF8*$!
{
	archiveVersion = 1;
	classes = {};
	objectVersion = 56;
	objects = {
/* Begin PBXBuildFile section */
		000000000000000000000001 = {isa = PBXBuildFile; fileRef = 000000000000000000000010; };
		000000000000000000000002 = {isa = PBXBuildFile; fileRef = 000000000000000000000011; };
		000000000000000000000003 = {isa = PBXBuildFile; fileRef = 000000000000000000000012; };
/* End PBXBuildFile section */

/* Begin PBXFileReference section */
		000000000000000000000010 = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.swift; path = APPNAMEApp.swift; sourceTree = "<group>"; };
		000000000000000000000011 = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.swift; path = ContentView.swift; sourceTree = "<group>"; };
		000000000000000000000012 = {isa = PBXFileReference; lastKnownFileType = folder.assetcatalog; path = Assets.xcassets; sourceTree = "<group>"; };
		000000000000000000000013 = {isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = "APPNAME.app"; sourceTree = BUILT_PRODUCTS_DIR; };
/* End PBXFileReference section */

/* Begin PBXFrameworksBuildPhase section */
		000000000000000000000014 = {isa = PBXFrameworksBuildPhase; buildActionMask = 2147483647; files = (); runOnlyForDeploymentPostprocessing = 0; };
/* End PBXFrameworksBuildPhase section */

/* Begin PBXGroup section */
		000000000000000000000015 = {isa = PBXGroup; children = (000000000000000000000016, 000000000000000000000020); sourceTree = "<group>"; };
		000000000000000000000016 = {isa = PBXGroup; children = (000000000000000000000010, 000000000000000000000011, 000000000000000000000012); path = APPNAME; sourceTree = "<group>"; };
		000000000000000000000020 = {isa = PBXGroup; children = (000000000000000000000013); name = Products; sourceTree = "<group>"; };
/* End PBXGroup section */

/* Begin PBXNativeTarget section */
		000000000000000000000021 = {isa = PBXNativeTarget; buildConfigurationList = 000000000000000000000030; buildPhases = (000000000000000000000022, 000000000000000000000014, 000000000000000000000023); buildRules = (); dependencies = (); name = APPNAME; productName = APPNAME; productReference = 000000000000000000000013; productType = "com.apple.product-type.application"; };
/* End PBXNativeTarget section */

/* Begin PBXProject section */
		000000000000000000000024 = {isa = PBXProject; attributes = {BuildIndependentTargetsInParallel = 1; LastSwiftUpdateCheck = 1500; LastUpgradeCheck = 1500; TargetAttributes = {000000000000000000000021 = {CreatedOnToolsVersion = 15.0; }; }; }; buildConfigurationList = 000000000000000000000025; compatibilityVersion = "Xcode 14.0"; developmentRegion = en; hasScannedForEncodings = 0; knownRegions = (en, Base); mainGroup = 000000000000000000000015; productRefGroup = 000000000000000000000020; projectDirPath = ""; projectRoot = ""; targets = (000000000000000000000021); };
/* End PBXProject section */

/* Begin PBXResourcesBuildPhase section */
		000000000000000000000023 = {isa = PBXResourcesBuildPhase; buildActionMask = 2147483647; files = (000000000000000000000003); runOnlyForDeploymentPostprocessing = 0; };
/* End PBXResourcesBuildPhase section */

/* Begin PBXSourcesBuildPhase section */
		000000000000000000000022 = {isa = PBXSourcesBuildPhase; buildActionMask = 2147483647; files = (000000000000000000000001, 000000000000000000000002); runOnlyForDeploymentPostprocessing = 0; };
/* End PBXSourcesBuildPhase section */

/* Begin XCBuildConfiguration section */
		000000000000000000000026 = {isa = XCBuildConfiguration; buildSettings = {ALWAYS_SEARCH_USER_PATHS = NO; ASSETCATALOG_COMPILER_GENERATE_SWIFT_ASSET_SYMBOL_EXTENSIONS = YES; CLANG_ANALYZER_NONNULL = YES; CLANG_ENABLE_MODULES = YES; SWIFT_EMIT_LOC_STRINGS = YES; SWIFT_VERSION = 5.0; TARGETED_DEVICE_FAMILY = "1,2"; }; name = Debug; };
		000000000000000000000027 = {isa = XCBuildConfiguration; buildSettings = {ALWAYS_SEARCH_USER_PATHS = NO; ASSETCATALOG_COMPILER_GENERATE_SWIFT_ASSET_SYMBOL_EXTENSIONS = YES; CLANG_ANALYZER_NONNULL = YES; CLANG_ENABLE_MODULES = YES; SWIFT_COMPILATION_MODE = wholemodule; SWIFT_EMIT_LOC_STRINGS = YES; SWIFT_VERSION = 5.0; TARGETED_DEVICE_FAMILY = "1,2"; VALIDATE_PRODUCT = YES; }; name = Release; };
		000000000000000000000031 = {isa = XCBuildConfiguration; buildSettings = {ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon; ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor; CODE_SIGN_STYLE = Automatic; CURRENT_PROJECT_VERSION = 1; DEVELOPMENT_TEAM = TEAMID; GENERATE_INFOPLIST_FILE = YES; INFOPLIST_KEY_UIApplicationSceneManifest_Generation = YES; INFOPLIST_KEY_UILaunchScreen_Generation = YES; INFOPLIST_KEY_UISupportedInterfaceOrientations = "UIInterfaceOrientationPortrait UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight"; INFOPLIST_KEY_UISupportedInterfaceOrientations_iPad = "UIInterfaceOrientationPortrait UIInterfaceOrientationPortraitUpsideDown UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight"; LD_RUNPATH_SEARCH_PATHS = ("$(inherited)", "@executable_path/Frameworks"); MARKETING_VERSION = 1.0; PRODUCT_BUNDLE_IDENTIFIER = com.autoapp.appname; PRODUCT_NAME = "$(TARGET_NAME)"; SWIFT_EMIT_LOC_STRINGS = YES; SWIFT_VERSION = 5.0; TARGETED_DEVICE_FAMILY = "1,2"; }; name = Debug; };
		000000000000000000000032 = {isa = XCBuildConfiguration; buildSettings = {ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon; ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor; CODE_SIGN_STYLE = Automatic; CURRENT_PROJECT_VERSION = 1; DEVELOPMENT_TEAM = TEAMID; GENERATE_INFOPLIST_FILE = YES; INFOPLIST_KEY_UIApplicationSceneManifest_Generation = YES; INFOPLIST_KEY_UILaunchScreen_Generation = YES; INFOPLIST_KEY_UISupportedInterfaceOrientations = "UIInterfaceOrientationPortrait UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight"; INFOPLIST_KEY_UISupportedInterfaceOrientations_iPad = "UIInterfaceOrientationPortrait UIInterfaceOrientationPortraitUpsideDown UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight"; LD_RUNPATH_SEARCH_PATHS = ("$(inherited)", "@executable_path/Frameworks"); MARKETING_VERSION = 1.0; PRODUCT_BUNDLE_IDENTIFIER = com.autoapp.appname; PRODUCT_NAME = "$(TARGET_NAME)"; SWIFT_EMIT_LOC_STRINGS = YES; SWIFT_VERSION = 5.0; TARGETED_DEVICE_FAMILY = "1,2"; }; name = Release; };
/* End XCBuildConfiguration section */

/* Begin XCConfigurationList section */
		000000000000000000000030 = {isa = XCConfigurationList; buildConfigurations = (000000000000000000000031, 000000000000000000000032); defaultConfigurationIsVisible = 0; defaultConfigurationName = Release; };
		000000000000000000000025 = {isa = XCConfigurationList; buildConfigurations = (000000000000000000000026, 000000000000000000000027); defaultConfigurationIsVisible = 0; defaultConfigurationName = Release; };
/* End XCConfigurationList section */
	};
	rootObject = 000000000000000000000024;
}
PBXEOF

    sed -i '' "s/APPNAME/$APP_NAME/g" "$PROJECT_DIR/$APP_NAME.xcodeproj/project.pbxproj"
    sed -i '' "s/TEAMID/$TEAM_ID/g" "$PROJECT_DIR/$APP_NAME.xcodeproj/project.pbxproj"
    BUNDLE_ID="com.autoapp.$(echo $APP_NAME | tr '[:upper:]' '[:lower:]')"
    sed -i '' "s/com.autoapp.appname/$BUNDLE_ID/g" "$PROJECT_DIR/$APP_NAME.xcodeproj/project.pbxproj"
fi

echo "✅ Xcode项目创建完成"

# ============================================
# 完成
# ============================================
echo ""
echo "================================================"
echo "✅ 构建完成!"
echo "================================================"
echo ""
echo "📱 App: $APP_NAME"
echo "📝 描述: $APP_DESC"
echo "💡 价值: $VALUE_PROP"
echo ""
echo "📂 项目位置: $PROJECT_DIR/$APP_NAME.xcodeproj"
echo ""
echo "🎯 在Xcode中打开:"
echo "   open $PROJECT_DIR/$APP_NAME.xcodeproj"
echo ""
