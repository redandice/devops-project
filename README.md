# 双机高可用架构与自动化运维系统

## 技术栈
Docker / Nginx / MySQL 8.0 / Redis / Python

## 启动
docker compose up -d

## 访问
- http://localhost:80 — 反向代理
- http://localhost:80/cache — Redis 缓存测试

## 目录结构
├── docker-compose.yml    # 容器编排
├── nginx.conf            # Nginx 配置
├── README.md
└── backend/
    ├── Dockerfile        # 后端镜像构建
    └── backend.py        # Python 后端
