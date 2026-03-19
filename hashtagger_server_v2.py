"""
HashTagger Web服务器 V2
支持内容→标签 和 关键词→帖子 两种模式
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from hashtag_generator import HashTagger
from content_generator import ContentGenerator
app = Flask(__name__, static_folder='.')
CORS(app)
API_KEY = "9aaa9dfb878c4a1aab6c5394d36864b7.WOPMC5LDXCoC9YUC"
tagger = HashTagger(API_KEY)
content_generator = ContentGenerator(API_KEY)
@app.route('/')
def index():
    return send_from_directory('.', 'hashtagger_web_v2.html')
@app.route('/api/generate-tags', methods=['POST'])
def generate_tags():
    try:
        data = request.get_json()
        content = data.get('content', '')
        platform = data.get('platform', 'xiaohongshu')
        count = data.get('count', 15)
        
        if not content:
            return jsonify({'success': False, 'error': '内容不能为空'})
        
        result = tagger.generate_hashtags(content=content, platform=platform, count=count)
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})
@app.route('/api/generate-post', methods=['POST'])
def generate_post():
    try:
        data = request.get_json()
        keywords = data.get('keywords', '')
        platform = data.get('platform', 'xiaohongshu')
        style = data.get('style', '种草')
        
        if not keywords:
            return jsonify({'success': False, 'error': '关键词不能为空'})
        
        result = content_generator.generate_post(keywords=keywords, platform=platform, style=style)
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})
@app.route('/api/platforms', methods=['GET'])
def get_platforms():
    platforms = [
        {'id': 'xiaohongshu', 'name': '小红书', 'max_tags': 15},
        {'id': 'douyin', 'name': '抖音', 'max_tags': 5},
        {'id': 'instagram', 'name': 'Instagram', 'max_tags': 30},
        {'id': 'tiktok', 'name': 'TikTok', 'max_tags': 5},
        {'id': 'twitter', 'name': 'Twitter/X', 'max_tags': 3},
        {'id': 'linkedin', 'name': 'LinkedIn', 'max_tags': 5}
    ]
    return jsonify(platforms)
@app.route('/api/styles', methods=['GET'])
def get_styles():
    styles = [
        {'id': '种草', 'name': '种草', 'description': '推荐好物，分享体验'},
        {'id': '教程', 'name': '教程', 'description': '步骤清晰，干货满满'},
        {'id': '分享', 'name': '分享', 'description': '真实记录，情感共鸣'},
        {'id': '测评', 'name': '测评', 'description': '客观评价，专业分析'},
        {'id': '故事', 'name': '故事', 'description': '有情节，有情感'}
    ]
    return jsonify(styles)
if __name__ == '__main__':
    print("=" * 60)
    print("HashTagger Web服务器 V2 启动中...")
    print("=" * 60)
    print("功能：")
    print("  1. 内容→标签：输入帖子内容，生成推荐标签")
    print("  2. 关键词→帖子：输入关键词，生成完整帖子")
    print("=" * 60)
    print("访问地址: http://localhost:5000")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=True)
