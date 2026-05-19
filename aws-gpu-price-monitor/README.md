# AWS GPU 价格监控系统

监控 AWS EC2 P6/P5 系列 GPU 实例（B300/B200/H200/H100）的价格趋势，为算力租赁投资决策提供数据支持。

## 功能特性

- 每小时自动采集价格数据
- 记录历史价格到 SQLite 数据库
- 生成价格趋势折线图（支持天/周维度切换）
- Web 界面实时查看
- 飞书通知：每天早8点固定汇总，变动时即时通知（单日最多2次）
- 支持部署在阿里云 ECS 服务器上

## 安装

```bash
cd aws-gpu-price-monitor
pip install -r requirements.txt
```

## 配置

编辑 `config/settings.py` 或设置环境变量：

```bash
export LARK_APP_ID="your_app_id"
export LARK_APP_SECRET="your_app_secret"
export WEB_PORT="8000"
```

## 使用

### 初始化数据库

```bash
python main.py init-db
```

### 手动采集一次价格

```bash
python main.py collect
```

### 启动 Web 服务器

```bash
python main.py web
```

访问：http://localhost:8000

## 部署到阿里云 ECS

详见 docs/superpowers/plans/2026-05-19-aws-gpu-price-monitor.md

## 监控的 GPU 型号

| GPU 型号 | AWS 实例类型 |
|---------|-------------|
| B300 | p6-b300.48xlarge |
| B200 | p6-b200.48xlarge |
| H200 | p5e.48xlarge |
| H100 | p5.48xlarge, p5.4xlarge |

## 通知规则

1. 每天 08:00 必发一次汇总通知
2. 其他时间检测到价格变动时发送即时通知
3. 单日最多 2 次通知（固定1次 + 即时1次）
