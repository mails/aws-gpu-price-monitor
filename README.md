# 🚀 无人值守iOS App自动化系统

完全无人值守的iOS App开发、上架、监控全流程自动化系统。

## 📋 特性

- **零人工干预**: 自动创意、开发、构建、上架
- **失败即放弃**: 审核不通过直接放弃，不申诉
- **自动账号管理**: 自动监控收入，回本后请求新账号
- **7x24小时监控**: 持续监控审核状态和收入数据

## 🏗️ 系统架构

```
.
├── scripts/              # 自动化脚本
│   ├── generate_app_idea.py     # 创意生成
│   ├── create_xcode_project.py   # 项目创建
│   ├── auto_xcode_pipeline.sh   # 主流水线
│   └── setup_environment.sh      # 环境配置
├── monitoring/           # 监控脚本
│   ├── auto_monitor.sh          # 主监控
│   └── check_revenue.py         # 收入检查
├── fastlane/             # Fastlane配置
│   └── Fastfile
├── config/               # 配置文件
├── projects/             # 生成的项目
├── build/                # 构建产物
├── logs/                 # 日志文件
└── .env                  # 环境变量
```

## 🚀 快速开始

### 1. 首次运行

```bash
bash start.sh
```

选择选项1来设置环境。

### 2. 配置TEAM_ID

编辑 `.env` 文件，填入你的苹果开发者Team ID:

```env
TEAM_ID=YOUR_TEAM_ID_HERE
```

### 3. 启动完整流水线

```bash
bash start.sh
```

选择选项4来启动全部系统。

## 📊 核心流程

### 阶段1: 创意设计
- 自动生成App创意
- 选择分类和功能
- 生成设计方案

### 阶段2: 开发构建
- 自动创建Xcode项目
- 生成SwiftUI代码
- 自动构建和打包

### 阶段3: 上架发布
- 自动上传IPA
- 提交审核
- 设置监控

### 阶段4: 监控管理
- 监控审核状态
- 检查收入数据
- 自动启动新项目

## 🎯 成功标准

- ✅ App通过苹果审核并上架
- ❌ 审核被拒 → 立即放弃，开始下一个

## 💰 财务目标

- 账号成本: $99/年
- 目标收入: $297 (3倍成本)
- 达到目标后自动请求新账号

## 📝 注意事项

1. 需要有效的苹果开发者账号
2. 需要安装Xcode和命令行工具
3. 首次使用需要配置TEAM_ID
4. 审核被拒后会自动开始新项目，不申诉

## 🔧 手动运行单个脚本

```bash
# 只生成创意
python3 scripts/generate_app_idea.py --category Productivity

# 只创建项目
python3 scripts/create_xcode_project.py --name MyApp --design app_design.json

# 只运行流水线
bash scripts/auto_xcode_pipeline.sh

# 只启动监控
bash monitoring/auto_monitor.sh
```

## 📂 日志

所有日志文件保存在 `logs/` 目录下:
- `pipeline_*.log` - 流水线日志
- `monitor_*.log` - 监控日志
- `revenue_log.json` - 收入历史
