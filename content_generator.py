"""
AI帖子内容生成器
根据关键词生成完整的社交媒体帖子
"""
from typing import Dict, List
import requests
import re
class ContentGenerator:
    """AI帖子内容生成器"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
        self.model = "glm-4-flash"
        
    def generate_post(
        self,
        keywords: str,
        platform: str = "xiaohongshu",
        style: str = "种草",
        length: str = "medium"
    ) -> Dict:
        """
        生成社交媒体帖子
        
        Args:
            keywords: 关键词，如"红烧肉"
            platform: 目标平台
            style: 内容风格（种草/教程/分享/测评/故事）
            length: 内容长度（short/medium/long）
            
        Returns:
            包含帖子内容和标签的字典
        """
        # 获取平台配置
        config = self._get_platform_config(platform)
        
        # 构建提示词
        prompt = self._build_prompt(keywords, config, style, length)
        
        # 调用AI
        response = self._call_api(prompt)
        
        # 解析结果
        result = self._parse_response(response, platform, keywords)
        
        return result
    
    def _get_platform_config(self, platform: str) -> Dict:
        """获取平台配置"""
        configs = {
            "xiaohongshu": {
                "name": "小红书",
                "style": "亲切、真实、种草感强",
                "emoji": True,
                "structure": "标题 + 正文 + 标签"
            },
            "douyin": {
                "name": "抖音",
                "style": "简洁、有趣、互动性强",
                "emoji": True,
                "structure": "钩子 + 正文 + 引导"
            },
            "instagram": {
                "name": "Instagram",
                "style": "视觉化、生活方式、英文",
                "emoji": True,
                "structure": "Caption + Hashtags"
            },
            "tiktok": {
                "name": "TikTok",
                "style": "简短、有趣、趋势感",
                "emoji": True,
                "structure": "Hook + Content + CTA"
            },
            "twitter": {
                "name": "Twitter/X",
                "style": "简洁、观点、讨论性",
                "emoji": False,
                "structure": "观点 + 标签"
            },
            "linkedin": {
                "name": "LinkedIn",
                "style": "专业、行业洞察、英文",
                "emoji": False,
                "structure": "Insight + Context + Takeaway"
            }
        }
        return configs.get(platform, configs["xiaohongshu"])
    
    def _build_prompt(self, keywords: str, config: Dict, style: str, length: str) -> str:
        """构建提示词"""
        length_guide = {
            "short": "50-100字，简短精炼",
            "medium": "100-200字，内容充实",
            "long": "200-300字，详细丰富"
        }
        
        style_guide = {
            "种草": "推荐好物，分享体验，激发购买欲望",
            "教程": "步骤清晰，干货满满，实用性强",
            "分享": "真实记录，情感共鸣，生活化",
            "测评": "客观评价，优缺点分析，专业感",
            "故事": "有情节，有情感，引人入胜"
        }
        
        prompt = f"""你是一个专业的社交媒体内容创作者。请根据以下关键词生成一篇{config['name']}平台的帖子。
关键词: {keywords}
平台: {config['name']}
风格: {style_guide.get(style, '种草')}
调性: {config['style']}
长度: {length_guide.get(length, '100-200字')}
要求:
1. 标题吸引人，有爆款潜质
2. 正文{config['style']}，符合平台调性
3. 自然融入关键词
4. 适当使用emoji增加亲和力（如果需要）
5. 结尾推荐5-10个相关标签
6. 输出格式:
【标题】
xxx
【正文】
xxx
【标签】
#xxx #xxx ...
请直接输出内容，不要其他解释。"""
        
        return prompt
    
    def _call_api(self, prompt: str) -> Dict:
        """调用智谱AI API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.8,
            "max_tokens": 800
        }
        
        try:
            response = requests.post(
                self.base_url,
                headers=headers,
                json=data,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}
    
    def _parse_response(self, response: Dict, platform: str, keywords: str) -> Dict:
        """解析响应"""
        if "error" in response:
            return {
                "success": False,
                "error": response["error"],
                "content": "",
                "title": "",
                "hashtags": []
            }
        
        try:
            content = response["choices"][0]["message"]["content"]
            
            # 解析标题、正文、标签
            title = ""
            body = ""
            hashtags = []
            
            lines = content.strip().split('\n')
            current_section = None
            
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                    
                if '【标题】' in line:
                    current_section = 'title'
                    continue
                elif '【正文】' in line:
                    current_section = 'body'
                    continue
                elif '【标签】' in line:
                    current_section = 'hashtags'
                    continue
                
                if current_section == 'title':
                    title += line + " "
                elif current_section == 'body':
                    body += line + "\n"
                elif current_section == 'hashtags':
                    # 提取标签
                    tags = re.findall(r'#(\S+)', line)
                    hashtags.extend(['#' + tag for tag in tags])
            
            return {
                "success": True,
                "title": title.strip(),
                "content": body.strip(),
                "hashtags": hashtags,
                "platform": platform,
                "keywords": keywords,
                "full_text": content
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"解析失败: {str(e)}",
                "content": "",
                "title": "",
                "hashtags": []
            }
