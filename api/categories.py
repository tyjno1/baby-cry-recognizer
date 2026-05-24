"""
Vercel Serverless Function - Get categories
"""
import json
from http.server import BaseHTTPRequestHandler

NEED_CATEGORIES = {
    "hungry": "饿了",
    "poop": "大便",
    "pee": "小便",
    "sleepy": "困了",
    "bored": "无聊/要陪",
    "gassy": "胃胀气/身体不适"
}

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        response = {
            'success': True,
            'categories': NEED_CATEGORIES
        }
        
        self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
