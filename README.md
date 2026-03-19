# HashTagger - AI 智能标签生成器
✨ **AI 驱动的社交媒体标签生成器，一键为您的内容生成热门标签！**
## 🚀 一键云部署
项目已预先配置好支持以下平台 **一键部署**：
### 1️⃣ Render 部署（推荐免费）
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=YOUR_REPO_URL)
**步骤：**
1. 将本项目推送到你的 GitHub
2. 访问 https://dashboard.render.com/
3. 选择 "New Web Service" → 连接你的仓库
4. Render 会自动读取 `render.yaml` 配置
5. 点击 "Deploy" 等待部署完成即可 ✅
### 2️⃣ Railway 部署
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new/template)
**步骤：**
1. Fork 本项目到你的 GitHub
2. 在 Railway 导入项目
3. Railway 自动读取 `railway.toml` 配置
4. 一键部署完成 🎉
### 3️⃣ 本地运行开发环境
** requirements.txt 依赖：**
```
flask==2.3.3
gunicorn==21.2.0
```
**启动步骤：**
```bash
# 安装依赖
pip install -r requirements.txt
# 启动服务
python hashtagger_server_v2.py
# 或使用 gunicorn 生产环境
gunicorn hashtagger_server_v2:app --bind 0.0.0.0:5000
```
打开浏览器访问: http://localhost:5000
## 🎯 功能特性
- 🤖 **AI 智能生成** - 根据内容智能分析生成相关标签
- 📱 **响应式设计** - 完美支持 PC/移动端浏览
- ⚡ **快速响应** - 即时生成，无需等待
- 🎨 **美观界面** - 现代化 UI 设计，用户体验一流
- 🔒 **本地运行** - 数据不离开你的服务器，隐私安全
## 📁 项目结构
```
.
├── hashtagger_server_v2.py    # Flask 服务器主文件
├── hashtag_generator.py       # 标签生成核心算法
├── content_generator.py       # 内容生成模块
├── hashtagger_web_v2.html     # 完整 Web 界面
├── index.html                 # 入口页面
├── requirements.txt           # Python 依赖
├── render.yaml                # Render 部署配置
└── railway.toml              # Railway 部署配置
```
## 🎓 使用说明
1. **输入内容** - 在文本框输入你的文章、标题或内容
2. **选择平台** - 选择你要发布的社交媒体平台
3. **点击生成** - AI 立即为你生成优化的标签
4. **一键复制** - 点击复制按钮，直接粘贴到你的社交媒体
## 🌟 平台支持
- ✅ Instagram
- ✅ TikTok
- ✅ YouTube
- ✅ Twitter/X
- ✅ Facebook
- ✅ Pinterest
- 支持更多平台自定义
## 📝 许可证
MIT License - 可免费用于商业和非商业项目
## 🚀 部署状态
✅ 项目已完成云部署配置，可以直接推送到 GitHub 并一键部署到 Render/Railway！
---
*由 AiPy 团队智能构建 💪*
