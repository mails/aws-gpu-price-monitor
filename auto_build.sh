#!/bin/bash
# 产品级自动化构建流水线
# 生成真正有价值的App

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

TEAM_ID="K44N94HF12"
LOG_FILE="logs/auto_build_$(date +%Y%m%d_%H%M%S).log"
mkdir -p logs
exec > >(tee -a "$LOG_FILE") 2>&1

echo "================================================"
echo "🚀 产品级自动化构建"
echo "================================================"

# ============================================
# 步骤1: 生成有价值的创意
# ============================================
echo ""
echo "📌 步骤1: 生成产品级创意..."
python3 scripts/generate_app_idea_v3.py > app_design.json

APP_NAME=$(python3 -c "import json; print(json.load(open('app_design.json'))['app_name'])")
APP_DESC=$(python3 -c "import json; print(json.load(open('app_design.json'))['description'])")
VALUE_PROP=$(python3 -c "import json; print(json.load(open('app_design.json'))['value_proposition'])")
TARGET=$(python3 -c "import json; print(json.load(open('app_design.json'))['target_users'])")
MONETIZATION=$(python3 -c "import json; print(json.load(open('app_design.json'))['monetization'])")
DIFFERENTIATOR=$(python3 -c "import json; print(json.load(open('app_design.json'))['differentiator'])")
UI_DESC=$(python3 -c "import json; print(json.load(open('app_design.json'))['ui_mockup_description'])")

echo "✅ App: $APP_NAME"
echo "📝 描述: $APP_DESC"
echo "💡 价值: $VALUE_PROP"
echo "👥 目标: $TARGET"
echo "💰 变现: $MONETIZATION"
echo "✨ 差异: $DIFFERENTIATOR"

# ============================================
# 步骤2: 创建项目结构
# ============================================
echo ""
echo "📌 步骤2: 创建Xcode项目..."

PROJECT_DIR="build/$APP_NAME"
mkdir -p "$PROJECT_DIR/$APP_NAME"
mkdir -p "$PROJECT_DIR/$APP_NAME/Assets.xcassets/AppIcon.appiconset"
mkdir -p "$PROJECT_DIR/$APP_NAME/Assets.xcassets/AccentColor.colorset"
mkdir -p "$PROJECT_DIR/$APP_NAME/Assets.xcassets/Colors"

# ============================================
# 步骤3: 生成产品级代码
# ============================================
cat > "$PROJECT_DIR/$APP_NAME/${APP_NAME}App.swift" << EOF
import SwiftUI

@main
struct ${APP_NAME}App: App {
    @StateObject private var appState = AppState()

    var body: some Scene {
        WindowGroup {
            ContentView()
                .environmentObject(appState)
        }
    }
}

class AppState: ObservableObject {
    @Published var isPremium: Bool = false
    @Published var currentStreak: Int = 0
    @Published var totalPoints: Int = 0

    func purchasePremium() {
        // TODO: 集成StoreKit
        isPremium = true
    }
}
EOF

cat > "$PROJECT_DIR/$APP_NAME/ContentView.swift" << EOF
import SwiftUI

struct ContentView: View {
    @EnvironmentObject var appState: AppState
    @State private var selectedTab = 0

    var body: some View {
        TabView(selection: \$selectedTab) {
            HomeView()
                .tabItem {
                    Label("首页", systemImage: "house.fill")
                }
                .tag(0)

            ProgressView()
                .tabItem {
                    Label("进度", systemImage: "chart.bar.fill")
                }
                .tag(1)

            SettingsView()
                .tabItem {
                    Label("设置", systemImage: "gearshape.fill")
                }
                .tag(2)
        }
        .tint(.orange)
    }
}

