"""
Vercel Serverless Function - Save feedback
简单的反馈收集（存储在内存中，Vercel 每次部署会重置）
"""
import json
from datetime import datetime
from http.server import BaseHTTPRequestHandler

# In-memory storage (will reset on each deployment)
feedback_history = []

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        
        if self.command == 'OPTIONS':
            return
        
        try:
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            feedback = {
                'timestamp': datetime.now().isoformat(),
                'result': data.get('result'),
                'is_correct': data.get('is_correct'),
                'correct_need': data.get('correct_need'),
                'features': data.get('features'),
                'behaviors': data.get('behaviors')
            }
            
            feedback_history.append(feedback)
            
            # Keep only last 100 entries
            if len(feedback_history) > 100:
                feedback_history.pop(0)
            
            response = {'success': True}
            
        except Exception as e:
            response = {
                'success': False,
                'error': str(e)
            }
        
        self.wfile.write(json.dumps(response).encode('utf-8'))
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
