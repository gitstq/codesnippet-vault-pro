<div align="center">

# 🚀 CodeSnippet Vault Pro

**AI驱动的智能代码片段管理器，让代码复用更高效**

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-00a393.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GLM](https://img.shields.io/badge/GLM--5.1-Powered-orange.svg)](https://open.bigmodel.cn/)

[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)

</div>

---

## 简体中文

### 🎉 项目介绍

**CodeSnippet Vault Pro** 是一款专为开发者打造的智能代码片段管理工具。它不仅仅是传统的代码片段收藏夹，更是一个具备**AI智能分析**、**语义搜索**和**团队协作**功能的现代化代码管理平台。

#### 💡 灵感来源

在开发过程中，我们经常遇到这样的问题：
- 🔍 明明记得写过某个功能，却找不到代码在哪里
- 🏷️ 代码片段管理混乱，标签体系不完善
- 👥 团队内优秀的代码实践难以共享
- 🤖 希望能通过描述快速找到相关代码

CodeSnippet Vault Pro 正是为解决这些痛点而生！

#### ✨ 自研差异化亮点

1. **🤖 GLM-5.1 AI 深度集成** - 自动分析代码语义，智能生成标签和描述
2. **🔍 语义搜索** - 不再依赖关键词，用自然语言描述即可找到相关代码
3. **👥 团队协作** - 支持团队共享代码库，权限管理，版本控制
4. **🌐 多语言支持** - 支持 20+ 编程语言的语法高亮和分析
5. **⚡ 高性能架构** - FastAPI 驱动，异步处理，毫秒级响应

---

### ✨ 核心特性

| 特性 | 描述 | 状态 |
|------|------|------|
| 🤖 **AI 智能分析** | GLM-5.1 自动分析代码，生成标签和描述 | ✅ |
| 🔍 **语义搜索** | 基于代码含义的智能搜索 | ✅ |
| 🏷️ **智能标签** | 自动分类，支持自定义标签体系 | ✅ |
| 👥 **团队协作** | 团队共享、权限管理、代码审查 | ✅ |
| 🔐 **安全认证** | JWT Token + bcrypt 密码加密 | ✅ |
| 🌐 **RESTful API** | 完整的 API 接口，支持第三方集成 | ✅ |
| 📊 **数据统计** | 代码使用统计，团队活跃度分析 | ✅ |
| 🔌 **IDE 插件** | VS Code / JetBrains 插件支持 (开发中) | 🚧 |

---

### 🚀 快速开始

#### 环境要求

- **Python**: 3.9 或更高版本
- **操作系统**: Linux / macOS / Windows
- **内存**: 最低 512MB，推荐 1GB+
- **磁盘**: 最低 100MB 可用空间

#### 安装步骤

```bash
# 1. 克隆仓库
git clone https://github.com/gitstq/codesnippet-vault-pro.git
cd codesnippet-vault-pro

# 2. 创建虚拟环境
python -m venv venv

# 3. 激活虚拟环境
# Linux/macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 4. 安装依赖
pip install -r requirements.txt

# 5. 初始化数据库
codesnippet-vault init

# 6. 启动服务
codesnippet-vault server
```

#### 使用 Docker 运行

```bash
# 构建镜像
docker build -t codesnippet-vault-pro .

# 运行容器
docker run -d \
  -p 8000:8000 \
  -e GLM_API_KEY=your_api_key \
  --name codesnippet-vault \
  codesnippet-vault-pro
```

---

### 📖 详细使用指南

#### API 接口概览

启动服务后，访问 `http://localhost:8000/docs` 查看交互式 API 文档。

**核心接口：**

```bash
# 用户认证
POST   /api/v1/auth/register          # 用户注册
POST   /api/v1/auth/login             # 用户登录
POST   /api/v1/auth/refresh           # 刷新 Token

# 代码片段管理
GET    /api/v1/snippets               # 获取代码片段列表
POST   /api/v1/snippets               # 创建代码片段
GET    /api/v1/snippets/{id}          # 获取单个代码片段
PUT    /api/v1/snippets/{id}          # 更新代码片段
DELETE /api/v1/snippets/{id}          # 删除代码片段

# 智能搜索
GET    /api/v1/search?q={query}       # 搜索代码片段
POST   /api/v1/search/semantic        # 语义搜索

# 标签管理
GET    /api/v1/tags                   # 获取标签列表
POST   /api/v1/tags                   # 创建标签

# 团队协作
GET    /api/v1/teams                  # 获取团队列表
POST   /api/v1/teams                  # 创建团队
POST   /api/v1/teams/{id}/members     # 添加团队成员
```

#### 创建代码片段示例

```bash
# 登录获取 Token
TOKEN=$(curl -s -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=demo&password=demo" | jq -r '.access_token')

# 创建代码片段
curl -X POST http://localhost:8000/api/v1/snippets \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Python 异步 HTTP 请求",
    "description": "使用 httpx 发送异步 HTTP 请求",
    "code": "import httpx\n\nasync def fetch_data(url):\n    async with httpx.AsyncClient() as client:\n        response = await client.get(url)\n        return response.json()",
    "language": "python",
    "tags": ["python", "async", "http"],
    "is_public": true
  }'
```

#### 语义搜索示例

```bash
# 使用自然语言搜索代码
curl -X POST http://localhost:8000/api/v1/search/semantic \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "发送 HTTP 请求的异步代码",
    "use_semantic_search": true,
    "limit": 10
  }'
```

---

### 💡 设计思路与迭代规划

#### 技术选型原因

| 技术 | 选型原因 |
|------|----------|
| **FastAPI** | 高性能异步框架，自动生成 API 文档，类型安全 |
| **SQLAlchemy** | 强大的 ORM，支持多种数据库，迁移方便 |
| **Pydantic v2** | 数据验证和序列化，性能优秀 |
| **GLM-5.1** | 国产大模型，中文理解能力强，API 稳定 |
| **JWT** | 无状态认证，易于扩展，安全性高 |

#### 后续功能迭代计划

- [ ] **v1.1.0** - VS Code 插件发布
- [ ] **v1.2.0** - JetBrains 系列插件
- [ ] **v1.3.0** - 代码片段版本历史
- [ ] **v1.4.0** - 代码审查功能
- [ ] **v1.5.0** - 代码片段市场
- [ ] **v2.0.0** - 企业版功能（SSO、审计日志）

#### 社区贡献方向

- 🌍 多语言界面支持
- 🔌 更多 IDE 插件
- 📱 移动端应用
- 🧩 第三方集成（GitHub、GitLab）

---

### 📦 打包与部署指南

#### 使用 PyInstaller 打包

```bash
# 安装 PyInstaller
pip install pyinstaller

# 打包为可执行文件
pyinstaller --onefile --name csvault codesnippet_vault_pro/cli.py
```

#### 生产环境部署

```bash
# 使用 Gunicorn + Uvicorn
gunicorn codesnippet_vault_pro.api.main:app \
  -w 4 \
  -k uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

#### Docker Compose 部署

```yaml
version: '3.8'
services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/codesnippet
      - GLM_API_KEY=${GLM_API_KEY}
    depends_on:
      - db
  
  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
      - POSTGRES_DB=codesnippet
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

---

### 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

#### 提交规范

- **feat**: 新功能
- **fix**: 修复问题
- **docs**: 文档更新
- **refactor**: 代码重构
- **test**: 测试相关
- **chore**: 构建/工具相关

#### 开发流程

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feat/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: Add amazing feature'`)
4. 推送分支 (`git push origin feat/amazing-feature`)
5. 创建 Pull Request

---

### 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

---

## 繁體中文

### 🎉 專案介紹

**CodeSnippet Vault Pro** 是一款專為開發者打造的智能程式碼片段管理工具。它不僅僅是傳統的程式碼片段收藏夾，更是一個具備 **AI 智能分析**、**語義搜尋** 和 **團隊協作** 功能的現代化程式碼管理平台。

#### 💡 核心價值

- 🔍 **智能搜尋** - 用自然語言描述即可找到相關程式碼
- 🤖 **AI 分析** - GLM-5.1 自動分析程式碼語義，生成標籤
- 👥 **團隊協作** - 支援團隊共享程式碼庫，權限管理
- 🌐 **多語言支援** - 支援 20+ 程式語言

---

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🤖 **AI 智能分析** | GLM-5.1 自動分析程式碼，生成標籤和描述 |
| 🔍 **語義搜尋** | 基於程式碼含義的智能搜尋 |
| 🏷️ **智能標籤** | 自動分類，支援自定義標籤體系 |
| 👥 **團隊協作** | 團隊共享、權限管理、程式碼審查 |
| 🔐 **安全認證** | JWT Token + bcrypt 密碼加密 |

---

### 🚀 快速開始

```bash
# 安裝
pip install codesnippet-vault-pro

# 初始化
csvault init

# 啟動服務
csvault server
```

---

### 📖 API 文件

啟動服務後，訪問 `http://localhost:8000/docs` 查看互動式 API 文件。

---

### 📄 開源協議

[MIT License](LICENSE)

---

## English

### 🎉 Project Introduction

**CodeSnippet Vault Pro** is an intelligent code snippet management tool designed for developers. It's not just a traditional code snippet collector, but a modern code management platform with **AI-powered analysis**, **semantic search**, and **team collaboration** features.

#### 💡 Core Values

- 🔍 **Smart Search** - Find relevant code using natural language descriptions
- 🤖 **AI Analysis** - GLM-5.1 automatically analyzes code semantics and generates tags
- 👥 **Team Collaboration** - Support team-shared code libraries with permission management
- 🌐 **Multi-language Support** - Support for 20+ programming languages

---

### ✨ Key Features

| Feature | Description |
|---------|-------------|
| 🤖 **AI-Powered Analysis** | GLM-5.1 automatically analyzes code, generates tags and descriptions |
| 🔍 **Semantic Search** | Intelligent search based on code meaning |
| 🏷️ **Smart Tagging** | Auto-categorization with custom tag system support |
| 👥 **Team Collaboration** | Team sharing, permission management, code review |
| 🔐 **Secure Authentication** | JWT Token + bcrypt password encryption |

---

### 🚀 Quick Start

```bash
# Install
pip install codesnippet-vault-pro

# Initialize
csvault init

# Start server
csvault server
```

---

### 📖 API Documentation

After starting the service, visit `http://localhost:8000/docs` for interactive API documentation.

---

### 📄 License

[MIT License](LICENSE)

---

<div align="center">

**Made with ❤️ by GitStq**

⭐ Star us on GitHub — it motivates us a lot!

</div>
