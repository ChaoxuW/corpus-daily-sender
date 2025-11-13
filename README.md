# 🎯 TOEFL 每日语料推荐助手
因为最近要考托福，苦于每天语料的搜集，于是copy加ai写了一个每日语料邮件推送项目

一个基于 AI 的托福备考辅助工具，每天通过邮件为你推荐**高频词汇**、**高分语料**和**学习建议**。

## ✨ 项目特色

- 📚 **智能推荐** - 基于 LLM 的个性化语料推荐
- 📧 **邮件推送** - 每天定时接收推荐（支持 crontab）
- 🎨 **精美界面** - 排版优雅的 HTML 邮件格式
- 🤖 **多模型支持** - 支持 GPT-4o / DeepSeek / 本地 Ollama
- 💰 **成本优化** - 支持本地模型，完全免费
- 🎓 **全面覆盖** - 词汇、短语、语料、学习建议一应俱全

## 📋 功能说明

### 每日推荐内容

```
📚 高频词汇
   ├─ 单词解析（音标、中文意思）
   ├─ 例句演示
   └─ 托福使用提示

🔤 短语搭配
   ├─ 短语含义
   ├─ 实际例句
   └─ 高分使用建议

✨ 高分语料
   ├─ 适用类型（写作/口语/通用）
   ├─ 完整语料内容
   └─ 使用价值解释

📌 今日学习建议
   └─ 针对性的学习重点
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

或使用 uv：

```bash
uv sync
```

### 2. 配置学习目标

编辑 `description.txt`，描述你的托福学习需求：

```txt
我是一个托福考生，目标是在托福考试中取得高分。
我需要学习和掌握以下方面的内容：
1. 托福高频词汇（特别是学术词汇）
2. 托福高分语料库（包含高分范文、表达方式、论点示例）
3. 不同话题的相关表达（社会、科学、历史、教育等）
4. 写作和口语中的高分句型和表达

请根据这些需求，每天为我推荐一些有用的词汇、短语和语料。
```

### 3. 获取 API 密钥（可选）

根据你选择的 LLM 提供商获取 API 密钥：

**选项 A: OpenAI（GPT-4o）**
- 访问 [OpenAI 官网](https://openai.com/)
- 获取 API Key

**选项 B: SiliconFlow（DeepSeek）**
- 访问 [SiliconFlow](https://siliconflow.cn/zh-cn/)
- 获取 API Key
- 免费额度充足，推荐使用

**选项 C: Ollama（完全免费）**
- 下载 [Ollama](https://ollama.com/)
- 运行 `ollama pull deepseek-r1:7b`
- 启动 `ollama serve`
- **推荐方案**：无需 API Key，完全本地运行

### 4. 配置邮箱服务

获取邮箱的 SMTP 授权码（以 QQ 邮箱为例）：

1. 登录 QQ 邮箱
2. 进入 **设置 > 账户**
3. 找到 **POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV 服务**
4. 开启 **POP3/SMTP 服务**
5. 授权生成的密码就是 `sender_password`

常用 SMTP 配置：
- **QQ 邮箱**: `smtp.qq.com:465`
- **Gmail**: `smtp.gmail.com:587` (需要应用密码)
- **163 邮箱**: `smtp.163.com:465`

### 5. 运行推荐

#### 方案 A: 使用 Ollama（推荐，完全免费）

```bash
# 确保 Ollama 正在运行
bash toefl_ollama.sh
```

#### 方案 B: 使用 SiliconFlow（DeepSeek）

```bash
bash toefl_silicon_flow.sh
```

#### 方案 C: 使用 OpenAI（GPT-4o）

```bash
bash toefl_gpt.sh
```

#### 方案 D: 手动运行（自定义参数）

```bash
python main_toefl.py \
    --provider Ollama \
    --model deepseek-r1:7b \
    --smtp_server smtp.qq.com \
    --smtp_port 465 \
    --sender your-email@qq.com \
    --receiver recipient@gmail.com \
    --sender_password your-email-password \
    --temperature 0.7 \
    --title "TOEFL 每日语料推荐" \
    --save
```

## 📧 邮件示例

邮件包含以下内容：

```
┌────────────────────────────────────────┐
│   🎯 TOEFL 每日语料推荐               │
│   助力你的托福之旅                     │
├────────────────────────────────────────┤
│                                        │
│ 📚 今日话题: Academic Writing         │
│                                        │
│ 📖 高频词汇                           │
│   • inevitable (不可避免的)           │
│   • proliferation (增殖、激增)        │
│   ...                                  │
│                                        │
│ 🔤 短语搭配                           │
│   • in light of (鉴于)               │
│   • be conducive to (有利于)         │
│   ...                                  │
│                                        │
│ ✨ 高分语料                           │
│   [高分例句和表达范例]                 │
│                                        │
│ 📌 今日学习建议                       │
│   [针对性的学习重点]                   │
│                                        │
└────────────────────────────────────────┘
```

## ⏰ 定时运行（每日自动推荐）

### Linux/Mac 使用 crontab

```bash
crontab -e
```

添加以下行，每天上午 8 点运行：

```cron
0 8 * * * path/to/toefl-daily && bash toefl_ollama.sh >> toefl.log 2>&1
```

### 常用 crontab 时间配置

```cron
# 每天 8 点
0 8 * * * command

