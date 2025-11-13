"""
TOEFL Daily Corpus Recommendation - Main Entry Point
"""

from toefl_daily import ToeflDaily
import argparse
import os
from loguru import logger


def main():
    parser = argparse.ArgumentParser(description="TOEFL Daily Corpus Recommendation")
    
    # 必要参数
    parser.add_argument(
        "--provider",
        type=str,
        required=True,
        help="LLM provider (OpenAI/SiliconFlow/Ollama)"
    )
    parser.add_argument(
        "--model",
        type=str,
        required=True,
        help="Model name"
    )
    
    # LLM 配置
    parser.add_argument(
        "--base_url",
        type=str,
        default=None,
        help="API base URL (required for OpenAI/SiliconFlow)"
    )
    parser.add_argument(
        "--api_key",
        type=str,
        default=None,
        help="API key (required for OpenAI/SiliconFlow)"
    )
    
    # 邮件配置
    parser.add_argument(
        "--smtp_server",
        type=str,
        required=True,
        help="SMTP server address"
    )
    parser.add_argument(
        "--smtp_port",
        type=int,
        required=True,
        help="SMTP port"
    )
    parser.add_argument(
        "--sender",
        type=str,
        required=True,
        help="Sender email address"
    )
    parser.add_argument(
        "--receiver",
        type=str,
        required=True,
        help="Receiver email address (comma-separated for multiple)"
    )
    parser.add_argument(
        "--sender_password",
        type=str,
        required=True,
        help="Sender email password/authorization code"
    )
    
    # 其他配置
    parser.add_argument(
        "--description",
        type=str,
        default="description.txt",
        help="Path to file describing TOEFL learning goals"
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.7,
        help="Model temperature"
    )
    parser.add_argument(
        "--title",
        type=str,
        default="TOEFL 每日语料推荐",
        help="Email title prefix"
    )
    parser.add_argument(
        "--save",
        action="store_true",
        help="Save recommendation to local files"
    )
    parser.add_argument(
        "--save_dir",
        type=str,
        default="./toefl_history",
        help="Directory to save recommendations"
    )
    
    args = parser.parse_args()
    
    # 验证必要参数
    if args.provider.lower() != "ollama":
        if not args.base_url:
            parser.error("--base_url is required for OpenAI/SiliconFlow")
        if not args.api_key:
            parser.error("--api_key is required for OpenAI/SiliconFlow")
    
    # 读取学生描述
    if not os.path.exists(args.description):
        parser.error(f"Description file not found: {args.description}")
    
    with open(args.description, "r", encoding="utf-8") as f:
        description = f.read()
    
    # 测试 LLM 连接
    logger.info("Testing LLM connection...")
    try:
        if args.provider.lower() == "ollama":
            from llm.Ollama import Ollama
            model = Ollama(args.model)
        else:
            from llm.GPT import GPT
            model = GPT(args.model, args.base_url, args.api_key)
        
        model.inference("你好，请用一个词描述'学习'这个概念。")
        logger.info("✅ LLM connection test passed!")
    except Exception as e:
        logger.error(f"❌ LLM connection test failed: {e}")
        return
    
    # 初始化保存目录
    save_dir = args.save_dir if args.save else None
    if save_dir:
        os.makedirs(save_dir, exist_ok=True)
    
    # 创建推荐系统
    toefl_daily = ToeflDaily(
        provider=args.provider,
        model=args.model,
        base_url=args.base_url,
        api_key=args.api_key,
        description=description,
        temperature=args.temperature,
        save_dir=save_dir
    )
    
    # 发送推荐邮件
    try:
        toefl_daily.send_email(
            sender=args.sender,
            receiver=args.receiver,
            password=args.sender_password,
            smtp_server=args.smtp_server,
            smtp_port=args.smtp_port,
            title=args.title
        )
    except Exception as e:
        logger.error(f"Failed to send email: {e}")
        raise


if __name__ == "__main__":
    main()
