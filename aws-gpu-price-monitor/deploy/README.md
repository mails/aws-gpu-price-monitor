# 部署说明

## 部署到阿里云 ECS

### 1. 上传代码

```bash
# 在本地打包
cd aws-gpu-price-monitor
tar czf ../aws-gpu-price-monitor.tar.gz .

# 上传到服务器
scp ../aws-gpu-price-monitor.tar.gz ubuntu@your-ecs-ip:/tmp/

# 在服务器上解压
ssh ubuntu@your-ecs-ip
sudo mkdir -p /opt/aws-gpu-price-monitor
sudo chown ubuntu:ubuntu /opt/aws-gpu-price-monitor
cd /opt/aws-gpu-price-monitor
tar xzf /tmp/aws-gpu-price-monitor.tar.gz
```

### 2. 安装依赖

```bash
cd /opt/aws-gpu-price-monitor
pip install -r requirements.txt
```

### 3. 配置飞书

编辑环境变量或修改 `config/settings.py`

```bash
export LARK_APP_ID="your_actual_app_id"
export LARK_APP_SECRET="your_actual_app_secret"
```

### 4. 初始化数据库

```bash
python main.py init-db
```

### 5. 配置 systemd 服务

```bash
# 复制 service 文件
sudo cp deploy/price-monitor.service /etc/systemd/system/
sudo cp deploy/price-monitor.timer /etc/systemd/system/
sudo cp deploy/price-monitor-web.service /etc/systemd/system/

# 编辑 service 文件，设置实际的 App ID 和 Secret
sudo nano /etc/systemd/system/price-monitor.service
sudo nano /etc/systemd/system/price-monitor-web.service

# 重新加载 systemd
sudo systemctl daemon-reload
```

### 6. 启动服务

```bash
# 启动 Web 服务
sudo systemctl start price-monitor-web
sudo systemctl enable price-monitor-web

# 启动定时采集
sudo systemctl enable --now price-monitor.timer

# 查看状态
sudo systemctl status price-monitor-web
sudo systemctl list-timers price-monitor.timer
```

### 7. 配置防火墙

```bash
# 开放 8000 端口
sudo ufw allow 8000/tcp
```

### 8. 测试

```bash
# 手动运行一次采集
cd /opt/aws-gpu-price-monitor
python main.py collect

# 访问 Web 界面
# 浏览器打开: http://your-ecs-ip:8000
```

## 查看日志

```bash
# 查看 Web 服务日志
sudo journalctl -u price-monitor-web -f

# 查看采集任务日志
sudo journalctl -u price-monitor.service -f
```
