# -*- coding: utf-8 -*-
"""
@Project ：b2b-email-automation
@File    ：settings.py
@IDE     ：PyCharm
@Author  ：sunny
@Date    ：2026/4/13
@Description：配置层 - Pydantic 配置模型
"""
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()


class LLMConfig(BaseModel):
    """LLM 配置"""
    api_key: str = ""
    base_url: str = ""
    model: str = ""
    temperature: float = 0.7

    def __init__(self, **data):
        if not data.get('api_key'):
            data['api_key'] = os.getenv("OPENAI_API_KEY", "")
        if not data.get('base_url'):
            data['base_url'] = os.getenv("OPENAI_BASE_URL", "https://api.minimaxi.com/v1")
        if not data.get('model'):
            data['model'] = os.getenv("OPENAI_MODEL", "MiniMax-M2.7")
        super().__init__(**data)


class EmailConfig(BaseModel):
    """邮件发送配置"""
    smtp_host: str = ""
    smtp_port: int = 587
    email: str = ""
    password: str = ""

    def __init__(self, **data):
        if not data.get('smtp_host'):
            data['smtp_host'] = os.getenv("SMTP_HOST", "smtp.exmail.qq.com")
        if not data.get('smtp_port'):
            data['smtp_port'] = int(os.getenv("SMTP_PORT", "587"))
        if not data.get('email'):
            data['email'] = os.getenv("EMAIL_FROM", "")
        if not data.get('password'):
            data['password'] = os.getenv("EMAIL_PASSWORD", "")
        super().__init__(**data)


class Settings(BaseModel):
    """主配置类"""
    env: Literal["dev", "prod"] = "prod"

    llm: LLMConfig = Field(default_factory=LLMConfig)
    email: EmailConfig = Field(default_factory=EmailConfig)

    template_dir: str = "data/templates"
    contacts_dir: str = "data/contacts"


settings = Settings()
