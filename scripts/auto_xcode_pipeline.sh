#!/bin/bash
# auto_xcode_pipeline.sh - 无人值守Xcode流水线

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"

source "$ROOT_DIR/.env"

LOG_FILE="$ROOT_DIR/logs/pipeline_$(date +%Y%m%d_%H%M%S).log"
exec > >(tee -a "$LOG_FILE") 2>&1

echo "🚀 开始无人值守自动化流水线..."
echo "📅 $(date)"

# 1. 创意设计阶段
echo "🎨 阶段1: 创意设计..."
python3 "$SCRIPT_DIR/generate_app_idea.py" --category "$APP_CATEGORY" > "$ROOT_DIR/app_design.json"

APP_NAME=$(python3 -c "import json; print(json.load(open('$ROOT_DIR/app_design.json'))['app_name'])")
echo "📱 应用名称: $APP_NAME"

# 2. 创建Xcode项目
echo "🏗️ 阶段2: 创建Xcode项目..."
mkdir -p "$ROOT_DIR/projects"
cd "$ROOT_DIR/projects"

python3 "$SCRIPT_DIR/create_xcode_project.py" \
  --name "$APP_NAME" \
  --design "$ROOT_DIR/app_design.json"

cd "$APP_NAME"

# 3. 自动构建
echo "🔨 阶段3: 自动构建项目..."
xcodebuild -project "$APP_NAME.xcodeproj" \
  -scheme "$APP_NAME" \
  -configuration Release \
  -destination 'generic/platform=iOS' \
  clean build

# 4. 归档
echo "📦 阶段4: 创建归档..."
xcodebuild -project "$APP_NAME.xcodeproj" \
  -scheme "$APP_NAME" \
  -configuration Release \
  -destination 'generic/platform=iOS' \
  archivePath "$ROOT_DIR/build/$APP_NAME.xcarchive" \
  archive

# 5. 生成IPA
echo "📤 阶段5: 导出IPA..."
xcodebuild -exportArchive \
  -archivePath "$ROOT_DIR/build/$APP_NAME.xcarchive" \
  -exportPath "$ROOT_DIR/build" \
  -exportOptionsPlist "$ROOT_DIR/config/ExportOptions.plist"

# 6. 上传到App Store Connect
echo "🚀 阶段6: 上传到App Store Connect..."
if [ -n "$TEAM_ID" ]; then
  xcrun altool --upload-app \
    -f "$ROOT_DIR/build/$APP_NAME.ipa" \
    -u "$APPLE_ID" \
    -p "$APPLE_ID_PASSWORD" \
    --asc-provider "$TEAM_ID"
else
  echo "⚠️ TEAM_ID未设置，跳过上传步骤"
fi

echo "✅ 全流程自动化完成！"
echo "📂 项目位置: $ROOT_DIR/projects/$APP_NAME"
echo "📦 IPA位置: $ROOT_DIR/build/$APP_NAME.ipa"
