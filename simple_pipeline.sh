#!/bin/bash
# 简化版自动化流水线 - 生成项目资源

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "🚀 无人值守iOS App自动化系统 - 简化版"
echo "========================================"
echo ""

# 1. 生成创意
echo "🎨 步骤1: 生成App创意..."
python3 scripts/generate_app_idea.py --category Productivity > app_design.json

APP_NAME=$(python3 -c "import json; print(json.load(open('app_design.json'))['app_name'])")
APP_DESC=$(python3 -c "import json; print(json.load(open('app_design.json'))['app_description'])")

echo "✅ 创意已生成!"
echo "   名称: $APP_NAME"
echo "   描述: $APP_DESC"
echo ""

# 2. 生成项目文件
echo "🏗️ 步骤2: 生成项目文件..."
mkdir -p projects
python3 scripts/generate_complete_project.py \
  --name "$APP_NAME" \
  --design app_design.json \
  --output projects

echo ""
echo "✅ 项目文件已生成!"
echo ""
echo "📋 现在请按以下步骤操作:"
echo ""
echo "1. 打开Xcode"
echo "2. 创建新项目: File → New → Project..."
echo "3. 选择 'iOS' → 'App'"
echo "4. 填写以下信息:"
echo "   - Product Name: $APP_NAME"
echo "   - Team: 选择你的开发团队 (K44N94HF12)"
echo "   - Organization Identifier: com.autoapp"
echo "   - Interface: SwiftUI"
echo "   - Language: Swift"
echo "5. 点击 'Create'"
echo ""
echo "6. 在Finder中打开: $(pwd)/projects/$APP_NAME/$APP_NAME/"
echo "7. 将所有Swift文件和Assets.xcassets复制到Xcode项目中"
echo "8. 点击Xcode的 'Run' 按钮!"
echo ""
echo "🎉 完成! 你的App '$APP_NAME' 已经准备好了!"
