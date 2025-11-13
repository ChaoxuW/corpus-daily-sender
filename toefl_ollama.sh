#!/bin/bash

# TOEFL Daily Corpus Recommendation using Ollama (Local)
# 确保你已经启动了 Ollama 服务，例如: ollama serve

python main_toefl.py \
    --provider Ollama \
    --model deepseek-r1:7b \
    --base_url ‘你的url’ --api_key ‘你的apikey’ \
    --smtp_server smtp.qq.com --smtp_port 465 \
    --sender ‘你的qq邮箱’ --receiver ‘你的接收邮箱’ \
    --sender_password ‘qqsmtp的授权码’ \
    --temperature 0.7 \
    --title "TOEFL 每日语料推荐" \
    --save
