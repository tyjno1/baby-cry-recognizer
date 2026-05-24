#!/bin/bash
# 腾讯云部署脚本 - 云服务器 CVM 版本
# Tencent Cloud Deployment Script for CVM

echo "=========================================="
echo "婴儿意图理解器by junxiaobai - 部署脚本"
echo "=========================================="
echo ""

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 检查是否为 root 用户
if [ "$EUID" -ne 0 ]; then 
    echo -e "${RED}请使用 sudo 运行此脚本${NC}"
    exit 1
fi

# 更新系统
echo -e "${YELLOW}[1/8] 更新系统...${NC}"
apt update && apt upgrade -y

# 安装必要软件
echo -e "${YELLOW}[2/8] 安装必要软件...${NC}"
apt install -y python3 python3-pip python3-venv nginx git supervisor

# 创建应用目录
echo -e "${YELLOW}[3/8] 创建应用目录...${NC}"
APP_DIR="/var/www/baby-cry-recognizer"
mkdir -p $APP_DIR
cd $APP_DIR

# 提示用户上传代码
echo -e "${YELLOW}[4/8] 请上传代码到 $APP_DIR${NC}"
echo "你可以使用以下命令从本地上传："
echo "scp -r web/ root@你的服务器IP:$APP_DIR/"
echo ""
read -p "代码上传完成后按回车继续..."

# 创建虚拟环境
echo -e "${YELLOW}[5/8] 创建 Python 虚拟环境...${NC}"
cd $APP_DIR/web
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# 配置环境变量
echo -e "${YELLOW}[6/8] 配置环境变量...${NC}"
if [ ! -f .env ]; then
    echo "DEEPSEEK_API_KEY=your_api_key_here" > .env
    echo "DEEPSEEK_BASE_URL=https://api.deepseek.com" >> .env
    echo "DEEPSEEK_MODEL=deepseek-chat" >> .env
    echo -e "${RED}请编辑 .env 文件，填入你的 DeepSeek API 密钥${NC}"
    nano .env
fi

# 配置 Supervisor
echo -e "${YELLOW}[7/8] 配置 Supervisor...${NC}"
cat > /etc/supervisor/conf.d/baby-cry.conf << EOF
[program:baby-cry]
directory=$APP_DIR/web
command=$APP_DIR/web/venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 app:app
autostart=true
autorestart=true
user=www-data
group=www-data
environment=PATH="$APP_DIR/web/venv/bin"
stderr_logfile=/var/log/baby-cry.err.log
stdout_logfile=/var/log/baby-cry.out.log
EOF

supervisorctl reread
supervisorctl update
supervisorctl start baby-cry

# 配置 Nginx
echo -e "${YELLOW}[8/8] 配置 Nginx...${NC}"
cat > /etc/nginx/sites-available/baby-cry << 'EOF'
server {
    listen 80;
    server_name _;  # 接受所有域名

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static {
        alias /var/www/baby-cry-recognizer/web/static;
        expires 30d;
    }
}
EOF

ln -sf /etc/nginx/sites-available/baby-cry /etc/nginx/sites-enabled/
rm -f /etc/nginx/sites-enabled/default

nginx -t && systemctl restart nginx

# 开放防火墙端口
echo -e "${YELLOW}[额外] 配置防火墙...${NC}"
ufw allow 80/tcp
ufw allow 443/tcp
ufw --force enable

echo ""
echo "=========================================="
echo -e "${GREEN}部署完成！${NC}"
echo "=========================================="
echo ""
echo "应用已启动，访问地址："
echo "  http://$(curl -s ifconfig.me)"
echo ""
echo "管理命令："
echo "  查看状态: supervisorctl status baby-cry"
echo "  重启应用: supervisorctl restart baby-cry"
echo "  查看日志: tail -f /var/log/baby-cry.out.log"
echo "  查看错误: tail -f /var/log/baby-cry.err.log"
echo ""
echo "如果需要配置 HTTPS，请："
echo "  1. 在腾讯云申请 SSL 证书"
echo "  2. 修改 Nginx 配置添加 443 端口"
echo ""