# 每天 9 点 30 分
30 9 * * * command

# 工作日每天 7 点
0 7 * * 1-5 command

# 每小时
0 * * * * command

# 每周一 8 点
0 8 * * 1 command
```

## 📁 项目结构

```
toefl-daily/
├── main_toefl.py              # 主入口
├── toefl_daily.py             # 核心推荐类
├── description.txt            # 学习目标描述
├── pyproject.toml             # 项目配置
├── requirements.txt           # 依赖列表
│
├── toefl_ollama.sh            # Ollama 运行脚本
├── toefl_gpt.sh               # GPT 运行脚本
└── toefl_silicon_flow.sh      # SiliconFlow 运行脚本
│
├── llm/                       # LLM 模块
│   ├── __init__.py
│   ├── GPT.py                # OpenAI/SiliconFlow 适配
│   └── Ollama.py             # Ollama 适配
│
├── util/                      # 工具模块
│   ├── __init__.py
│   ├── toefl_corpus.py       # 语料生成
│   └── construct_toefl_email.py  # 邮件构建和发送
│
└── toefl_history/            # 推荐历史（自动生成）
    └── YYYY-MM-DD/
        ├── corpus.json       # 语料缓存
        └── email.html        # 邮件备份
```

## 🔧 配置参数详解

### 必要参数

| 参数 | 说明 | 例子 |
|------|------|------|
| `--provider` | LLM 提供商 | `Ollama`, `OpenAI`, `SiliconFlow` |
| `--model` | 模型名称 | `deepseek-r1:7b`, `gpt-4o` |
| `--sender` | 发件邮箱 | `your-email@qq.com` |
| `--receiver` | 收件邮箱 | `recipient@gmail.com` |
| `--sender_password` | 邮箱密码 | SMTP 授权码 |
| `--smtp_server` | SMTP 服务器 | `smtp.qq.com` |
| `--smtp_port` | SMTP 端口 | `465` |

### 可选参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--base_url` | API 基础 URL | 无 |
| `--api_key` | API 密钥 | 无 |
| `--temperature` | 模型温度 | `0.7` |
| `--title` | 邮件标题 | `TOEFL 每日语料推荐` |
| `--description` | 描述文件路径 | `description.txt` |
| `--save` | 是否保存本地 | 否 |
| `--save_dir` | 保存目录 | `./toefl_history` |

## 💡 使用建议

### 最佳实践

1. **使用 Ollama 节省成本** - 本地运行，完全免费
2. **定制 description.txt** - 更精准的个性化推荐
3. **调整 temperature** - 较低值(0.3-0.5)生成更稳定的内容
4. **使用 crontab 自动运行** - 每天定时接收推荐
5. **定期查看历史记录** - `toefl_history/` 中保存的内容

## 🐛 常见问题

### Q: 如何选择 LLM 提供商？

**A:** 推荐顺序：
1. **Ollama**（完全免费，无需 API Key）
2. **SiliconFlow**（DeepSeek，价格便宜）
3. **OpenAI**（质量最好，但成本较高）

### Q: 邮件无法发送？

**A:** 检查以下几点：
- SMTP 地址和端口是否正确
- 是否使用了正确的授权码（不是邮箱密码）
- 邮箱是否已开启 SMTP 服务
- 防火墙是否阻止了 SMTP 连接

### Q: 如何让语料更符合我的需求？

**A:** 编辑 `description.txt`，提供更详细的学习目标和兴趣方向

### Q: 能否修改推荐内容的格式？

**A:** 可以编辑 `util/construct_toefl_email.py` 中的 HTML 样式

## 📚 相关资源

- [Ollama 官网](https://ollama.com/) - 本地 LLM 运行工具
- [SiliconFlow](https://siliconflow.cn/) - DeepSeek API 提供商
- [OpenAI API](https://openai.com/api/) - GPT 模型 API
- [TOEFL 官网](https://www.ets.org/toefl) - 官方考试信息
## 🤝 致谢

- 灵感来自 [customize-arxiv-daily](https://github.com/JoeLeelyf/customize-arxiv-daily)
- 感谢所有开源 LLM 的贡献者

---

祝你托福考试顺利！🚀