struct HomeView: View {
    @EnvironmentObject var appState: AppState
    @State private var showingUpgrade = false

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 24) {
                    // App价值主张卡片
                    VStack(spacing: 12) {
                        Image(systemName: "leaf.fill")
                            .font(.system(size: 60))
                            .foregroundStyle(.green)

                        Text("VALUE_PROP")
                            .font(.title2)
                            .fontWeight(.semibold)
                            .multilineTextAlignment(.center)
                    }
                    .padding()
                    .frame(maxWidth: .infinity)
                    .background(
                        RoundedRectangle(cornerRadius: 20)
                            .fill(.ultraThinMaterial)
                    )

                    // 核心功能入口
                    VStack(spacing: 16) {
                        FeatureCard(
                            icon: "checkmark.circle.fill",
                            title: "习惯打卡",
                            description: "追踪你的每日习惯"
                        )

                        FeatureCard(
                            icon: "flame.fill",
                            title: "连续记录",
                            description: "保持连续不要中断"
                        )

                        FeatureCard(
                            icon: "trophy.fill",
                            title: "成就系统",
                            description: "解锁稀有植物奖励"
                        )
                    }

                    // Premium提示
                    if !appState.isPremium {
                        Button(action: { showingUpgrade = true }) {
                            HStack {
                                Image(systemName: "crown.fill")
                                Text("升级Premium解锁所有功能")
                            }
                            .font(.headline)
                            .foregroundStyle(.white)
                            .frame(maxWidth: .infinity)
                            .padding()
                            .background(
                                LinearGradient(
                                    colors: [.orange, .red],
                                    startPoint: .leading,
                                    endPoint: .trailing
                                )
                            )
                            .cornerRadius(16)
                        }
                    }
                }
                .padding()
            }
            .navigationTitle("TARGET")
            .sheet(isPresented: \$showingUpgrade) {
                UpgradeView()
            }
        }
    }
}

struct FeatureCard: View {
    let icon: String
    let title: String
    let description: String

    var body: some View {
        HStack(spacing: 16) {
            Image(systemName: icon)
                .font(.title)
                .foregroundStyle(.green)
                .frame(width: 50)

            VStack(alignment: .leading, spacing: 4) {
                Text(title)
                    .font(.headline)
                Text(description)
                    .font(.subheadline)
                    .foregroundStyle(.secondary)
            }

            Spacer()

            Image(systemName: "chevron.right")
                .foregroundStyle(.secondary)
        }
        .padding()
        .background(
            RoundedRectangle(cornerRadius: 16)
                .fill(Color(.systemBackground))
                .shadow(color: .black.opacity(0.05), radius: 10)
        )
    }
}

struct ProgressView: View {
    var body: some View {
        NavigationStack {
            VStack(spacing: 32) {
                // 进度环
                ZStack {
                    Circle()
                        .stroke(Color.gray.opacity(0.2), lineWidth: 20)

                    Circle()
                        .trim(from: 0, to: 0.7)
                        .stroke(
                            LinearGradient(
                                colors: [.green, .mint],
                                startPoint: .topLeading,
                                endPoint: .bottomTrailing
                            ),
                            style: StrokeStyle(lineWidth: 20, lineCap: .round)
                        )
                        .rotationEffect(.degrees(-90))

                    VStack {
                        Text("70%")
                            .font(.system(size: 48, weight: .bold))
                        Text("今日目标")
                            .font(.subheadline)
                            .foregroundStyle(.secondary)
                    }
                }
                .frame(width: 200, height: 200)

                // 统计卡片
                HStack(spacing: 20) {
                    StatCard(value: "7", label: "连续天数", icon: "flame.fill", color: .orange)
                    StatCard(value: "23", label: "本周打卡", icon: "checkmark.circle.fill", color: .green)
                    StatCard(value: "5", label: "获得成就", icon: "trophy.fill", color: .yellow)
                }

                Spacer()
            }
            .padding()
            .navigationTitle("进度追踪")
        }
    }
}

struct StatCard: View {
    let value: String
    let label: String
    let icon: String
    let color: Color

    var body: some View {
        VStack(spacing: 8) {
            Image(systemName: icon)
                .font(.title2)
                .foregroundStyle(color)
            Text(value)
                .font(.title)
                .fontWeight(.bold)
            Text(label)
                .font(.caption)
                .foregroundStyle(.secondary)
        }
        .frame(maxWidth: .infinity)
        .padding()
        .background(
            RoundedRectangle(cornerRadius: 16)
                .fill(Color(.systemBackground))
                .shadow(color: .black.opacity(0.05), radius: 10)
        )
    }
}

struct SettingsView: View {
    @EnvironmentObject var appState: AppState

