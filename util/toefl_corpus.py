"""
Generate TOEFL vocabulary and corpus recommendations using LLM
"""

import json
from loguru import logger
from typing import List, Dict


def generate_toefl_corpus(llm, description: str, temperature: float = 0.7) -> Dict:
    """
    使用 LLM 生成托福高频词汇和语料推荐
    
    Args:
        llm: LLM 模型实例
        description: 学生的托福学习描述
        temperature: 模型温度参数
        
    Returns:
        包含词汇、语料、表达等的字典
    """
    
    prompt = f"""
你是一位经验丰富的托福教师，擅长为学生推荐高频词汇和高分语料。

学生信息：
{description}

请为这位学生生成一份每日托福学习材料，包括：

1. 高频词汇（5-8个）：选择托福考试中常见的学术词汇
2. 短语搭配（3-5个）：常用于托福写作和口语的搭配
3. 高分语料示例（2-3个）：可用于托福写作和口语的高分表达或论点
4. 今日重点话题（1个）：选择一个托福常见话题

请严格按照以下 JSON 格式返回，无需任何额外解释：
{{
    "daily_topic": "今日话题",
    "vocabulary": [
        {{
            "word": "单词",
            "pronunciation": "音标",
            "meaning": "中文意思",
            "example_sentence": "例句",
            "usage_tip": "使用提示（如何在托福中使用）"
        }}
    ],
    "phrases": [
        {{
            "phrase": "短语",
            "meaning": "中文意思",
            "example": "例句",
            "score_tip": "高分使用建议"
        }}
    ],
    "corpus": [
        {{
            "type": "writing/speaking/both",
            "content": "语料内容",
            "topic": "适用话题",
            "explanation": "为什么这是高分语料"
        }}
    ],
    "learning_tip": "今日学习建议"
}}

直接返回上述 JSON 格式，无需任何代码块或额外解释。
"""
    
    try:
        response = llm.inference(prompt, temperature=temperature)
        response = response.strip()
        
        # 清理可能的代码块标记
        if response.startswith("```"):
            response = response[3:]
            if response.startswith("json"):
                response = response[4:]
            if response.endswith("```"):
                response = response[:-3]
        
        response = response.strip()
        corpus_data = json.loads(response)
        
        logger.info("Successfully generated TOEFL corpus")
        return corpus_data
        
    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse JSON response: {e}")
        logger.error(f"Raw response: {response}")
        return get_fallback_corpus()
    except Exception as e:
        logger.error(f"Failed to generate TOEFL corpus: {e}")
        return get_fallback_corpus()


def get_fallback_corpus() -> Dict:
    """
    当 LLM 调用失败时的备用语料
    """
    return {
        "daily_topic": "Academic Writing",
        "vocabulary": [
            {
                "word": "inevitable",
                "pronunciation": "/ɪˈnevɪtəbl/",
                "meaning": "不可避免的",
                "example_sentence": "Climate change is inevitable without immediate action.",
                "usage_tip": "常用于学术写作中表示必然结果"
            }
        ],
        "phrases": [
            {
                "phrase": "in light of",
                "meaning": "鉴于、根据",
                "example": "In light of recent research, we must reconsider our approach.",
                "score_tip": "正式的学术短语，适合托福写作"
            }
        ],
        "corpus": [
            {
                "type": "writing",
                "content": "The proliferation of digital technology has profoundly transformed the way we communicate and share information.",
                "topic": "Technology",
                "explanation": "使用了 proliferation（增殖）和 profoundly（深刻地）等高级词汇"
            }
        ],
        "learning_tip": "今天重点学习学术写作中的因果关系表达"
    }


if __name__ == "__main__":
    # 测试用
    from llm.GPT import GPT
    
    llm = GPT("deepseek-ai/DeepSeek-V3", "https://api.siliconflow.cn/v1", "your-api-key")
    description = "I am a TOEFL test taker aiming for a score above 100."
    corpus = generate_toefl_corpus(llm, description)
    print(json.dumps(corpus, ensure_ascii=False, indent=2))
