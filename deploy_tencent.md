# 腾讯云部署指南

## 📋 部署方式选择

腾讯云提供多种部署方式，推荐以下两种：

### 方式一：云服务器 CVM（推荐，简单稳定）
### 方式二：云函数 SCF + API 网关（Serverless，按需付费）

---

## 方式一：云服务器 CVM 部署

### 步骤 1：购买云服务器

1. 登录 [腾讯云控制台](https://console.cloud.tencent.com/)
2. 进入 **云服务器 CVM** → 实例 → 新建
3. 配置选择：
   - **地域**：选择离你最近的（如广州、北京、上海）
   - **机型**：入门配置即可（1核2GB）
   - **镜像**：Ubuntu 22.04 LTS
   - **带宽**：3Mbps 足够
   - **费用**：约 50-100元/月

### 步骤 2：连接服务器

```bash
# 使用 SSH 连接（Windows 可用 PuTTY 或 Git Bash）
ssh ubuntu@你的服务器IP
```

### 步骤 3：安装环境

```bash
# 更新系统
sudo apt update && sudo apt upgrade -y

# 安装 Python 和 pip
sudo apt install python3 python3-pip python3-venv git -y

# 克隆代码（或上传代码）
cd ~
git clone https://github.com/yourusername/baby_cry_recognizer.git
cd baby_cry_recognizer/web

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 步骤 4：配置环境变量

```bash
# 创建 .env 文件
nano .env
```

添加内容：
```
DEEPSEEK_API_KEY=你的API密钥
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-chat
```

### 步骤 5：运行应用

```bash
# 测试运行
python app.py

# 生产环境使用 Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### 步骤 6：配置 Nginx（可选，推荐）

```bash
# 安装 Nginx
sudo apt install nginx -y

# 配置 Nginx
sudo nano /etc/nginx/sites-available/baby_cry
```

添加配置：
```nginx
server {
    listen 80;
    server_name 你的域名或IP;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

启用配置：
```bash
sudo ln -s /etc/nginx/sites-available/baby_cry /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 步骤 7：配置域名和 HTTPS（可选）

1. 在腾讯云购买域名（约 10-50元/年）
2. 添加 DNS 解析到服务器 IP
3. 申请 SSL 证书（腾讯云免费申请）
4. 配置 HTTPS

---

## 方式二：云函数 SCF + API 网关（Serverless）

### 步骤 1：安装 Serverless Framework

```bash
# 安装 Node.js（如果还没有）
# 然后安装 serverless
npm install -g serverless

# 安装腾讯云插件
npm install -g serverless-tencent-scf
```

### 步骤 2：配置腾讯云凭证

```bash
# 登录腾讯云获取 SecretId 和 SecretKey
# 访问：https://console.cloud.tencent.com/cam/capi

# 配置凭证
serverless credentials set --platform tencent --key 你的SecretId --secret 你的SecretKey
```

### 步骤 3：修改配置

编辑 `serverless.yml`：
- 修改 `region` 为你想要的区域
- 修改 `environment.variables.DEEPSEEK_API_KEY` 为你的 API 密钥

### 步骤 4：部署

```bash
cd web

# 部署
serverless deploy

# 部署完成后会显示访问地址
```

### 步骤 5：绑定自定义域名（可选）

1. 在腾讯云 API 网关控制台找到你的服务
2. 点击 **自定义域名**
3. 添加你的域名并配置 CNAME
4. 申请 SSL 证书并绑定

---

## 💰 费用估算

### 云服务器 CVM
- 1核2GB + 3Mbps：约 50-100元/月
- 域名：约 30元/年
- SSL 证书：免费

### 云函数 SCF
- 调用次数：前 100万次/月 免费
- 资源使用：按实际使用计费，通常 < 10元/月
- API 网关：前 100万次/月 免费
- **总计：基本免费或极低费用**

---

## 🔧 常见问题

### 1. 防火墙设置

确保服务器防火墙开放 80/443 端口：
```bash
sudo ufw allow 80
sudo ufw allow 443
sudo ufw enable
```

### 2. 后台运行

使用 systemd 或 supervisor：
```bash
# 安装 supervisor
sudo apt install supervisor -y

# 创建配置
sudo nano /etc/supervisor/conf.d/baby_cry.conf
```

添加：
```ini
[program:baby_cry]
directory=/home/ubuntu/baby_cry_recognizer/web
command=/home/ubuntu/baby_cry_recognizer/web/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app
autostart=true
autorestart=true
stderr_logfile=/var/log/baby_cry.err.log
stdout_logfile=/var/log/baby_cry.out.log
```

启动：
```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start baby_cry
```

### 3. 日志查看

```bash
# 查看应用日志
sudo tail -f /var/log/baby_cry.out.log

# 查看错误日志
sudo tail -f /var/log/baby_cry.err.log
```

---

## 📱 使用说明

部署完成后：
1. 访问你的域名或 IP 地址
2. 点击"开始录音"录制宝宝哭声
3. 勾选观察到的行为（可选）
4. 点击"分析哭声"获取结果
5. 可以给结果反馈帮助改进

---

## 🆘 需要帮助？

- 腾讯云文档：https://cloud.tencent.com/document/product
- Serverless 文档：https://serverless.com/cn/framework/docs/
- 遇到问题可以查看日志或提交工单
