#!/bin/bash
# 快速演示脚本 - 测试系统核心功能

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "🚀 无人值守iOS App自动化系统 - 快速演示"
echo "=============================================="
echo ""

# 1. 生成创意
echo "🎨 步骤1: 生成App创意..."
python3 scripts/generate_app_idea.py --category Productivity > app_design.json
echo "✅ 创意已生成:"
cat app_design.json | python3 -m json.tool | head -15
echo "..."

# 2. 提取App名称
APP_NAME=$(python3 -c "import json; print(json.load(open('app_design.json'))['app_name'])")
echo ""
echo "📱 App名称: $APP_NAME"

# 3. 创建项目目录
mkdir -p projects
cd projects

echo ""
echo "🏗️ 步骤2: 创建Xcode项目结构..."
python3 ../scripts/create_xcode_project.py --name "$APP_NAME" --design ../app_design.json

echo ""
echo "✅ 项目创建成功！"
echo ""
echo "📂 项目位置: $(pwd)/$APP_NAME"
echo ""
echo "📁 项目结构:"
ls -la "$APP_NAME/"
echo ""
echo "📄 主要文件:"
ls -la "$APP_NAME/$APP_NAME/"

echo ""
echo "🎯 演示完成！"
echo ""
echo "下一步（需要完整环境）:"
echo "1. 打开项目: open $APP_NAME/$APP_NAME.xcodeproj"
echo "2. 或者等待环境安装完成后运行完整流水线"
