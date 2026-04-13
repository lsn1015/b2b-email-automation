# B2B Email Automation

外贸开发信自动化工具 / B2B Cold Email Automation

---

解决跨境贸易中外贸开发信效率低的问题 / Solves low efficiency in B2B cold email outreach for cross-border trade

外贸开发信是拓客的重要渠道，但却是最耗时的工作之一 / Cold emails are crucial for business development, yet they're incredibly time-consuming

我们深知外贸人的痛点：每天花大量时间在邮件撰写、重复发送、筛选客户上，真正能用于电话沟通、线下拜访和业务学习的时间少之又少 / We understand the pain points: hours spent on writing, sending, and filtering emails instead of focusing on calls, visits, and business growth

核心价值 / Core Value

1. **定制化而非模板化** / Personalization over Templates - 基于 LLM 生成真正个性化的开发信，每一封都像是专门为收件人写的 / Generate truly personalized emails with LLM, as if written specifically for each recipient
2. **批量自动化** / Batch Automation - 从 Excel/CSV 读取联系人，自动生成并发送，把时间从重复劳动中解放出来 / Read from Excel/CSV, auto-generate and send, freeing time from repetitive tasks
3. **专注核心竞争力** / Focus on Core Competence - 把时间留给真正重要的事：电话沟通、线下拜访、行业学习 / Leave time for what matters: calls, visits, and industry learning

功能 / Features

- 从 Excel/CSV 读取联系人数据 / Read contact data from Excel/CSV
- 使用 LLM 自动生成个性化邮件 / Auto-generate personalized emails using LLM
- 通过 SMTP 自动发送邮件 / Send emails automatically via SMTP
- 支持防封延迟发送 / Anti-blocking delay support

目录结构 / Project Structure

```
b2b-email-automation/
├── config/                 # 配置层 / Config layer
│   ├── __init__.py
│   └── settings.py         # Pydantic 配置模型 / Pydantic config
├── data/
│   ├── templates/          # 邮件模板 / Email templates
│   │   └── cold_email.txt
│   └── contacts/           # 联系人数据 / Contact data
├── processors/             # 数据处理器 / Data processor
│   ├── __init__.py
│   └── contact_parser.py   # 解析 Excel/CSV / Parse Excel/CSV
├── services/               # 服务层 / Service layer
│   ├── __init__.py
│   ├── email_generator.py  # LLM 生成邮件 / LLM email generation
│   └── email_sender.py     # SMTP 发送 / SMTP sending
├── main.py                # 主入口 / Entry point
├── requirements.txt
└── .env.example           # 环境变量示例 / Environment example
```

安装 / Installation

```bash
pip install -r requirements.txt
```

配置 / Configuration

复制 `.env.example` 为 `.env` 并填入配置 / Copy `.env.example` to `.env` and fill in:

```env
# LLM 配置 / LLM Config
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=https://api.minimaxi.com/v1
OPENAI_MODEL=MiniMax-M2.7

# 邮件发送配置 / Email Config
SMTP_HOST=smtp.exmail.qq.com
SMTP_PORT=587
EMAIL_FROM=your_email@example.com
EMAIL_PASSWORD=your_email_password
```

准备联系人数据 / Prepare Contact Data

在 `data/contacts/` 目录下放置 Excel 或 CSV 文件，包含 `name` 和 `email` 列 / Place Excel or CSV files in `data/contacts/` with `name` and `email` columns

运行 / Run

```bash
python main.py
```

行业背景 / Industry Background

- 数据中心解决方案 / Data center solutions
- MPO/MPT 光纤跳线 / MPO/MPT fiber patch cords
- 高芯数扇出、单模、超长距离、定制化多模产品 / High-count fan-out, single-mode, ultra-long distance, customized multimode products
- 多年国际业务经验 / Years of international business experience
- 参加欧美展会（OFC、ECOC）/ Regular participation in European and US trade shows

待更新 / TODO

- [ ] 结合行业做垂类知识库进行更精准的背景调查 / Build vertical industry knowledge base for accurate background research
- [ ] 开发流程自动化搭建 / Automated development workflow
- [ ] 更多邮件模板定制 / More email templates customization
- [ ] 客户分层管理 / Customer segmentation management
