#!/usr/bin/env python3
"""
AI Chat Backend Server
使用本地模型提供聊天API服务
"""

import json
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# 加载配置
def load_config():
    """加载配置文件"""
    config_path = os.path.join(os.path.dirname(__file__), 'config.json')
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)

config = load_config()

def call_local_model(messages, model_name, api_url, temperature, max_tokens):
    """调用本地部署模型（OpenAI兼容API）"""
    payload = {
        "model": model_name,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False
    }
    
    try:
        response = requests.post(api_url, json=payload, timeout=120)
        response.raise_for_status()
        result = response.json()
        
        # 处理OpenAI兼容格式的响应
        if 'choices' in result and len(result['choices']) > 0:
            return {
                "message": {
                    "content": result['choices'][0]['message']['content']
                }
            }
        # 处理其他可能的响应格式
        elif 'message' in result:
            return result
        else:
            raise Exception(f"未知的响应格式: {result}")
            
    except requests.exceptions.RequestException as e:
        raise Exception(f"模型调用失败: {str(e)}")

def format_messages(history):
    """格式化消息历史"""
    messages = []
    for msg in history:
        messages.append({
            "role": msg["role"],
            "content": msg["content"]
        })
    return messages

@app.route('/api/chat', methods=['POST'])
def chat():
    """处理聊天请求"""
    try:
        data = request.json
        message = data.get('message', '').strip()
        history = data.get('history', [])
        
        if not message:
            return jsonify({"error": "消息不能为空"}), 400
        
        # 添加用户消息到历史
        history.append({"role": "user", "content": message})
        
        # 获取模型配置
        model_config = config['model']
        model_name = model_config['model_name']
        api_url = model_config['api_url']
        temperature = model_config.get('temperature', 0.7)
        max_tokens = model_config.get('max_tokens', 2048)
        
        # 格式化消息
        messages = format_messages(history)
        
        # 调用本地模型
        response = call_local_model(messages, model_name, api_url, temperature, max_tokens)
        ai_message = response.get('message', {}).get('content', '')
        
        # 添加AI回复到历史
        history.append({"role": "assistant", "content": ai_message})
        
        return jsonify({
            "message": ai_message,
            "history": history
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/config', methods=['GET'])
def get_config():
    """获取配置信息（不包含敏感信息）"""
    return jsonify({
        "model_name": config['model']['model_name']
    })

if __name__ == '__main__':
    server_config = config['server']
    app.run(
        host=server_config['host'],
        port=server_config['port'],
        debug=server_config['debug']
    )

