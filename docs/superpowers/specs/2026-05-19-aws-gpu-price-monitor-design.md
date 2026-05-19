---
name: aws-gpu-price-monitor-design
description: AWS GPU 服务器价格监控系统设计文档 - 监控 B300/B200/H200/H100 价格趋势，用于投资决策
metadata:
  type: design
  date: 2026-05-19
  author: Claude
---

# AWS GPU 服务器价格监控系统设计文档

## 1. 项目概述

### 1.1 目的
监控 AWS EC2 P6/P5 系列 GPU 实例（B300/B200/H200/H100）的价格趋势，为算力租赁投资决策提供数据支持。

### 1.2 功能需求
- 每小时采集一次价格数据（每天24次）
- 记录历史价格到本地数据库
- 生成价格趋势折线图（支持天/周维度）
- Web 界面实时查看
- 飞书通知：每天早8点固定汇总，变动时即时通知（单日最多2次）
- 部署在现有阿里云 ECS 服务器上

### 1.3 监控目标
| GPU 型号 | AWS 实例类型 | 初始价格 (USD/小时) |
|---------|-------------|---------------------|
| B300 | p6-b300.48xlarge | $93.60 |
| B200 | p6-b200.48xlarge | $82.368 |
| H200 | p5e.48xlarge | $39.799-$49.749 |
| H100 | p5.48xlarge / p5.4xlarge | $31.464-$34.608 / $3.933-$4.326 |

---

## 2. 系统架构

### 2.1 整体架构

```
┌─────────────────────────────────────────────────────────────────┐
│                   阿里云 ECS 服务器                              │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │              Price Monitor App (Python)                   │ │
│  │                                                           │ │
│  ┌──────────────┐  ┌──────────────┐  ┌─────────────────┐   │ │
│  │  Data Source │  │   Database   │  │  Visualization  │   │ │
│  │   Manager    │──▶│   (SQLite)   │──▶│   (Plotly)      │   │ │
│  └──────────────┘  └──────────────┘  └─────────────────┘   │ │
│         │                    │                    │          │ │
│         ▼                    ▼                    ▼          │ │
│  ┌──────────────┐  ┌──────────────┐  ┌─────────────────┐   │ │
│  │  AWS 网页    │  │  价格记录表  │  │  Web 界面       │   │ │
│  │  抓取器      │  │              │  │  (FastAPI)      │   │ │
│  └──────────────┘  └──────────────┘  └─────────────────┘   │ │
│  ┌──────────────┐                       │                     │ │
│  │  AWS Price   │                       ▼                     │ │
│  │  List API    │              ┌─────────────────┐          │ │
│  └──────────────┘              │   飞书通知      │          │ │
│                                │   (lark skill)  │          │ │
│                                └─────────────────┘          │ │
└───────────────────────────────────────────────────────────────┘ │
│                           │                                     │
│  ┌─────────────────────────┴─────────────────────────────────┐ │
│  │  Systemd Timer (每小时1次采集)                              │ │
│  │  - 08:00 固定通知                                          │ │
│  │  - 其他时间检测变动即时通知（单日最多2次）                   │ │
│  └───────────────────────────────────────────────────────────┘ │
│                           │                                     │
│  ┌─────────────────────────┴─────────────────────────────────┐ │
│  │  用户访问：http://<ECS公网IP>:<端口>                       │ │
│  └───────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 技术选型
- **编程语言**: Python 3.9+
- **数据库**: SQLite 3
- **Web 框架**: FastAPI
- **图表库**: Plotly
- **定时任务**: Systemd Timer
- **通知**: 飞书技能 (lark-mail / lark-im)
- **部署**: 阿里云 ECS（现有服务器）

---

## 3. 数据模型

### 3.1 price_records 表
| 字段 | 类型 | 约束 | 说明 |
|-----|------|------|------|
| id | INTEGER | PRIMARY KEY | 主键 |
| timestamp | DATETIME | NOT NULL | 采集时间 |
| instance_type | TEXT | NOT NULL | 实例类型 |
| gpu_model | TEXT | NOT NULL | GPU型号 (B300/B200/H200/H100) |
| region | TEXT | NOT NULL | 区域 |
| price | DECIMAL(10,3) | NOT NULL | 最低价格 (USD/小时) |
| data_source | TEXT | NOT NULL | 数据来源 (web/api) |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

索引：
- `idx_gpu_model_timestamp`: (gpu_model, timestamp) 用于查询历史趋势

### 3.2 notifications 表
| 字段 | 类型 | 约束 | 说明 |
|-----|------|------|------|
| id | INTEGER | PRIMARY KEY | 主键 |
| timestamp | DATETIME | NOT NULL | 发送时间 |
| notification_type | TEXT | NOT NULL | 类型 (scheduled/immediate) |
| summary | TEXT | NOT NULL | 通知摘要（JSON）|
| sent | BOOLEAN | DEFAULT FALSE | 是否发送成功 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

---

## 4. 核心模块设计

### 4.1 模块结构
```
aws-gpu-price-monitor/
├── config/
│   └── settings.py          # 配置文件
├── src/
│   ├── collector.py         # 价格采集器
│   ├── database.py          # 数据库操作
│   ├── notifier.py          # 飞书通知器
│   ├── visualizer.py        # 图表生成器
│   └── web_app.py           # FastAPI Web 应用
├── static/                  # 静态文件（PNG/HTML图表）
├── data/
│   └── price_monitor.db     # SQLite 数据库
├── main.py                  # 主入口
├── requirements.txt         # 依赖包
└── README.md                # 说明文档
```

### 4.2 collector.py（价格采集器）
```python
class PriceCollector:
    def __init__(self):
        self.gpu_models = {
            'B300': ['p6-b300.48xlarge'],
            'B200': ['p6-b200.48xlarge'],
            'H200': ['p5e.48xlarge'],
            'H100': ['p5.48xlarge', 'p5.4xlarge']
        }

    def fetch_from_web(self) -> List[Dict]:
        """抓取 AWS 定价页面，返回各区域价格"""
        pass

    def fetch_from_api(self) -> List[Dict]:
        """调用 AWS Price List API"""
        pass

    def get_lowest_price(self, prices: List[Dict]) -> Dict:
        """筛选出最低价格"""
        pass

    def collect_all(self) -> List[Dict]:
        """采集所有型号价格，保存到数据库"""
        pass
