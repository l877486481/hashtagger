"""
AI标签生成器
基于智谱AI API，根据内容生成社交媒体标签
"""
from typing import Dict, List
import requests
class HashTagger:
    """AI标签生成器"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
        self.model = "glm-4-flash"
        
    def generate_hashtags(
        self,
        content: str,
        platform: str = "xiaohongshu",
        count: int = 15
    ) -> Dict:
        """
        生成社交媒体标签
        
        Args:
            content: 帖子内容
            platform: 目标平台
            count: 标签数量
            
        Returns:
            包含标签列表和元数据的字典
        """
        # 获取平台配置
        config = self._get_platform_config(platform)
        
        # 构建提示词
        prompt = self._build_prompt(content, config, count)
        
        # 调用AI
        response = self._call_api(prompt)
        
        # 解析结果
        result = self._parse_response(response, platform, count)
        
        return result
    
    def _get_platform_config(self, platform: str) -> Dict:
        """获取平台配置"""
        configs = {
            "xiaohongshu": {
                "name": "小红书",
                "max_tags": 15,
                "style": "生活化、种草感、emoji丰富",
                "format": "#标签"
            },
            "douyin": {
                "name": "抖音",
                "max_tags": 5,
                "style": "热门、挑战、话题感",
                "format": "#标签"
            },
            "instagram": {
                "name": "Instagram",
                "max_tags": 30,
                "style": "英文、国际化、生活方式",
                "format": "#hashtag"
            },
            "tiktok": {
                "name": "TikTok",
                "max_tags": 5,
                "style": "英文、热门、挑战",
                "format": "#hashtag"
            },
            "twitter": {
                "name": "Twitter/X",
                "max_tags": 3,
                "style": "简洁、话题性、讨论",
                "format": "#hashtag"
            },
            "linkedin": {
                "name": "LinkedIn",
                "max_tags": 5,
                "style": "专业、行业、职业",
                "format": "#hashtag"
            }
        }
        return configs.get(platform, configs["xiaohongshu"])
    
    def _build_prompt(self, content: str, config: Dict, count: int) -> str:
        """构建提示词"""
        prompt = f"""你是一个专业的社交媒体标签生成专家。请根据以下内容生成{count}个适合{config['name']}平台的标签。
内容:
{content}
平台: {config['name']}
标签风格: {config['style']}
标签格式: {config['format']}
数量: {min(count, config['max_tags'])}个
要求:
1. 标签要与内容高度相关
2. 符合{config['name']}平台的使用习惯
3. 包含热门标签和精准标签的组合
4. 按相关性排序，最相关的在前
5. 只输出标签，用空格分隔，不要其他解释
请直接输出标签:"""
        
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
            "temperature": 0.7,
            "max_tokens": 500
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
    
    def _parse_response(self, response: Dict, platform: str, count: int) -> Dict:
        """解析响应"""
        if "error" in response:
            return {
                "success": False,
                "error": response["error"],
                "hashtags": []
            }
        
        try:
            content = response["choices"][0]["message"]["content"]
            
            # 提取标签
            import re
            hashtags = re.findall(r'#\S+', content)
            
            # 去重并限制数量
            hashtags = list(dict.fromkeys(hashtags))[:count]
            
            return {
                "success": True,
                "hashtags": hashtags,
                "platform": platform,
                "count": len(hashtags),
                "raw_response": content
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"解析失败: {str(e)}",
                "hashtags": []
            }
