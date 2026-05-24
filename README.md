# Baby Cry Recognizer - Web App

婴儿哭声意图理解器 Web 版本

## 功能特点

- 🎤 录音功能（Web Audio API）
- 🔍 AI 智能分析哭声
- 👀 行为观察记录
- 📊 实时结果显示
- 👍 用户反馈收集

## 快速开始

### 1. 安装依赖

```bash
cd web
pip install -r requirements.txt
```

### 2. 配置环境变量

创建 `.env` 文件：

```env
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-chat
```

### 3. 运行应用

```bash
python app.py
```

访问 http://localhost:5000

## 部署到生产环境

### 使用 Gunicorn

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### 使用 Docker

```bash
docker build -t baby-cry-web .
docker run -p 5000:5000 baby-cry-web
```

### 部署到云平台

支持一键部署到：
- Vercel
- Railway
- Render
- Heroku

## 技术栈

- **后端**: Flask + Flask-CORS
- **前端**: HTML5 + CSS3 + JavaScript (原生)
- **AI**: DeepSeek API
- **录音**: Web Audio API + MediaRecorder

## 浏览器支持

- Chrome 60+
- Firefox 55+
- Safari 14+
- Edge 79+

## 注意事项

1. 录音功能需要 HTTPS 环境（本地开发除外）
2. 首次使用需要授予麦克风权限
3. 建议使用现代浏览器获得最佳体验
