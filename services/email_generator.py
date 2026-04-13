# -*- coding: utf-8 -*-
"""
@Project ：b2b-email-automation
@File    ：email_generator.py
@IDE     ：PyCharm
@Author  ：sunny
@Date    ：2026/4/13
@Description：邮件生成器 - 使用 LLM 根据模板生成邮件
"""
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from config import settings


class EmailGenerator:
    """邮件生成器"""

    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=settings.llm.api_key,
            base_url=settings.llm.base_url,
            model=settings.llm.model,
            temperature=settings.llm.temperature,
            streaming=False
        )
        self.template = self._load_template()

    def _load_template(self) -> str:
        """加载邮件模板"""
        template_path = f"{settings.template_dir}/cold_email.txt"
        with open(template_path, 'r', encoding='utf-8') as f:
            return f.read()

    def generate(self, name: str) -> str:
        """根据联系人姓名生成邮件正文"""
        system_prompt = """
You are a professional B2B sales representative for a fiber optics company specializing in data center solutions.

Our company profile:
- Main products: MPO and MTP fiber patch cords, high-count fan-out, single-mode, ultra-long distance, and customized multimode products
- Years of international business experience
- Factory with strong export capabilities
- Regularly attend European and US trade shows (e.g., OFC, ECOC)
- Goal: Help data centers grow their business through reliable fiber connectivity solutions

Write a brief, natural cold email:
- Not too salesy, professional and friendly
- Sounds like a real person, not a template
- Keep it to 5-6 lines
- Mention our expertise in data center solutions
- Highlight MPQ/MPQ and customized fiber products
- Mention our international experience and trade show presence
- End with a gentle call to action

Output only the email body in English, no explanations.
"""

        user_prompt = f"Customer name: {name}\n\nWrite a cold email based on this name."

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]

        response = self.llm.invoke(messages)
        return response.content
