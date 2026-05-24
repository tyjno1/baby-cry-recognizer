"""
Vercel Serverless Function for DeepSeek API
分析婴儿哭声的 API 端点
"""
import os
import json
from http.server import BaseHTTPRequestHandler
from urllib import request, error

# DeepSeek API configuration
DEEPSEEK_API_KEY = os.environ.get('DEEPSEEK_API_KEY', '')
DEEPSEEK_BASE_URL = os.environ.get('DEEPSEEK_BASE_URL', 'https://api.deepseek.com')
DEEPSEEK_MODEL = os.environ.get('DEEPSEEK_MODEL', 'deepseek-chat')

# Need categories
NEED_CATEGORIES = {
    "hungry": "饿了",
    "poop": "大便",
    "pee": "小便",
    "sleepy": "困了",
    "bored": "无聊/要陪",
    "gassy": "胃胀气/身体不适"
}

# Behavior patterns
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
    def do_POST(self):
        # Enable CORS
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        
        # Handle preflight
        if self.command == 'OPTIONS':
            return
        
        try:
            # Read request body
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            # Get features and behaviors
            features = data.get('features', {})
            behaviors = data.get('behaviors', [])
            
            # Generate feature description
            feature_desc = self.generate_feature_description(features)
            
            # Call DeepSeek API
            result = self.analyze_cry(feature_desc, behaviors)
            
            response = {
                'success': True,
                'result': result,
                'features': features,
                'behaviors': behaviors
            }
            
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
    
    def generate_feature_description(self, features):
        """Generate text description from audio features"""
        desc_parts = []
        
        if 'mean_amp' in features:
            desc_parts.append(f"平均振幅: {features['mean_amp']:.4f}")
        if 'std_amp' in features:
            desc_parts.append(f"振幅标准差: {features['std_amp']:.4f}")
        if 'zcr' in features:
            desc_parts.append(f"过零率: {features['zcr']:.4f}")
        if 'rms' in features:
            desc_parts.append(f"RMS能量: {features['rms']:.4f}")
        if 'spectral_centroid' in features:
            desc_parts.append(f"频谱质心: {features['spectral_centroid']:.1f}Hz")
        if 'f0' in features:
            desc_parts.append(f"基频: {features['f0']:.1f}Hz")
        
        return "; ".join(desc_parts) if desc_parts else "音频特征数据"
    
    def analyze_cry(self, feature_description, behaviors=None):
        """Analyze baby cry with DeepSeek API"""
        categories_desc = "\n".join([f"- {k}: {v}" for k, v in NEED_CATEGORIES.items()])
        behaviors_desc = "\n".join([f"- {k}: {v}" for k, v in BEHAVIOR_PATTERNS.items()])
        
        behavior_text = ""
        if behaviors:
            selected = [BEHAVIOR_PATTERNS.get(b, b) for b in behaviors]
            behavior_text = f"\n观察到的行为：{', '.join(selected)}"
        
        system_prompt = f"""你是一位专业的婴儿护理专家。根据提供的音频特征和行为表现，判断宝宝的需求类别。

可用需求类别：
{categories_desc}

可用行为表现：
{behaviors_desc}

分析规则：
1. 结合音频特征和行为表现进行综合判断
2. 行为表现是强指示信号，请给予较高权重
3. 只返回JSON格式，不要其他文字：
{{
    "need": "category_code",
    "confidence": 0.85,
    "reason": "简要分析理由（中文）"
}}
"""
        
        user_content = f"{feature_description}{behavior_text}"
        
        try:
            # Prepare API request
            api_url = f"{DEEPSEEK_BASE_URL}/v1/chat/completions"
            headers = {
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {DEEPSEEK_API_KEY}'
            }
            
            payload = {
                'model': DEEPSEEK_MODEL,
                'messages': [
                    {'role': 'system', 'content': system_prompt},
                    {'role': 'user', 'content': user_content}
                ],
                'temperature': 0.3,
                'max_tokens': 500
            }
            
            # Make API call
            req = request.Request(
                api_url,
                data=json.dumps(payload).encode('utf-8'),
                headers=headers,
                method='POST'
            )
            
            with request.urlopen(req, timeout=30) as response:
                result = json.loads(response.read().decode('utf-8'))
                content = result['choices'][0]['message']['content']
                
                # Parse JSON response
                content = content.replace('```json', '').replace('```', '').strip()
                parsed = json.loads(content)
                
                # Validate need code
                if parsed['need'] not in NEED_CATEGORIES:
                    parsed['need'] = 'hungry'
                    parsed['confidence'] = 0.0
                
                return parsed
                
        except Exception as e:
            print(f"API call failed: {e}")
            return {
                'need': 'hungry',
                'confidence': 0.0,
                'reason': f'API调用失败：{str(e)}'
            }
