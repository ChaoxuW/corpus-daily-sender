"""
Construct and send TOEFL corpus recommendation emails

Reorganized to follow the structure of construct_email.py: small helpers,
clear send logic with timeout/timings, and safer STARTTLS->SSL fallback.
"""

from email.header import Header
from email.mime.text import MIMEText
from email.utils import parseaddr, formataddr
import smtplib
from datetime import datetime, timezone
from loguru import logger
from typing import Dict, List
import time as _time

# HTML 邮件框架
framework = """
<!DOCTYPE HTML>
<html>
<head>
  <meta charset="UTF-8">
  <style>
    body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; background-color: #f5f5f5; margin: 0; padding: 20px; }
    .container { max-width: 800px; margin: 0 auto; background-color: white; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); overflow: hidden; }
    .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; text-align: center; }
    .header h1 { margin: 0; font-size: 28px; font-weight: bold; }
    .content { padding: 30px; }
    .footer { background-color: #f5f5f5; border-top: 1px solid #eee; padding: 20px; text-align: center; font-size: 12px; color: #999; }
  </style>
</head>
<body>
<div class="container">
  <div class="header">
    <h1>🎯 TOEFL 每日语料推荐</h1>
    <p>助力你的托福之旅</p>
  </div>
  <div class="content">
    __CONTENT__
  </div>
  <div class="footer">
    <p>这是你的个性化托福学习助手发送的推荐</p>
  </div>
</div>
</body>
</html>
"""


def render_corpus_html(corpus_data: Dict) -> str:
    """Render TOEFL corpus data into HTML content."""
    html_parts: List[str] = []

    daily_topic = corpus_data.get("daily_topic", "TOEFL Learning")
    html_parts.append(f"<div class=\"topic-box\"><strong>📚 今日话题：</strong> {daily_topic}</div>")

    # 高频词汇
    html_parts.append('<div class="section"><div class="section-title">📖 高频词汇</div>')
    vocabulary = corpus_data.get("vocabulary", [])
    for vocab in vocabulary:
        word = vocab.get("word", "")
        pronunciation = vocab.get("pronunciation", "")
        meaning = vocab.get("meaning", "")
        example = vocab.get("example_sentence", "")
        tip = vocab.get("usage_tip", "")
        html_parts.append(
            f"<div class=\"vocab-item\">"
            f"<div class=\"vocab-word\">{word}</div>"
            f"<div class=\"vocab-pronunciation\">{pronunciation}</div>"
            f"<div class=\"vocab-meaning\"><strong>意思：</strong> {meaning}</div>"
            f"<div class=\"vocab-example\"><strong>例句：</strong> {example}</div>"
            f"<div class=\"vocab-tip\">💡 {tip}</div>"
            f"</div>"
        )
    html_parts.append('</div>')

    # 短语搭配
    html_parts.append('<div class="section"><div class="section-title">🔤 短语搭配</div>')
    phrases = corpus_data.get("phrases", [])
    for phrase in phrases:
        phrase_text = phrase.get("phrase", "")
        meaning = phrase.get("meaning", "")
        example = phrase.get("example", "")
        score_tip = phrase.get("score_tip", "")
        html_parts.append(
            f"<div class=\"phrase-item\">"
            f"<div class=\"phrase-text\">{phrase_text}</div>"
            f"<div><strong>意思：</strong> {meaning}</div>"
            f"<div style=\"margin: 8px 0;\"><strong>例句：</strong> <em>{example}</em></div>"
            f"<div style=\"color: #ff9800; font-size: 13px;\">⭐ {score_tip}</div>"
            f"</div>"
        )
    html_parts.append('</div>')

    # 高分语料
    html_parts.append('<div class="section"><div class="section-title">✨ 高分语料</div>')
    corpus = corpus_data.get("corpus", [])
    for item in corpus:
        corpus_type = item.get("type", "both")
        content = item.get("content", "")
        topic = item.get("topic", "")
        explanation = item.get("explanation", "")
        type_label = {"writing": "写作", "speaking": "口语", "both": "通用"}.get(corpus_type, corpus_type)
        html_parts.append(
            f"<div class=\"corpus-item\">"
            f"<div><span class=\"corpus-type\">{type_label}</span></div>"
            f"<div><strong>话题：</strong> {topic}</div>"
            f"<div class=\"corpus-content\">{content}</div>"
            f"<div style=\"color: #0277bd; font-size: 13px;\">📝 {explanation}</div>"
            f"</div>"
        )
    html_parts.append('</div>')

    learning_tip = corpus_data.get("learning_tip", "")
    if learning_tip:
        html_parts.append(f"<div class=\"learning-tip\"><strong>📌 今日学习建议：</strong><br>{learning_tip}</div>")

    # basic wrapper styles (inline minimal)
    styles = """
    <style>
    .topic-box { background-color: #f0f4ff; border-left: 4px solid #667eea; padding: 12px; margin-bottom: 12px; }
    .vocab-item { background-color: #fafafa; border: 1px solid #eee; padding: 12px; margin-bottom: 10px; }
    .phrase-item { background-color: #fff9f0; padding: 12px; margin-bottom: 10px; }
    .corpus-item { background-color: #f0f9ff; padding: 12px; margin-bottom: 10px; }
    </style>
    """

    return styles + "\n" + "\n".join(html_parts)


