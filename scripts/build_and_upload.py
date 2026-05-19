#!/usr/bin/env python3
"""
自动构建和上传脚本
"""
import argparse
import json
import os
import sys
import subprocess
import shutil
from datetime import datetime


def run_command(cmd, cwd=None):
    """运行命令"""
    print(f"$ {cmd}")
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd,
                              capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        print(f"Error: {e}")
        return False, "", str(e)


def check_xcode():
    """检查Xcode是否可用"""
    print("🔍 检查Xcode...")

    # 检查Xcode命令行工具
    success, _, _ = run_command("xcode-select -p")
    if not success:
        print("❌ Xcode命令行工具未安装")
        return False

    # 检查xcodebuild
    success, version, _ = run_command("xcodebuild -version")
    if success:
        print(f"✅ Xcode可用: {version.strip()}")
        return True
    else:
        print("❌ xcodebuild不可用")
        return False


def create_project_with_xcode_template(name, design, output_dir):
    """使用Xcode模板创建项目"""
    print(f"🏗️ 创建项目: {name}")

    project_path = os.path.join(output_dir, name)
    os.makedirs(project_path, exist_ok=True)
    os.chdir(project_path)

    # 创建Swift Package（更可靠）
    print("📦 创建Swift Package...")

    package_swift = """// swift-tools-version: 5.9
import PackageDescription

let package = Package(
    name: "%s",
    platforms: [
        .iOS(.v15)
    ],
    products: [
        .library(
            name: "%s",
            targets: ["%s"]
        )
    ],
    targets: [
        .target(
            name: "%s",
            dependencies: []
        )
    ]
)
""" % (name, name, name, name)

    with open("Package.swift", "w") as f:
        f.write(package_swift)

    # 创建Sources目录
    sources_dir = f"Sources/{name}"
    os.makedirs(sources_dir, exist_ok=True)

    # 创建Swift文件
    app_swift = """import SwiftUI

@main
struct %sApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}
""" % name
    with open(f"{sources_dir}/{name}App.swift", "w") as f:
        f.write(app_swift)

    features = design.get("features", ["功能1", "功能2", "功能3"])
    features_list = ", ".join([f'"{f}"' for f in features])

    content_view = """import SwiftUI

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

    with open(f"{sources_dir}/ContentView.swift", "w") as f:
        f.write(content_view)

    print(f"✅ Swift Package创建成功: {os.getcwd()}")
    return project_path


def build_project(project_path, scheme, configuration="Release"):
    """构建项目"""
    print("🔨 开始构建...")

    # 这里需要一个真正的Xcode项目
    # 由于手动创建pbxproj的复杂性，我们提供构建说明
    print()
    print("=" * 60)
    print("📋 构建和上传说明")
    print("=" * 60)
    print()
    print("由于Xcode项目格式的复杂性，请按以下步骤操作:")
    print()
    print("1. 打开Xcode")
    print("2. 创建新的iOS App项目")
    print("3. 将生成的Swift代码复制到项目中")
    print("4. 在Xcode中: Product -> Archive")
    print("5. Archive完成后，点击 'Distribute App'")
    print("6. 选择 'App Store Connect'")
    print("7. 按照向导完成上传")
    print()
    print("或者使用Fastlane:")
    print("  cd fastlane")
    print("  fastlane ios full_automation")
    print()

    return True


def main():
    parser = argparse.ArgumentParser(description="构建和上传")
    parser.add_argument("--design", required=True, help="设计JSON文件")
    parser.add_argument("--output", default="./projects", help="输出目录")
    args = parser.parse_args()

    with open(args.design) as f:
        design = json.load(f)

    app_name = design.get("app_name", "AutoApp")

    print("🚀 自动构建和上传系统")
    print("=" * 60)
    print()

    # 检查环境
    if not check_xcode():
        print("❌ 环境检查失败")
        return 1

    # 创建项目
    os.makedirs(args.output, exist_ok=True)
    project_path = create_project_with_xcode_template(app_name, design, args.output)

    # 构建说明
    build_project(project_path, app_name)

    return 0


if __name__ == "__main__":
    sys.exit(main())