```

### 4.3 database.py（数据库操作）
```python
class PriceDatabase:
    def __init__(self, db_path: str):
        self.db_path = db_path

    def init_db(self):
        """初始化数据库表"""
        pass

    def insert_price(self, record: Dict):
        """插入一条价格记录"""
        pass

    def get_latest_prices(self) -> Dict:
        """获取各型号最新价格"""
        pass

    def get_history(self, gpu_model: str, days: int = 30) -> List[Dict]:
        """获取历史价格数据"""
        pass

    def get_daily_aggregated(self, gpu_model: str, days: int = 30) -> List[Dict]:
        """按天聚合价格"""
        pass

    def get_weekly_aggregated(self, gpu_model: str, weeks: int = 30) -> List[Dict]:
        """按周聚合价格"""
        pass
```

### 4.4 notifier.py（飞书通知器）
```python
class LarkNotifier:
    def __init__(self, app_id: str, app_secret: str):
        self.app_id = app_id
        self.app_secret = app_secret
        self.last_notification_date = None
        self.notification_count_today = 0

    def check_changes(self, current_prices: Dict, previous_prices: Dict) -> Dict:
        """检查价格变动，返回变动详情"""
        pass

    def format_message(self, changes: Dict, is_scheduled: bool = False) -> str:
        """格式化通知消息
        - 有变动的型号放前面
        - 无变动的放后面
        """
        pass

    def send(self, message: str) -> bool:
        """调用飞书技能发送通知"""
        pass

    def should_notify(self, is_scheduled: bool = False) -> bool:
        """判断是否应该发送通知
        - 08:00 固定通知必发
        - 其他时间有变动时发，但单日最多2次
        """
        pass
```

### 4.5 visualizer.py（图表生成器）
```python
class PriceVisualizer:
    def __init__(self, db: PriceDatabase):
        self.db = db

    def generate_line_chart(
        self,
        gpu_models: List[str] = None,  # None=全部
        time_dimension: str = 'day',   # 'day' or 'week'
        max_points: int = 30
    ) -> plotly.graph_objects.Figure:
        """生成价格趋势折线图
        - 支持多选型号
        - 支持天/周维度
        - 最多30个横轴点
        """
        pass

    def save_png(self, fig, output_path: str):
        """保存为静态图片"""
        pass

    def save_html(self, fig, output_path: str):
        """保存为交互式 HTML"""
        pass

    def get_stats(self, gpu_model: str, days: int = 30) -> Dict:
        """获取统计数据：最高/最低/均价/波动"""
        pass
```

### 4.6 web_app.py（Web 界面）
```python
from fastapi import FastAPI, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

app = FastAPI(title="AWS GPU 价格监控")

@app.get("/")
async def index():
    """首页：展示价格趋势图"""
    pass

