"""
Baby Cry Recognizer - Web App for Tencent Cloud
Flask backend optimized for Tencent Cloud Serverless
"""
import os
import sys
import json
from datetime import datetime
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

# Add parent directory to path to import existing modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import NEED_CATEGORIES, BEHAVIOR_PATTERNS, REFERENCE_GUIDE
from ai_client import DeepSeekClient

app = Flask(__name__)
CORS(app)

# Initialize AI client
ai_client = DeepSeekClient()

# In-memory storage for web app
feedback_history = []

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze():
    """Analyze baby cry with features and behaviors"""
    try:
        data = request.get_json()
        
        # Get features and behaviors from request
        features = data.get('features', {})
        behaviors = data.get('behaviors', [])
        
        # Generate feature description
        feature_desc = generate_feature_description(features)
        
        # Call AI for analysis
        result = ai_client.analyze_cry(feature_desc, behaviors)
        
        return jsonify({
            'success': True,
            'result': result,
            'features': features,
            'behaviors': behaviors
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/feedback', methods=['POST'])
def save_feedback():
    """Save user feedback"""
    try:
        data = request.get_json()
        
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
        
        return jsonify({'success': True})
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/categories')
def get_categories():
    """Get need categories"""
    return jsonify({
        'success': True,
        'categories': NEED_CATEGORIES
    })

@app.route('/api/behaviors')
def get_behaviors():
    """Get behavior patterns"""
    return jsonify({
        'success': True,
        'behaviors': BEHAVIOR_PATTERNS
    })

@app.route('/api/guide/<need_code>')
def get_guide(need_code):
    """Get reference guide for a need"""
    guide = REFERENCE_GUIDE.get(need_code, {})
    return jsonify({
        'success': True,
        'guide': guide
    })

def generate_feature_description(features):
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

# Tencent Cloud Serverless entry point
def main_handler(event, context):
    """Tencent Cloud SCF entry point"""
    from werkzeug.serving import run_simple
    from io import BytesIO
    
    # Handle API Gateway request
    if 'httpMethod' in event:
        # Convert API Gateway event to Flask request
        with app.test_client() as client:
            method = event['httpMethod']
            path = event['path']
            headers = event.get('headers', {})
            body = event.get('body', '')
            
            if body:
                response = client.open(
                    path,
                    method=method,
                    headers=headers,
                    data=body
                )
            else:
                response = client.open(
                    path,
                    method=method,
                    headers=headers
                )
            
            return {
                'statusCode': response.status_code,
                'headers': dict(response.headers),
                'body': response.get_data(as_text=True)
            }
    
    return {
        'statusCode': 200,
        'body': 'Hello from Baby Cry Recognizer!'
    }

# For local development
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
