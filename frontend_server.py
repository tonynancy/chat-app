#!/usr/bin/env python3
"""
前端服务器
在15000端口提供静态文件服务
"""

import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

# 加载配置
def load_config():
    """加载配置文件"""
    config_path = os.path.join(os.path.dirname(__file__), 'config.json')
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)

config = load_config()

# 获取static目录的绝对路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, 'static')

class FrontendHandler(SimpleHTTPRequestHandler):
    """前端文件处理器"""
    
    def end_headers(self):
        # 添加CORS头
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def translate_path(self, path):
        """将URL路径转换为文件系统路径"""
        # 移除查询参数
        path = path.split('?')[0]
        path = path.split('#')[0]
        
        # 如果访问根路径，返回index.html
        if path == '/' or path == '':
            path = '/index.html'
        
        # 移除开头的斜杠
        if path.startswith('/'):
            path = path[1:]
        
        # 构建完整路径
        file_path = os.path.join(STATIC_DIR, path)
        return file_path
    
    def do_GET(self):
        """处理GET请求"""
        try:
            file_path = self.translate_path(self.path)
            
            # 检查文件是否存在
            if not os.path.exists(file_path) or not os.path.isfile(file_path):
                self.send_error(404, "File not found")
                return
            
            # 确保文件在static目录内（安全）
            if not os.path.abspath(file_path).startswith(os.path.abspath(STATIC_DIR)):
                self.send_error(403, "Forbidden")
                return
            
            # 读取文件内容
            with open(file_path, 'rb') as f:
                content = f.read()
            
            # 设置Content-Type
            if file_path.endswith('.html'):
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
            elif file_path.endswith('.css'):
                self.send_response(200)
                self.send_header('Content-Type', 'text/css; charset=utf-8')
            elif file_path.endswith('.js'):
                self.send_response(200)
                self.send_header('Content-Type', 'application/javascript; charset=utf-8')
            else:
                self.send_response(200)
                self.send_header('Content-Type', 'application/octet-stream')
            
            self.send_header('Content-Length', str(len(content)))
            self.end_headers()
            self.wfile.write(content)
            
        except Exception as e:
            self.send_error(500, f"Server error: {str(e)}")

def run_server():
    """启动前端服务器"""
    frontend_config = config.get('frontend', {})
    port = frontend_config.get('port', 15000)
    host = '0.0.0.0'
    
    server = HTTPServer((host, port), FrontendHandler)
    print(f'前端服务器启动成功！')
    print(f'访问地址: http://localhost:{port}')
    print(f'按 Ctrl+C 停止服务器')
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\n服务器已停止')
        server.shutdown()

if __name__ == '__main__':
    run_server()

