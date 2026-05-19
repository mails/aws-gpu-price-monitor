#!/bin/bash
# 改进版自动化流水线 - 包含市场分析和付费潜力评估

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "🚀 无人值守iOS App自动化系统 - 改进版"
echo "==============================================="
echo ""

# 1. 生成创意（改进版 - 包含市场分析）
echo "🎨 步骤1: 生成App创意（含市场分析）..."
python3 scripts/generate_app_idea_v2.py --min-score 70 > app_design.json

APP_NAME=$(python3 -c "import json; print(json.load(open('app_design.json'))['app_name'])")
APP_DESC=$(python3 -c "import json; print(json.load(open('app_design.json'))['app_description'])")
MARKET_SCORE=$(python3 -c "import json; print(json.load(open('app_design.json'))['market_analysis']['market_score'])")
POTENTIAL=$(python3 -c "import json; print(json.load(open('app_design.json'))['market_analysis']['potential_level'])")

echo "✅ 创意已生成!"
echo "   名称: $APP_NAME"
echo "   描述: $APP_DESC"
echo "   市场评分: $MARKET_SCORE/100"
echo "   付费潜力: $POTENTIAL"
echo ""

# 2. 专门审查创意
echo "🔍 步骤2: 专门审查创意..."
python3 scripts/review_idea.py --design app_design.json --auto-approve-score 70 || {
    echo ""
    echo "❌ 创意未通过审查，放弃并尝试新创意..."
    rm -f app_design.json
    echo "⏳ 等待5秒后重试..."
    sleep 5
    exec "$0"
}
echo ""
echo "✅ 创意审查通过!"
echo ""

# 3. 生成项目文件
echo "🏗️ 步骤3: 生成项目文件..."
mkdir -p projects
python3 scripts/generate_complete_project.py \
  --name "$APP_NAME" \
  --design app_design.json \
  --output projects

echo ""
echo "✅ 项目文件已生成!"
echo ""

# 4. 显示完整的操作指南
echo "=" * 70
echo "📋 完整操作指南 - 自动打包与上架"
echo "=" * 70
echo ""
echo "📱 App: $APP_NAME"
echo "📝 描述: $APP_DESC"
echo "⭐ 市场评分: $MARKET_SCORE/100"
echo "💰 付费潜力: $POTENTIAL"
echo ""
echo "🎯 请按以下步骤在Xcode中完成自动打包和上架:"
echo ""
echo "步骤1: 创建Xcode项目"
echo "  1. 打开Xcode"
echo "  2. File → New → Project..."
echo "  3. 选择: iOS → App"
echo "  4. 填写信息:"
echo "     - Product Name: $APP_NAME"
echo "     - Team: K44N94HF12"
echo "     - Organization Identifier: com.autoapp"
echo "     - Interface: SwiftUI"
echo "     - Language: Swift"
echo "  5. 点击 Create"
echo ""
echo "步骤2: 复制代码"
echo "  1. 打开Finder: $(pwd)/projects/$APP_NAME/$APP_NAME/"
echo "  2. 将所有Swift文件和Assets.xcassets复制到Xcode项目"
echo "  3. 确认替换原有文件"
echo ""
echo "步骤3: 自动打包 (Archive)"
echo "  1. 在Xcode顶部，选择设备: 'Any iOS Device (arm64)'"
echo "  2. 菜单: Product → Archive (或按 ⌘⇧B)"
echo "  3. 等待构建完成，Xcode会自动打开Organizer窗口"
echo ""
echo "步骤4: 自动上传审核"
echo "  1. 在Organizer中，选中刚创建的Archive"
echo "  2. 点击右侧的 'Distribute App'"
echo "  3. 选择 'App Store Connect' → 点击 Next"
echo "  4. 选择 'Automatically manage signing' → 点击 Next"
echo "  5. 确认信息后，点击 'Upload'"
echo "  6. 等待上传完成!"
echo ""
echo "步骤5: 在App Store Connect中提交审核"
echo "  1. 登录 https://appstoreconnect.apple.com"
echo "  2. 进入 'My Apps'，找到 $APP_NAME"
echo "  3. 填写App信息、截图、描述等"
echo "  4. 点击 'Submit for Review'"
echo ""
echo "=" * 70
echo ""
echo "🎉 你的App '$APP_NAME' 已经准备好了!"
echo "📂 项目位置: $(pwd)/projects/$APP_NAME/"
echo ""
echo "💡 提示: Xcode的Archive和Distribute流程就是'自动打包+审核上传'"
echo ""
