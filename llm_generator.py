"""
游戏攻略知识库 - LLM生成模块
负责：调用MiMo API生成回答
"""
import httpx
import json

from config import MIMO_BASE_URL, MIMO_API_KEY, MIMO_MODEL


class LLMGenerator:
    """LLM生成器"""
    
    def __init__(self):
        self.base_url = MIMO_BASE_URL
        self.api_key = MIMO_API_KEY
        self.model = MIMO_MODEL
    
    def generate(self, query: str, context: str, chat_history: list[dict] = None) -> str:
        """
        根据检索到的上下文生成回答
        
        Args:
            query: 用户问题
            context: 检索到的相关文档内容
            chat_history: 对话历史（可选）
        
        Returns:
            生成的回答文本
        """
        # 构建系统提示词
        system_prompt = """你是一个游戏攻略助手，专门帮助玩家解答游戏相关问题。

你的回答规则：
1. 只基于提供的攻略资料回答问题，不要编造信息
2. 如果攻略资料中没有相关信息，明确告诉用户"根据现有攻略资料，我没有找到相关信息"
3. 回答要简洁明了，适合游戏玩家阅读
4. 可以适当使用表情符号让回答更生动
5. 如果引用了攻略内容，说明来源"""
        
        # 构建用户消息（包含检索到的上下文）
        user_message = f"""请基于以下攻略资料回答问题。

【攻略资料】
{context}

【用户问题】
{query}"""
        
        # 构建消息列表
        messages = [{"role": "system", "content": system_prompt}]
        
        # 添加对话历史
        if chat_history:
            messages.extend(chat_history)
        
        # 添加当前问题
        messages.append({"role": "user", "content": user_message})
        
        # 调用MiMo API
        try:
            response = httpx.post(
                f"{self.base_url}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": self.model,
                    "messages": messages,
                    "max_tokens": 1000,
                    "temperature": 0.7
                },
                timeout=60
            )
            response.raise_for_status()
            
            result = response.json()
            return result["choices"][0]["message"]["content"]
            
        except httpx.HTTPStatusError as e:
            print(f"MiMo API HTTP错误: {e.response.status_code} - {e.response.text}")
            return "抱歉，AI服务出现错误，请稍后再试。"
        except Exception as e:
            print(f"MiMo API调用失败: {str(e)}")
            return "抱歉，AI服务暂时不可用，请稍后再试。"
    
    def generate_with_sources(self, query: str, search_results: list[dict]) -> tuple[str, list[str]]:
        """
        生成回答并附带来源引用
        
        Args:
            query: 用户问题
            search_results: 向量检索结果
        
        Returns:
            (回答文本, 来源列表)
        """
        if not search_results:
            return "抱歉，没有找到相关的攻略资料。", []
        
        # 构建上下文，附带来源标记
        context_parts = []
        sources = []
        for i, result in enumerate(search_results, 1):
            source = result.get("source", "未知来源")
            content = result.get("content", "")
            score = result.get("score", 0)
            
            context_parts.append(f"[资料{i}] (来源: {source}, 相关度: {score:.2f})\n{content}")
            if source not in sources:
                sources.append(source)
        
        context = "\n\n".join(context_parts)
        
        # 生成回答
        answer = self.generate(query, context)
        
        return answer, sources
