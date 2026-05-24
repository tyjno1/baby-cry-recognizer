"""
Vercel Serverless Function - Get behaviors
"""
import json
from http.server import BaseHTTPRequestHandler

BEHAVIOR_PATTERNS = {
    "trembling": "细微颤抖",
    "mouth_open": "张嘴",
    "hand_foot_waving": "手舞足蹈",
    "body_stiff": "身体僵硬",
    "face_red": "脸红",
    "rubbing_eyes": "揉眼睛",
    "sucking_fingers": "吮手指",
    "arching_back": "挺腰/弓背",
    "kicking_legs": "蹬腿",
    "crying_escalate": "哭声渐强"
}

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        response = {
            'success': True,
            'behaviors': BEHAVIOR_PATTERNS
        }
        
        self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