@app.get("/chart")
async def get_chart(
    models: List[str] = Query(None),
    dimension: str = Query("day"),
    format: str = Query("html")
):
    """获取图表"""
    pass

@app.get("/detail/{gpu_model}")
async def detail(gpu_model: str):
    """单个型号详情页"""
    pass

@app.get("/api/prices/latest")
async def latest_prices():
    """API: 获取最新价格"""
    pass

@app.get("/api/prices/history")
async def price_history(
    gpu_model: str,
    days: int = 30
):
    """API: 获取历史数据"""
    pass
```

---

## 5. Web 界面设计

### 5.1 首页：价格概览

```
┌────────────────────────────────────────────────────────────┐
│  AWS GPU 服务器价格监控                     [下载PNG] [下载HTML] │
├────────────────────────────────────────────────────────────┤
│                                                             │
│  型号筛选: [✓ 全部]  [B300]  [B200]  [H200]  [H100]       │
│  时间维度: (● 天)  (○ 周)                                   │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  价格趋势 (USD/小时)                                   │ │
│  │                                                       │ │
│  │  100.00                                                │ │
│  │       ╭───╮                                            │ │
│  │   90.00   │  B300                                      │ │
│  │           ╰───╮                                        │ │
│  │   80.00       ╰───  B200                               │ │
│  │                                                       │ │
│  │   40.00           ─────  H200                          │ │
│  │                    ─────  H100                         │ │
│  │                                                       │ │
│  │    0.00───────────────────────────────────────────── │ │
│  │        D1 D2 D3 D4 D5 ... (最多30点)                  │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
│  当前价格一览:                                              │
│  ┌─────────────────────────────────────────────────────┐  │
│  │  型号   │  当前价格   │  24h变动   │  7天趋势       │  │
│  ├─────────────────────────────────────────────────────┤  │
│  │  B300   │  $93.60    │  +0.5% ↑   │  ╭─────╮       │  │
│  │  B200   │  $82.37    │  -0.3% ↓   │  ╰───╮         │  │
│  │  H200   │  $42.00    │  0.0%  ─   │  ─────         │  │
│  │  H100   │  $4.10     │  0.0%  ─   │  ─────         │  │
│  └─────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────┘
```

### 5.2 详情页：单型号历史

```
┌────────────────────────────────────────────────────────────┐
│  ← 返回                          [下载PNG] [下载HTML]        │
│                                                             │
│  H100 价格详情                                               │
├────────────────────────────────────────────────────────────┤
│                                                             │
│  时间维度: (● 天)  (○ 周)                                   │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  H100 价格趋势 (USD/小时)                              │ │
│  │                                                       │ │
│  │   4.50                                                │ │
│  │        ╭───╮                                           │ │
│  │   4.00   │   ╭───╮                                     │ │
│  │           ╰───╯   ╰───╮                               │ │
│  │   3.50                ╰───                            │ │
│  │                                                       │ │
│  │   3.00────────────────────────────────────────────── │ │
│  │       D1 D2 D3 D4 D5 ... (最多30点)                  │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
│  统计数据 (近30天):                                          │
│  ┌─────────────────────────────────────────────────────┐  │
│  │  最高价: $4.326  (2026-05-10)                        │  │
│  │  最低价: $3.933  (2026-05-01)                        │  │
│  │  均价:   $4.102                                      │  │
│  │  波动:   ±5.2%                                        │  │
│  │  趋势:   ↓ 下跌 -3.1%                                │  │
│  └─────────────────────────────────────────────────────┘  │
│                                                             │
│  历史数据:                                                  │
│  [日期       │  价格    │  变动  │  区域]                  │
│  2026-05-19  │  $4.10   │  0.0%  │  us-west-2             │
│  2026-05-18  │  $4.10   │  0.0%  │  us-west-2             │
│  ...                                                         │
└────────────────────────────────────────────────────────────┘
```

---

## 6. 通知设计

### 6.1 通知规则
1. **固定通知**：每天 08:00 必发一次汇总
2. **即时通知**：其他时间检测到价格变动时发送
3. **单日上限**：最多 2 次通知（固定1次 + 即时1次）

### 6.2 通知消息格式

**固定日报（08:00）：**
```
🔔 AWS GPU 价格日报 [08:00 汇总]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 有变动的型号：

  [B300]  📈 +0.5%
  旧价: $93.10 → 新价: $93.60
  变动: +$0.50

  [B200]  📉 -0.3%
  旧价: $82.50 → 新价: $82.25
  变动: -$0.25

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚪ 无变动的型号：

  [H200]  $42.00/小时 (持平)
  [H100]  $4.10/小时 (持平)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[时间] 2026-05-19 08:00:00
