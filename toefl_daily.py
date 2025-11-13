"""
TOEFL Daily Corpus Recommendation System
"""

from util.toefl_corpus import generate_toefl_corpus, get_fallback_corpus
from util.construct_toefl_email import send_toefl_email, render_corpus_html
from datetime import datetime, timezone
import os
import json
from loguru import logger
import time
import random


class ToeflDaily:
    """
    托福每日语料推荐系统
    """
    
    def __init__(
        self,
        provider: str,
        model: str,
        base_url: str = None,
        api_key: str = None,
        description: str = "",
        temperature: float = 0.7,
        save_dir: str = None
    ):
        """
        初始化托福推荐系统
        
        Args:
            provider: LLM 提供商 (OpenAI/SiliconFlow/Ollama)
            model: 模型名称
            base_url: API 基础 URL
            api_key: API 密钥
            description: 学生描述
            temperature: 模型温度
            save_dir: 保存目录
        """
        self.model_name = model
        self.base_url = base_url
        self.api_key = api_key
        self.temperature = temperature
        self.description = description
        self.save_dir = save_dir
        
        self.run_datetime = datetime.now(timezone.utc)
        self.run_date = self.run_datetime.strftime("%Y-%m-%d")
        
        # 初始化模型
        provider = provider.lower()
        if provider == "ollama":
            from llm.Ollama import Ollama
            self.model = Ollama(model)
        elif provider in ["openai", "siliconflow"]:
            from llm.GPT import GPT
            self.model = GPT(model, base_url, api_key)
        else:
            raise ValueError(f"Unsupported provider: {provider}")
        
        logger.info(f"Model initialized: {model} from {provider}")
        
        # 创建缓存目录
        if save_dir:
            self.cache_dir = os.path.join(save_dir, self.run_date)
            os.makedirs(self.cache_dir, exist_ok=True)
        else:
            self.cache_dir = None
    
    def get_corpus(self) -> dict:
        """
        获取今日的托福语料推荐
        
        Returns:
            包含词汇、短语、语料等的字典
        """
        # 检查缓存
        if self.cache_dir:
            cache_path = os.path.join(self.cache_dir, "corpus.json")
            if os.path.exists(cache_path):
                try:
                    with open(cache_path, "r", encoding="utf-8") as f:
                        logger.info(f"Using cached corpus from {cache_path}")
                        return json.load(f)
                except Exception as e:
                    logger.warning(f"Failed to load cache: {e}")
        
        # 生成新的语料
        logger.info("Generating new TOEFL corpus...")
        corpus = generate_toefl_corpus(self.model, self.description, self.temperature)
        
        # 保存缓存
        if self.cache_dir:
            cache_path = os.path.join(self.cache_dir, "corpus.json")
            try:
                with open(cache_path, "w", encoding="utf-8") as f:
                    json.dump(corpus, f, ensure_ascii=False, indent=2)
                logger.info(f"Corpus saved to {cache_path}")
            except Exception as e:
                logger.error(f"Failed to save cache: {e}")
        
        return corpus
    
    def render_email(self, corpus: dict) -> str:
        """
        渲染邮件 HTML
        
        Args:
            corpus: 语料数据
            
        Returns:
            HTML 字符串
        """
        from util.construct_toefl_email import framework
        
        content = render_corpus_html(corpus)
        html = framework.replace("__CONTENT__", content)
        
        # 保存邮件到文件
        if self.cache_dir:
            email_path = os.path.join(self.cache_dir, "email.html")
            try:
                with open(email_path, "w", encoding="utf-8") as f:
                    f.write(html)
                logger.info(f"Email saved to {email_path}")
            except Exception as e:
                logger.error(f"Failed to save email: {e}")
        
        return html
    
    def send_email(
        self,
        sender: str,
        receiver: str,
        password: str,
        smtp_server: str,
        smtp_port: int,
        title: str = "TOEFL 每日语料推荐"
    ):
        """
        完整的推荐和发送流程
        
        Args:
            sender: 发件邮箱
            receiver: 收件邮箱
            password: 邮箱密码
            smtp_server: SMTP 服务器
            smtp_port: SMTP 端口
            title: 邮件标题前缀
        """
        try:
            # 获取语料
            logger.info("Step 1: Getting corpus...")
            corpus = self.get_corpus()
            
            # 渲染邮件
            logger.info("Step 2: Rendering email...")
            html = self.render_email(corpus)
            
            # 发送邮件
            logger.info("Step 3: Sending email...")
            send_toefl_email(
                sender=sender,
                receiver=receiver,
                password=password,
                smtp_server=smtp_server,
                smtp_port=smtp_port,
                corpus_data=corpus,
                title=title
            )
            
            logger.info("✅ TOEFL recommendation sent successfully!")
            
        except Exception as e:
            logger.error(f"❌ Failed to send recommendation: {e}")
            raise


if __name__ == "__main__":
    # 测试用
    import os
    
    description = """
    我是一个托福考生，目标是在托福考试中取得高分。
    我需要学习和掌握以下方面的内容：
    1. 托福高频词汇（特别是学术词汇）
    2. 托福高分语料库（包含高分范文、表达方式、论点示例）
    3. 不同话题的相关表达（社会、科学、历史、教育等）
    4. 写作和口语中的高分句型和表达
    """
    
    # 这里需要配置你的 LLM 信息
    toefl_daily = ToeflDaily(
        provider="ollama",
        model="deepseek-r1:7b",
        description=description,
        save_dir="./toefl_history"
    )
    
    corpus = toefl_daily.get_corpus()
    print(json.dumps(corpus, ensure_ascii=False, indent=2))
