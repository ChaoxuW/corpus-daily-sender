#!/bin/bash

# TOEFL Daily Corpus Recommendation using SiliconFlow (DeepSeek)
# 请先设置以下环境变量或直接修改参数

python main_toefl.py \
    --provider SiliconFlow \
    --model deepseek-ai/DeepSeek-V3 \
    --base_url ‘你的url’ --api_key ‘你的apikey’ \
    --smtp_server smtp.qq.com --smtp_port 465 \
    --sender ‘你的qq邮箱’ --receiver ‘你的接收邮箱’ \
    --sender_password ‘qqsmtp的授权码’ \
    --temperature 0.7 \
    --title "TOEFL 每日语料推荐" \
    --save
