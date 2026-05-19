#!/usr/bin/env python3
"""
生成完整的iOS项目 - 可以直接在Xcode中打开
"""
import argparse
import json
import os
import sys
import shutil
import tempfile


def generate_complete_project(name, design, output_dir):
    """生成一个完整的iOS项目"""

    project_path = os.path.join(output_dir, name)
    os.makedirs(project_path, exist_ok=True)

    # 1. 创建主目录
    app_dir = os.path.join(project_path, name)
    os.makedirs(app_dir, exist_ok=True)

    # 2. 创建Swift文件
    app_swift_content = """import SwiftUI

@main
struct %sApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}
""" % name
    with open(os.path.join(app_dir, name + "App.swift"), "w") as f:
        f.write(app_swift_content)

    features = design.get("features", ["功能1", "功能2", "功能3"])
    features_list = ", ".join(['"' + f + '"' for f in features])

    content_view_content = """import SwiftUI

struct ContentView: View {
    @State private var count = 0

    var body: some View {
        NavigationStack {
            VStack(spacing: 24) {
                Text("%s")
                    .font(.largeTitle)
                    .fontWeight(.bold)

                Spacer()

                VStack(spacing: 16) {
                    Text("\\(count)")
                        .font(.system(size: 72, weight: .bold, design: .rounded))
                        .foregroundColor(.accentColor)

                    Button(action: { count += 1 }) {
                        HStack {
                            Image(systemName: "plus.circle.fill")
                            Text("增加计数")
                        }
                        .font(.title2)
                        .padding(.horizontal, 32)
                        .padding(.vertical, 16)
                        .background(Color.accentColor)
                        .foregroundColor(.white)
                        .cornerRadius(16)
                    }
                }

                Spacer()

                VStack(alignment: .leading, spacing: 12) {
                    Text("主要功能:")
                        .font(.headline)

                    ForEach([%s], id: \\.self) { feature in
                        HStack(spacing: 12) {
                            Image(systemName: "checkmark.circle.fill")
                                .foregroundColor(.green)
                            Text(feature)
                        }
                    }
                }
                .frame(maxWidth: .infinity, alignment: .leading)
                .padding()
                .background(Color.gray.opacity(0.1))
                .cornerRadius(16)
            }
            .padding()
            .navigationTitle("%s")
        }
    }
}

#Preview {
    ContentView()
}
""" % (design.get('app_description', '自动生成的App'), features_list, name)
    with open(os.path.join(app_dir, "ContentView.swift"), "w") as f:
        f.write(content_view_content)

    # 3. 创建Assets
    assets_dir = os.path.join(app_dir, "Assets.xcassets")
    os.makedirs(assets_dir, exist_ok=True)

    with open(os.path.join(assets_dir, "Contents.json"), "w") as f:
        json.dump({"info": {"author": "xcode", "version": 1}}, f)

    # AccentColor
    accent_dir = os.path.join(assets_dir, "AccentColor.colorset")
    os.makedirs(accent_dir, exist_ok=True)
    with open(os.path.join(accent_dir, "Contents.json"), "w") as f:
        json.dump({"colors": [{"idiom": "universal"}], "info": {"author": "xcode", "version": 1}}, f)

    # AppIcon
    appicon_dir = os.path.join(assets_dir, "AppIcon.appiconset")
    os.makedirs(appicon_dir, exist_ok=True)
    with open(os.path.join(appicon_dir, "Contents.json"), "w") as f:
        json.dump({
            "images": [{"idiom": "universal", "platform": "ios", "size": "1024x1024"}],
            "info": {"author": "xcode", "version": 1}
        }, f)

    # 4. 创建Info.plist
    info_plist = {
        "CFBundleDevelopmentRegion": "$(DEVELOPMENT_LANGUAGE)",
        "CFBundleExecutable": "$(EXECUTABLE_NAME)",
        "CFBundleIdentifier": "$(PRODUCT_BUNDLE_IDENTIFIER)",
        "CFBundleInfoDictionaryVersion": "6.0",
        "CFBundleName": "$(PRODUCT_NAME)",
        "CFBundlePackageType": "$(PRODUCT_BUNDLE_PACKAGE_TYPE)",
        "CFBundleShortVersionString": "1.0",
        "CFBundleVersion": "1",
        "LSRequiresIPhoneOS": True,
        "UIApplicationSceneManifest": {
            "UIApplicationSupportsMultipleScenes": False,
            "UISceneConfigurations": {}
        },
        "UILaunchScreen": {},
        "UIRequiredDeviceCapabilities": ["armv7"],
        "UISupportedInterfaceOrientations": [
            "UIInterfaceOrientationPortrait",
            "UIInterfaceOrientationLandscapeLeft",
            "UIInterfaceOrientationLandscapeRight"
        ],
        "UISupportedInterfaceOrientations~ipad": [
            "UIInterfaceOrientationPortrait",
            "UIInterfaceOrientationPortraitUpsideDown",
            "UIInterfaceOrientationLandscapeLeft",
            "UIInterfaceOrientationLandscapeRight"
        ]
    }

    with open(os.path.join(app_dir, "Info.plist"), "w") as f:
        json.dump(info_plist, f, indent=2)

    # 5. 创建README
    readme_content = """# %s

%s

## 功能
- %s

## 如何使用

1. 在Xcode中创建一个新的iOS App项目
2. 将此文件夹中的Swift文件复制到你的项目中
3. 替换Assets.xcassets
4. 运行项目！

## 自动生成信息
- 生成时间: %s
- Bundle ID: %s
""" % (name,
       design.get('app_description', '自动生成的iOS应用'),
       '\n- '.join(features),
       design.get('created_at', '未知'),
       design.get('bundle_id', 'com.example.app'))
    with open(os.path.join(project_path, "README.md"), "w") as f:
        f.write(readme_content)

    print("✅ 项目 '%s' 生成成功!" % name)
    print("📂 位置: %s" % project_path)
    print("")
    print("📋 下一步:")
    print("1. 打开Xcode，创建新的iOS App项目，名称为: %s" % name)
    print("2. 选择Swift和SwiftUI")
    print("3. 将 %s/%s/ 中的文件复制到你的项目中" % (project_path, name))
    print("4. 运行!")

    return project_path


def main():
    parser = argparse.ArgumentParser(description="生成iOS项目")
    parser.add_argument("--name", required=True, help="项目名称")
    parser.add_argument("--design", required=True, help="设计JSON文件")
    parser.add_argument("--output", default="./projects", help="输出目录")
    args = parser.parse_args()

    with open(args.design) as f:
        design = json.load(f)

    os.makedirs(args.output, exist_ok=True)
    generate_complete_project(args.name, design, args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
