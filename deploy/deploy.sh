# =========================================
# 点菜网站 - 阿里云部署指南
# =========================================
#
# 1. 购买阿里云 ECS（CentOS 7+ / Ubuntu 20.04+）
#
# 2. 安全组开放端口: 80, 443, 22
#
# 3. SSH 登录服务器后，执行以下步骤：
#

# ---- 安装基础依赖 ----
sudo apt update && sudo apt install -y python3 python3-pip nginx mysql-server git

# ---- 安装 Node.js (用于前端构建) ----
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install -y nodejs

# ---- 配置 MySQL ----
sudo mysql_secure_installation
sudo mysql -e "CREATE DATABASE order_db; CREATE USER 'order_user'@'localhost' IDENTIFIED BY 'your_password'; GRANT ALL ON order_db.* TO 'order_user'@'localhost'; FLUSH PRIVILEGES;"

# ---- 部署后端 ----
# 将 backend 目录拷贝至 /var/www/order-backend
sudo mkdir -p /var/www/order-backend
sudo cp -r backend/* /var/www/order-backend/
cd /var/www/order-backend
sudo pip3 install -r requirements.txt

# 修改 config.py 中的 DATABASE_URL 指向你的 MySQL
# 设置环境变量:
export DATABASE_URL='mysql+pymysql://order_user:your_password@localhost:3306/order_db'
export SECRET_KEY='your-random-secret-key'
export JWT_SECRET_KEY='your-random-jwt-key'

# ---- 部署前端 ----
# 在本地构建前端:
cd frontend
npm install
npm run build

# 拷贝 dist 到服务器:
sudo rm -rf /var/www/order-frontend/dist
sudo mkdir -p /var/www/order-frontend
sudo cp -r dist /var/www/order-frontend/

# ---- 配置 Nginx ----
sudo cp deploy/nginx.conf /etc/nginx/sites-available/order
sudo ln -s /etc/nginx/sites-available/order /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl restart nginx

# ---- 配置后端服务 ----
sudo cp deploy/order-backend.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable order-backend
sudo systemctl start order-backend

# ---- 初始化管理员账号 ----
# 注册一个账号后，在 MySQL 中手动将其角色改为 admin:
# mysql -e "UPDATE order_db.users SET role='admin' WHERE username='your_admin_username';"

# ---- 配置 HTTPS (可选，使用 Let's Encrypt) ----
# sudo apt install -y certbot python3-certbot-nginx
# sudo certbot --nginx -d your-domain.com

# ---- 查看日志 ----
# sudo journalctl -u order-backend -f
# sudo tail -f /var/log/nginx/error.log
