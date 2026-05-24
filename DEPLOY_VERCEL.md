# Vercel 免费部署指南

## 🎯 特点
- ✅ **完全免费** - 无隐藏费用
- ✅ **自动 HTTPS** - 无需配置证书
- ✅ **全球 CDN** - 访问速度快
- ✅ **自定义域名** - 免费绑定
- ✅ **自动部署** - Git 推送自动更新

---

## 📋 前置要求

1. GitHub 账号
2. Vercel 账号（可用 GitHub 登录）
3. DeepSeek API 密钥

---

## 🚀 部署步骤

### 步骤 1：准备代码

确保你的项目结构如下：

```
web/
├── api/                    # API 函数目录
│   ├── analyze.py         # 分析 API
│   ├── behaviors.py       # 获取行为列表
│   ├── categories.py      # 获取分类列表
│   └── feedback.py        # 反馈 API
├── index.html             # 前端页面
├── vercel.json            # Vercel 配置
└── DEPLOY_VERCEL.md       # 本文件
```

### 步骤 2：创建 GitHub 仓库

1. 登录 [GitHub](https://github.com)
2. 创建新仓库，如 `baby-cry-recognizer`
3. 上传代码到仓库：

```bash
# 在项目根目录执行
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/你的用户名/baby-cry-recognizer.git
git push -u origin main
```

### 步骤 3：部署到 Vercel

#### 方式 A：通过 Web 界面（推荐）

1. 登录 [Vercel](https://vercel.com)
2. 点击 **Add New Project**
3. 选择你的 GitHub 仓库
4. 配置：
   - **Framework Preset**: Other
   - **Root Directory**: `web`
   - 其他保持默认
5. 点击 **Environment Variables**，添加：
   ```
   DEEPSEEK_API_KEY = 你的DeepSeek API密钥
   ```
6. 点击 **Deploy**

#### 方式 B：通过命令行

```bash
# 安装 Vercel CLI
npm i -g vercel

# 登录
vercel login

# 进入项目目录
cd web

# 部署
vercel

# 设置环境变量
vercel env add DEEPSEEK_API_KEY

# 重新部署
vercel --prod
```

### 步骤 4：验证部署

部署完成后，Vercel 会提供一个域名，如：
`https://baby-cry-recognizer-你的用户名.vercel.app`

访问该链接，测试应用是否正常工作。

---

## 🌐 绑定自定义域名（可选）

### 使用 Vercel 提供的免费域名
- 自动获得 `xxx.vercel.app` 域名
- 无需额外配置

### 绑定自己的域名

1. 在 Vercel 项目设置中找到 **Domains**
2. 输入你的域名，如 `baby.junxiaobai.com`
3. 根据提示添加 DNS 记录：
   - 类型：CNAME
   - 名称：baby
   - 值：cname.vercel-dns.com
4. 等待 DNS 生效（通常几分钟到几小时）

---

## 🔄 自动部署

绑定 GitHub 后，每次推送代码到 main 分支，Vercel 会自动重新部署。

```bash
# 修改代码后
git add .
git commit -m "Update something"
git push

# Vercel 会自动部署新版本
```

---

## ⚙️ 环境变量管理

### 通过 Web 界面
1. 进入项目设置
2. 点击 **Environment Variables**
3. 添加/修改变量

### 通过 CLI
```bash
vercel env add 变量名
vercel env rm 变量名
vercel env ls
```

---

## 📊 使用限制

Vercel 免费版限制：
- **构建次数**: 无限制
- **带宽**: 100GB/月（足够用）
- **函数执行时间**: 10秒（分析 API 足够）
- **函数并发**: 1000

对于个人项目完全够用！

---

## 🐛 故障排查

### 部署失败
1. 检查 `vercel.json` 配置是否正确
2. 查看 Vercel 部署日志
3. 确保 API 函数放在 `api/` 目录

### API 返回 500 错误
1. 检查环境变量 `DEEPSEEK_API_KEY` 是否设置
2. 查看 Vercel Functions 日志
3. 确认 DeepSeek API 密钥有效

### 前端无法调用 API
1. 检查浏览器控制台是否有 CORS 错误
2. 确认 API 路径正确（`/api/xxx`）

---

## 💡 优化建议

### 1. 添加自定义域名
使用自己的域名更专业，如 `baby.junxiaobai.com`

### 2. 配置 Analytics
Vercel 提供免费的网站分析：
- 项目设置 → Analytics → Enable

### 3. 添加密码保护（可选）
如果只想自己使用：
```json
// vercel.json
{
  "routes": [
    {
      "src": "/(.*)",
      "dest": "/index.html",
      "headers": {
        "WWW-Authenticate": "Basic realm=\"Secure Area\""
      }
    }
  ]
}
```

---

## 📱 使用说明

部署完成后：
1. 手机浏览器访问你的域名
2. 点击"添加到主屏幕"（像原生 App 一样使用）
3. 录制宝宝哭声并分析

---

## 🆘 需要帮助？

- Vercel 文档：https://vercel.com/docs
- 社区论坛：https://github.com/vercel/vercel/discussions
- 提交 Issue 到 GitHub 仓库

---

## ✨ 总结

Vercel 部署优势：
- 零成本
- 简单快速（5分钟完成）
- 自动 HTTPS
- 全球 CDN 加速
- Git 集成自动部署

**推荐新手使用！**