def _format_addr(s: str) -> str:
    name, addr = parseaddr(s)
    return formataddr((Header(name, "utf-8").encode(), addr))


def _make_message(sender: str, receivers: List[str], html: str, title: str) -> MIMEText:
    msg = MIMEText(html, "html", "utf-8")
    msg["From"] = _format_addr(f"TOEFL 助手 <%s>" % sender)
    msg["To"] = ",".join([_format_addr(f"You <%s>" % r) for r in receivers])
    today = datetime.now(timezone.utc).strftime("%Y/%m/%d")
    msg["Subject"] = Header(f"{title} {today}", "utf-8").encode()
    return msg


def send_toefl_email(
    sender: str,
    receiver: str,
    password: str,
    smtp_server: str,
    smtp_port: int,
    corpus_data: Dict,
    title: str = "TOEFL 每日语料推荐",
    timeout: int = 10,
):
    """Send the TOEFL email. Handles multiple receivers (comma-separated).

    This function uses a timeout for socket operations, attempts STARTTLS on
    non-465 ports and falls back to SSL if STARTTLS fails. It logs timing for
    connect/tls/login/send to help diagnose slowness.
    """
    receivers = [addr.strip() for addr in receiver.split(",") if addr.strip()]
    if not receivers:
        raise ValueError("No receiver address provided")

    content = render_corpus_html(corpus_data)
    html = framework.replace("__CONTENT__", content)
    msg = _make_message(sender, receivers, html, title)

    connect_start = _time.perf_counter()
    server = None
    try:
        if smtp_port == 465:
            server = smtplib.SMTP_SSL(smtp_server, smtp_port, timeout=timeout)
            tls_time = 0.0
        else:
            server = smtplib.SMTP(smtp_server, smtp_port, timeout=timeout)
            try:
                server.ehlo()
                tls_start = _time.perf_counter()
                server.starttls()
                server.ehlo()
                tls_time = _time.perf_counter() - tls_start
            except Exception as e:
                tls_time = _time.perf_counter() - tls_start
                logger.warning(f"STARTTLS failed: {e} (elapsed={tls_time:.2f}s); falling back to SSL")
                try:
                    server.quit()
                except Exception:
                    pass
                server = smtplib.SMTP_SSL(smtp_server, smtp_port, timeout=timeout)

        connect_time = _time.perf_counter() - connect_start

        login_start = _time.perf_counter()
        server.login(sender, password)
        login_time = _time.perf_counter() - login_start

        send_start = _time.perf_counter()
        server.sendmail(sender, receivers, msg.as_string())
        send_time = _time.perf_counter() - send_start

        try:
            server.quit()
        except Exception:
            pass

        logger.info(
            f"Email sent successfully to {receivers} (connect={connect_time:.2f}s tls={tls_time:.2f}s login={login_time:.2f}s send={send_time:.2f}s)"
        )
    except Exception as e:
        try:
            if server:
                server.quit()
        except Exception:
            pass
        logger.error(f"Failed to send email: {e}")
        raise


if __name__ == "__main__":
    # 简单测试渲染（不发送）
    test_corpus = {
        "daily_topic": "Academic Writing",
        "vocabulary": [
            {
                "word": "inevitable",
                "pronunciation": "/ɪˈnevɪtəbl/",
                "meaning": "不可避免的",
                "example_sentence": "Climate change is inevitable without immediate action.",
                "usage_tip": "常用于学术写作中表示必然结果",
            }
        ],
        "phrases": [
            {
                "phrase": "in light of",
                "meaning": "鉴于、根据",
                "example": "In light of recent research, we must reconsider our approach.",
                "score_tip": "正式的学术短语，适合托福写作",
            }
        ],
        "corpus": [
            {
                "type": "writing",
                "content": "The proliferation of digital technology has profoundly transformed the way we communicate.",
                "topic": "Technology",
                "explanation": "使用了 proliferation 和 profoundly 等高级词汇",
            }
        ],
        "learning_tip": "今天重点学习学术写作中的因果关系表达",
    }

    html = render_corpus_html(test_corpus)
    final = framework.replace("__CONTENT__", html)
    print(final)