[来源] AWS 定价页面
```

**即时变动通知：**
```
🔔 AWS GPU 价格即时更新

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 价格变动：

  [B300]  📈 +0.5%
  旧价: $93.10 → 新价: $93.60
  变动: +$0.50

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚪ 无变动的型号：

  [B200]  $82.37/小时 (持平)
  [H200]  $42.00/小时 (持平)
  [H100]  $4.10/小时 (持平)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[时间] 2026-05-19 14:00:00
[来源] AWS 定价页面
[提示] 今日已通知 2/2 次
```

**连续横盘提醒（可选，暂不实现）：**
```
⚪ AWS GPU 价格稳定提醒

[型号] H100
[状态] 连续7天无变动
[当前价] $4.10/小时

[提示] 价格处于横盘状态
```

---

## 7. 部署方案

### 7.1 目录结构（ECS 上）
```
/opt/aws-gpu-price-monitor/
├── config/
│   └── settings.py          # 配置（含飞书 AppID/Secret）
├── src/
│   ├── collector.py
│   ├── database.py
│   ├── notifier.py
│   ├── visualizer.py
│   └── web_app.py
├── static/
├── data/
│   └── price_monitor.db
├── main.py
├── requirements.txt
└── README.md
```

### 7.2 Systemd 定时任务配置

**price-monitor.service：**
```ini
[Unit]
Description=AWS GPU Price Monitor Collector
After=network.target

[Service]
Type=oneshot
User=ubuntu
WorkingDirectory=/opt/aws-gpu-price-monitor
ExecStart=/usr/bin/python3 /opt/aws-gpu-price-monitor/main.py collect
Environment="PATH=/usr/bin"
```

**price-monitor.timer：**
```ini
[Unit]
Description=Run AWS GPU Price Monitor hourly

[Timer]
OnCalendar=*-*-* *:00:00
Persistent=true

[Install]
WantedBy=timers.target
```

**price-monitor-web.service：**
```ini
[Unit]
Description=AWS GPU Price Monitor Web App
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/opt/aws-gpu-price-monitor
ExecStart=/usr/bin/python3 /opt/aws-gpu-price-monitor/main.py web
Restart=always
Environment="PATH=/usr/bin"

[Install]
WantedBy=multi-user.target
```

### 7.3 部署步骤
1. 代码上传到 ECS `/opt/aws-gpu-price-monitor/`
2. 安装依赖：`pip install -r requirements.txt`
3. 配置飞书 AppID/Secret 到 `config/settings.py`
4. 初始化数据库：`python main.py init-db`
5. 配置 systemd timer 和 service
6. 启动 Web 服务：`systemctl start price-monitor-web`
7. 启用定时器：`systemctl enable --now price-monitor.timer`
8. 配置防火墙开放对应端口（如 8000）

---

## 8. 配置项

### 8.1 config/settings.py
```python
# 数据库配置
DB_PATH = "data/price_monitor.db"

# 飞书配置
LARK_APP_ID = "your_app_id"
LARK_APP_SECRET = "your_app_secret"

# 通知配置
SCHEDULED_NOTIFICATION_TIME = "08:00"
MAX_NOTIFICATIONS_PER_DAY = 2

# Web 配置
WEB_HOST = "0.0.0.0"
WEB_PORT = 8000

# 图表配置
CHART_MAX_POINTS = 30
STATIC_DIR = "static"

# 监控的 GPU 型号
GPU_MODELS = {
    'B300': ['p6-b300.48xlarge'],
    'B200': ['p6-b200.48xlarge'],
    'H200': ['p5e.48xlarge'],
    'H100': ['p5.48xlarge', 'p5.4xlarge']
}
```

---

## 9. 后续扩展（可选）

### 9.1 可添加的功能
- 更多 GPU 型号支持
- 多云平台对比（阿里云/AWS/GCP）
- 价格预测模型
- 告警规则自定义
- 数据导出（CSV/Excel）
- 用户认证（保护 Web 界面）

### 9.2 性能优化
- 历史数据归档（保留最近1年，更早的归档）
- 图表数据缓存
- 异步采集任务

---

## 10. 风险与注意事项

### 10.1 风险
- AWS 定价页面结构变化可能导致网页抓取失效
- AWS Price List API 需要 AWS 账号，有调用频率限制
- 飞书 API 限流可能导致通知发送失败

### 10.2 应对措施
- 双数据源互为备份（网页 + API）
- 记录采集失败日志，便于排查
- 通知发送失败时重试，同时记录到数据库
