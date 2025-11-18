# AI Chat

一个简洁美观的AI聊天应用，使用本地模型进行对话。

## 功能特点

- 🎨 现代化的UI设计，参考主流AI对话应用
- 💬 流畅的对话体验
- ⚙️ 灵活的配置系统
- 🚀 支持Ollama本地模型
- 📱 响应式设计，支持移动端

## 项目结构

```
DeV4T/
├── app.py              # Flask后端服务器（端口15001）
├── frontend_server.py  # 前端服务器（端口15000）
├── config.json         # 配置文件
├── requirements.txt    # Python依赖
├── static/
│   ├── index.html     # 前端页面
│   ├── style.css      # 样式文件
│   └── script.js      # 前端逻辑
└── README.md          # 项目说明
```

## 安装和运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置模型

编辑 `config.json` 文件，配置你的本地模型API地址：

```json
{
  "model": {
    "api_url": "http://localhost:8000/v1/chat/completions",
    "model_name": "local-model",
    "temperature": 0.7,
    "max_tokens": 2048
  },
  "server": {
    "host": "0.0.0.0",
    "port": 15001,
    "debug": false
  },
  "frontend": {
    "port": 15000
  }
}
```

**配置说明：**
- `api_url`: 本地模型服务的API地址（需要支持OpenAI兼容的chat/completions接口）
- `model_name`: 模型名称，需要与你的本地模型服务中配置的名称一致
- `temperature`: 生成温度（0-1），值越高越随机
- `max_tokens`: 最大生成token数

### 3. 确保本地模型服务运行

确保你的本地模型服务已启动并运行在配置的地址上。支持的模型服务包括：
- vLLM（默认端口8000）
- text-generation-inference
- 其他支持OpenAI兼容API的本地模型服务

### 4. 启动应用

需要同时启动后端和前端服务器：

**终端1 - 启动后端服务器（端口15001）：**
```bash
python app.py
```

**终端2 - 启动前端服务器（端口15000）：**
```bash
python frontend_server.py
```

### 5. 访问应用

打开浏览器访问：http://localhost:15000

## 配置说明

### 模型配置

- `api_url`: 本地模型服务的API地址（需要支持OpenAI兼容的chat/completions接口）
- `model_name`: 模型名称，需要与本地模型服务中配置的名称一致
- `temperature`: 生成温度（0-1），值越高越随机
- `max_tokens`: 最大生成token数

### 服务器配置

- `host`: 后端服务器监听地址
- `port`: 后端服务器端口（默认15001）
- `debug`: 是否开启调试模式

### 前端配置

- `port`: 前端服务器端口（默认15000）

## 使用说明

1. 在输入框中输入消息
2. 按 Enter 发送（Shift+Enter 换行）
3. 点击"清空对话"按钮清除所有历史记录
4. 支持基本的Markdown格式（代码块、行内代码等）

## 技术栈

- **后端**: Flask + Python
- **前端**: HTML + CSS + JavaScript
- **模型**: 本地部署模型（支持OpenAI兼容API）

## 注意事项

- 确保本地模型服务已正确安装和运行，并支持OpenAI兼容的API接口
- 模型服务需要提供 `/v1/chat/completions` 端点
- 建议在本地网络环境下使用，确保模型服务可访问
- 如果使用vLLM，默认API地址为 `http://localhost:8000/v1/chat/completions`

