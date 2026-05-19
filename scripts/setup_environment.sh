#!/bin/bash
# auto_setup_environment.sh - 自动配置无人值守环境

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"

echo "🔧 开始自动配置无人值守环境..."
echo "📅 $(date)"

# 1. 检查Homebrew
echo "📦 检查Homebrew..."
if ! command -v brew &> /dev/null; then
  echo "⬇️  安装Homebrew..."
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
else
  echo "✅ Homebrew已安装"
fi

# 2. 安装必要工具
echo "🔨 安装开发工具..."

# Fastlane
if ! command -v fastlane &> /dev/null; then
  echo "⬇️  安装Fastlane..."
  brew install fastlane
else
  echo "✅ Fastlane已安装"
fi

# Cocoapods
if ! command -v pod &> /dev/null; then
  echo "⬇️  安装CocoaPods..."
  brew install cocoapods
else
  echo "✅ CocoaPods已安装"
fi

# 3. 检查Xcode命令行工具
echo "📱 检查Xcode命令行工具..."
if ! xcode-select -p &> /dev/null; then
  echo "⚠️  Xcode命令行工具未安装，请运行: xcode-select --install"
  echo "⚠️  然后重新运行此脚本"
  exit 1
else
  echo "✅ Xcode命令行工具已安装"
fi

# 4. 检查Python3
echo "🐍 检查Python3..."
if ! command -v python3 &> /dev/null; then
  echo "❌ Python3未安装，请先安装Python3"
  exit 1
else
  echo "✅ Python3已安装"
fi

# 5. 安装Python依赖
echo "📦 安装Python依赖..."
pip3 install requests beautifulsoup4 --break-system-packages 2>/dev/null || pip3 install requests beautifulsoup4

# 6. 创建必要目录
echo "📂 创建目录结构..."
mkdir -p "$ROOT_DIR"/{projects,build,logs,templates}

# 7. 设置脚本权限
echo "🔐 设置脚本权限..."
chmod +x "$ROOT_DIR"/scripts/*.sh
chmod +x "$ROOT_DIR"/scripts/*.py
chmod +x "$ROOT_DIR"/monitoring/*.sh
chmod +x "$ROOT_DIR"/monitoring/*.py

# 8. 初始化Fastlane（如果需要）
if [ ! -f "$ROOT_DIR/fastlane/Appfile" ]; then
  echo "⚙️  配置Fastlane..."
  cat > "$ROOT_DIR/fastlane/Appfile" << EOF
app_identifier("com.autoapp.\${ENV['APP_NAME']}")
apple_id("\${ENV['APPLE_ID']}")
team_id("\${ENV['TEAM_ID']}")
EOF
fi

echo ""
echo "✅ 环境自动配置完成！"
echo ""
echo "📋 下一步："
echo "1. 编辑 .env 文件配置你的 TEAM_ID"
echo "2. 运行: bash scripts/auto_xcode_pipeline.sh 来启动第一个项目"
echo "3. 运行: bash monitoring/auto_monitor.sh 来启动监控系统"
echo ""