    var body: some View {
        NavigationStack {
            List {
                Section("账户") {
                    HStack {
                        Image(systemName: "person.circle.fill")
                            .font(.largeTitle)
                            .foregroundStyle(.blue)

                        VStack(alignment: .leading) {
                            Text("用户")
                                .font(.headline)
                            if appState.isPremium {
                                Text("Premium会员")
                                    .font(.caption)
                                    .foregroundStyle(.orange)
                            }
                        }

                        Spacer()

                        Text(appState.isPremium ? "✓" : "免费版")
                    }
                    .padding(.vertical, 8)
                }

                Section("提醒设置") {
                    Toggle("每日提醒", isOn: .constant(true))
                    Toggle("成就通知", isOn: .constant(true))
                }

                Section("应用") {
                    Link("隐私政策", destination: URL(string: "https://example.com/privacy")!)
                    Link("服务条款", destination: URL(string: "https://example.com/terms")!)

                    HStack {
                        Text("版本")
                        Spacer()
                        Text("1.0.0")
                            .foregroundStyle(.secondary)
                    }
                }
            }
            .navigationTitle("设置")
        }
    }
}

struct UpgradeView: View {
    @Environment(\.dismiss) var dismiss

    var body: some View {
        NavigationStack {
            VStack(spacing: 32) {
                Image(systemName: "crown.fill")
                    .font(.system(size: 80))
                    .foregroundStyle(
                        LinearGradient(
                            colors: [.yellow, .orange],
                            startPoint: .top,
                            endPoint: .bottom
                        )
                    )

                VStack(spacing: 16) {
                    Text("升级到Premium")
                        .font(.title)
                        .fontWeight(.bold)

                    Text("解锁所有功能，开启完整体验")
                        .foregroundStyle(.secondary)
                }

                VStack(alignment: .leading, spacing: 16) {
                    PremiumFeature(text: "无限习惯追踪")
                    PremiumFeature(text: "稀有植物收集")
                    PremiumFeature(text: "高级统计数据")
                    PremiumFeature(text: "无广告体验")
                }
                .padding(.horizontal)

                VStack(spacing: 12) {
                    Text("¥28/月")
                        .font(.title2)
                        .fontWeight(.bold)

                    Button(action: {
                        // TODO: StoreKit集成
                    }) {
                        Text("立即订阅")
                            .font(.headline)
                            .foregroundStyle(.white)
                            .frame(maxWidth: .infinity)
                            .padding()
                            .background(Color.orange)
                            .cornerRadius(16)
                    }
                }
                .padding()

                Spacer()
            }
            .padding()
            .navigationTitle("Premium")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .topBarTrailing) {
                    Button("关闭") {
                        dismiss()
                    }
                }
            }
        }
    }
}

struct PremiumFeature: View {
    let text: String

    var body: some View {
        HStack(spacing: 12) {
            Image(systemName: "checkmark.circle.fill")
                .foregroundStyle(.green)
            Text(text)
        }
    }
}

#Preview {
    ContentView()
        .environmentObject(AppState())
}
EOF

# 替换占位符
sed -i '' 's/VALUE_PROP/'"$VALUE_PROP"'/g' "$PROJECT_DIR/$APP_NAME/ContentView.swift"
sed -i '' 's/TARGET/'"$TARGET"'/g' "$PROJECT_DIR/$APP_NAME/ContentView.swift"

# 创建Assets
cat > "$PROJECT_DIR/$APP_NAME/Assets.xcassets/Contents.json" << 'EOF'
{"info":{"author":"xcode","version":1}}
EOF

cat > "$PROJECT_DIR/$APP_NAME/Assets.xcassets/AppIcon.appiconset/Contents.json" << 'EOF'
{"images":[{"idiom":"universal","platform":"ios","size":"1024x1024"}],"info":{"author":"xcode","version":1}}
EOF

cat > "$PROJECT_DIR/$APP_NAME/Assets.xcassets/AccentColor.colorset/Contents.json" << 'EOF'
{"colors":[{"color":{"platform":"universal","idiom":"universal"},"idiom":"universal"}],"info":{"author":"xcode","version":1}}
EOF

# ============================================
# 步骤4: 创建项目文件
# ============================================
mkdir -p "$PROJECT_DIR/$APP_NAME.xcodeproj"

