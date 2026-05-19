#!/usr/bin/env python3
"""
简化版Xcode项目创建器 - 使用Xcode模板
"""
import argparse
import json
import os
import sys
import shutil
import subprocess


def create_project_with_xcode(name, design):
    """使用Xcode命令行工具创建项目"""
    # 创建基础目录结构
    os.makedirs(name, exist_ok=True)
    os.chdir(name)

    # 创建Swift文件
    swift_files_dir = f"{name}"
    os.makedirs(swift_files_dir, exist_ok=True)

    # 创建App.swift
    with open(f"{swift_files_dir}/{name}App.swift", "w") as f:
        f.write(f"""import SwiftUI

@main
struct {name}App: App {{
    var body: some Scene {{
        WindowGroup {{
            ContentView()
        }}
    }}
}}
""")

    # 创建ContentView.swift
    features_str = ", ".join([f'"{f}"' for f in design.get("features", [])])
    with open(f"{swift_files_dir}/ContentView.swift", "w") as f:
        f.write(f"""import SwiftUI

struct ContentView: View {{
    @State private var count = 0

    var body: some View {{
        NavigationView {{
            VStack(spacing: 20) {{
                Text("{design.get('app_description', '自动生成的App')}")
                    .font(.title)
                    .padding()

                Text("计数: \\(count)")
                    .font(.headline)

                Button(action: {{
                    count += 1
                }}) {{
                    Text("点击计数")
                        .font(.title2)
                        .padding()
                        .background(Color.blue)
                        .foregroundColor(.white)
                        .cornerRadius(10)
                }}

                List {{
                    ForEach([{features_str}], id: \\.self) {{ feature in
                        HStack {{
                            Image(systemName: "checkmark.circle.fill")
                                .foregroundColor(.green)
                            Text(feature)
                        }}
                    }}
                }}
                .listStyle(.plain)
            }}
            .navigationTitle("{name}")
            .padding()
        }}
    }}
}}

struct ContentView_Previews: PreviewProvider {{
    static var previews: some View {{
        ContentView()
    }}
}}
""")

    # 创建Assets.xcassets
    assets_dir = f"{swift_files_dir}/Assets.xcassets"
    os.makedirs(f"{assets_dir}/AccentColor.colorset", exist_ok=True)
    os.makedirs(f"{assets_dir}/AppIcon.appiconset", exist_ok=True)

    with open(f"{assets_dir}/Contents.json", "w") as f:
        json.dump({"info": {"author": "xcode", "version": 1}}, f)

    with open(f"{assets_dir}/AccentColor.colorset/Contents.json", "w") as f:
        json.dump({"colors": [{"idiom": "universal"}], "info": {"author": "xcode", "version": 1}}, f)

    with open(f"{assets_dir}/AppIcon.appiconset/Contents.json", "w") as f:
        json.dump({"images": [{"idiom": "universal", "platform": "ios", "size": "1024x1024"}], "info": {"author": "xcode", "version": 1}}, f)

    # 创建预览文件
    os.makedirs(f"{swift_files_dir}/Preview Content", exist_ok=True)
    with open(f"{swift_files_dir}/Preview Content/Preview Assets.xcassets/Contents.json", "w") as f:
        json.dump({"info": {"author": "xcode", "version": 1}}, f)

    print(f"✅ Swift文件创建成功!")
    print(f"📂 项目位置: {os.getcwd()}")
    print("")
    print("⚠️  请使用Xcode创建项目，然后替换源文件:")
    print("1. 在Xcode中创建新的iOS App项目")
    print("2. 将生成的Swift文件复制到项目中")
    return 0


def main():
    parser = argparse.ArgumentParser(description="创建Xcode项目")
    parser.add_argument("--name", required=True, help="项目名称")
    parser.add_argument("--design", required=True, help="设计JSON文件")
    args = parser.parse_args()

    with open(args.design) as f:
        design = json.load(f)

    return create_project_with_xcode(args.name, design)


if __name__ == "__main__":
    sys.exit(main())
