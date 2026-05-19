#!/bin/bash
# 无人值守iOS App自动化系统 - 主启动脚本

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "🚀 无人值守iOS App自动化系统"
echo "=============================="
echo ""

# 检查是否已配置环境
if [ ! -f ".env" ]; then
  echo "❌ 配置文件 .env 不存在"
  exit 1
fi

# 检查脚本权限
echo "🔐 设置脚本权限..."
chmod +x scripts/*.sh 2>/dev/null || true
chmod +x scripts/*.py 2>/dev/null || true
chmod +x monitoring/*.sh 2>/dev/null || true
chmod +x monitoring/*.py 2>/dev/null || true

# 创建必要目录
mkdir -p projects build logs templates

echo ""
echo "请选择操作:"
echo "1) 设置环境"
echo "2) 启动新项目流水线"
echo "3) 启动监控系统"
echo "4) 全部启动"
echo ""
read -p "请输入选项 (1-4): " choice

case $choice in
  1)
    echo ""
    echo "🔧 设置环境..."
    bash scripts/setup_environment.sh
    ;;
  2)
    echo ""
    echo "🏗️ 启动新项目流水线..."
    bash scripts/auto_xcode_pipeline.sh
    ;;
  3)
    echo ""
    echo "🔍 启动监控系统..."
    bash monitoring/auto_monitor.sh
    ;;
  4)
    echo ""
    echo "🚀 全部启动..."
    echo "步骤1: 设置环境"
    bash scripts/setup_environment.sh
    echo ""
    echo "步骤2: 启动新项目流水线"
    nohup bash scripts/auto_xcode_pipeline.sh > logs/pipeline_main.log 2>&1 &
    PIPELINE_PID=$!
    echo "流水线已启动 (PID: $PIPELINE_PID)"
    echo ""
    echo "步骤3: 启动监控系统"
    nohup bash monitoring/auto_monitor.sh > logs/monitor_main.log 2>&1 &
    MONITOR_PID=$!
    echo "监控已启动 (PID: $MONITOR_PID)"
    echo ""
    echo "✅ 所有系统已启动！"
    echo "📂 查看日志: tail -f logs/*.log"
    ;;
  *)
    echo "❌ 无效选项"
    exit 1
    ;;
esac