cat > "$PROJECT_DIR/$APP_NAME.xcodeproj/project.pbxproj" << 'PBXEOF'
// !$*UTF8*$!
{
	archiveVersion = 1;
	classes = {};
	objectVersion = 56;
	objects = {
/* Begin PBXBuildFile section */
		A000000000000000000001 = {isa = PBXBuildFile; fileRef = A000000000000000000010; };
		A000000000000000000002 = {isa = PBXBuildFile; fileRef = A000000000000000000011; };
		A000000000000000000003 = {isa = PBXBuildFile; fileRef = A000000000000000000012; };
/* End PBXBuildFile section */

/* Begin PBXFileReference section */
		A000000000000000000010 = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = "APPNAMEApp.swift"; sourceTree = "<group>"; };
		A000000000000000000011 = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = ContentView.swift; sourceTree = "<group>"; };
		A000000000000000000012 = {isa = PBXFileReference; lastKnownFileType = folder.assetcatalog; path = Assets.xcassets; sourceTree = "<group>"; };
		A000000000000000000013 = {isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = "APPNAME.app"; sourceTree = BUILT_PRODUCTS_DIR; };
/* End PBXFileReference section */

/* Begin PBXFrameworksBuildPhase section */
		A000000000000000000014 = {isa = PBXFrameworksBuildPhase; buildActionMask = 2147483647; files = (); runOnlyForDeploymentPostprocessing = 0; };
/* End PBXFrameworksBuildPhase section */

/* Begin PBXGroup section */
		A000000000000000000015 = {isa = PBXGroup; children = (A000000000000000000016, A000000000000000000020); sourceTree = "<group>"; };
		A000000000000000000016 = {isa = PBXGroup; children = (A000000000000000000010, A000000000000000000011, A000000000000000000012); path = "APPNAME"; sourceTree = "<group>"; };
		A000000000000000000020 = {isa = PBXGroup; children = (A000000000000000000013); name = Products; sourceTree = "<group>"; };
/* End PBXGroup section */

/* Begin PBXNativeTarget section */
		A000000000000000000021 = {isa = PBXNativeTarget; buildConfigurationList = A000000000000000000030; buildPhases = (A000000000000000000022, A000000000000000000014, A000000000000000000023); buildRules = (); dependencies = (); name = APPNAME; productName = APPNAME; productReference = A000000000000000000013; productType = "com.apple.product-type.application"; };
/* End PBXNativeTarget section */

/* Begin PBXProject section */
		A000000000000000000024 = {isa = PBXProject; attributes = {BuildIndependentTargetsInParallel = 1; LastSwiftUpdateCheck = 1500; LastUpgradeCheck = 1500; TargetAttributes = {A000000000000000000021 = {CreatedOnToolsVersion = 15.0; }; }; }; buildConfigurationList = A000000000000000000025; compatibilityVersion = "Xcode 14.0"; developmentRegion = en; hasScannedForEncodings = 0; knownRegions = (en, Base); mainGroup = A000000000000000000015; productRefGroup = A000000000000000000020; projectDirPath = ""; projectRoot = ""; targets = (A000000000000000000021); };
/* End PBXProject section */

/* Begin PBXResourcesBuildPhase section */
		A000000000000000000023 = {isa = PBXResourcesBuildPhase; buildActionMask = 2147483647; files = (A000000000000000000003); runOnlyForDeploymentPostprocessing = 0; };
/* End PBXResourcesBuildPhase section */

/* Begin PBXSourcesBuildPhase section */
		A000000000000000000022 = {isa = PBXSourcesBuildPhase; buildActionMask = 2147483647; files = (A000000000000000000001, A000000000000000000002); runOnlyForDeploymentPostprocessing = 0; };
/* End PBXSourcesBuildPhase section */

