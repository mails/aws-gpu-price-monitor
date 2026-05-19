#!/bin/bash
# 7x24小时无人值守监控

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"

source "$ROOT_DIR/.env"

LOG_FILE="$ROOT_DIR/logs/monitor_$(date +%Y%m%d).log"
exec > >(tee -a "$LOG_FILE") 2>&1

echo "🔍 启动7x24小时无人值守监控系统..."
echo "📅 $(date)"

while true; do
  echo "---"
  echo "🔄 监控循环 - $(date)"

  # 1. 检查开发进度
  echo "📊 检查开发进度..."
  if [ -f "$ROOT_DIR/app_design.json" ]; then
    APP_NAME=$(python3 -c "import json; print(json.load(open('$ROOT_DIR/app_design.json'))['app_name'])" 2>/dev/null || echo "")
    if [ -n "$APP_NAME" ] && [ -d "$ROOT_DIR/projects/$APP_NAME" ]; then
      echo "✅ 项目 $APP_NAME 存在"
    else
      echo "⚠️ 项目 $APP_NAME 不存在"
    fi
  fi

  # 2. 检查审核状态（这里应该调用实际的API）
  echo "👀 检查审核状态..."
  # 这里预留App Store Connect API调用位置

  # 3. 检查收入数据
  echo "💰 检查收入数据..."
  python3 "$SCRIPT_DIR/check_revenue.py"

  # 4. 检查账号状态
  echo "👤 检查账号状态..."
  # 这里预留账号状态检查逻辑

  # 5. 触发新项目（如果需要）
  if [ "$AUTO_START_NEW_PROJECT" = "true" ] && [ ! -f "$ROOT_DIR/app_design.json" ]; then
    echo "🚀 启动新项目..."
    cd "$ROOT_DIR"
    nohup bash "$ROOT_DIR/scripts/auto_xcode_pipeline.sh" > "$ROOT_DIR/logs/pipeline_$(date +%Y%m%d_%H%M%S).log" 2>&1 &
  fi

  # 6. 休眠
  echo "😴 休眠 ${CHECK_INTERVAL}秒..."
  sleep ${CHECK_INTERVAL}
done