/* Begin XCBuildConfiguration section */
		A000000000000000000026 = {isa = XCBuildConfiguration; buildSettings = {ALWAYS_SEARCH_USER_PATHS = NO; ASSETCATALOG_COMPILER_GENERATE_SWIFT_ASSET_SYMBOL_EXTENSIONS = YES; CLANG_ENABLE_MODULES = YES; SWIFT_EMIT_LOC_STRINGS = YES; SWIFT_VERSION = 5.0; TARGETED_DEVICE_FAMILY = "1,2"; }; name = Debug; };
		A000000000000000000027 = {isa = XCBuildConfiguration; buildSettings = {ALWAYS_SEARCH_USER_PATHS = NO; ASSETCATALOG_COMPILER_GENERATE_SWIFT_ASSET_SYMBOL_EXTENSIONS = YES; CLANG_ENABLE_MODULES = YES; SWIFT_COMPILATION_MODE = wholemodule; SWIFT_EMIT_LOC_STRINGS = YES; SWIFT_VERSION = 5.0; TARGETED_DEVICE_FAMILY = "1,2"; VALIDATE_PRODUCT = YES; }; name = Release; };
		A000000000000000000031 = {isa = XCBuildConfiguration; buildSettings = {ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon; ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor; CODE_SIGN_STYLE = Automatic; CURRENT_PROJECT_VERSION = 1; DEVELOPMENT_TEAM = TEAMID; GENERATE_INFOPLIST_FILE = YES; INFOPLIST_KEY_UIApplicationSceneManifest_Generation = YES; INFOPLIST_KEY_UILaunchScreen_Generation = YES; LD_RUNPATH_SEARCH_PATHS = ("$(inherited)", "@executable_path/Frameworks"); MARKETING_VERSION = 1.0; PRODUCT_BUNDLE_IDENTIFIER = com.autoapp.appname; PRODUCT_NAME = "$(TARGET_NAME)"; SWIFT_EMIT_LOC_STRINGS = YES; SWIFT_VERSION = 5.0; TARGETED_DEVICE_FAMILY = "1,2"; }; name = Debug; };
		A000000000000000000032 = {isa = XCBuildConfiguration; buildSettings = {ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon; ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor; CODE_SIGN_STYLE = Automatic; CURRENT_PROJECT_VERSION = 1; DEVELOPMENT_TEAM = TEAMID; GENERATE_INFOPLIST_FILE = YES; INFOPLIST_KEY_UIApplicationSceneManifest_Generation = YES; INFOPLIST_KEY_UILaunchScreen_Generation = YES; LD_RUNPATH_SEARCH_PATHS = ("$(inherited)", "@executable_path/Frameworks"); MARKETING_VERSION = 1.0; PRODUCT_BUNDLE_IDENTIFIER = com.autoapp.appname; PRODUCT_NAME = "$(TARGET_NAME)"; SWIFT_EMIT_LOC_STRINGS = YES; SWIFT_VERSION = 5.0; TARGETED_DEVICE_FAMILY = "1,2"; }; name = Release; };
/* End XCBuildConfiguration section */

/* Begin XCConfigurationList section */
		A000000000000000000030 = {isa = XCConfigurationList; buildConfigurations = (A000000000000000000031, A000000000000000000032); defaultConfigurationIsVisible = 0; defaultConfigurationName = Release; };
		A000000000000000000025 = {isa = XCConfigurationList; buildConfigurations = (A000000000000000000026, A000000000000000000027); defaultConfigurationIsVisible = 0; defaultConfigurationName = Release; };
/* End XCConfigurationList section */
	};
	rootObject = A000000000000000000024;
}
PBXEOF

sed -i '' "s/APPNAME/$APP_NAME/g" "$PROJECT_DIR/$APP_NAME.xcodeproj/project.pbxproj"
sed -i '' "s/TEAMID/$TEAM_ID/g" "$PROJECT_DIR/$APP_NAME.xcodeproj/project.pbxproj"
BUNDLE_ID="com.autoapp.$(echo $APP_NAME | tr '[:upper:]' '[:lower:]')"
sed -i '' "s/com.autoapp.appname/$BUNDLE_ID/g" "$PROJECT_DIR/$APP_NAME.xcodeproj/project.pbxproj"

# ============================================
# 完成
# ============================================
echo ""
echo "================================================"
echo "✅ 产品级App构建完成!"
echo "================================================"
echo ""
echo "📱 App: $APP_NAME"
echo "📝 描述: $APP_DESC"
echo "💡 价值主张: $VALUE_PROP"
echo "💰 变现模式: $MONETIZATION"
echo "✨ 差异化: $DIFFERENTIATOR"
echo ""
echo "📦 项目位置: $PROJECT_DIR/$APP_NAME.xcodeproj"
echo ""
echo "🎯 立即在Xcode中打开并构建:"
echo "   open $PROJECT_DIR/$APP_NAME.xcodeproj"
echo ""
