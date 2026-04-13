# -*- coding: utf-8 -*-
"""
@Project ：b2b-email-automation
@File    ：__init__.py
@IDE     ：PyCharm
@Author  ：sunny
@Date    ：2026/4/13
@Description：服务层统一导出
"""
from services.email_generator import EmailGenerator
from services.email_sender import EmailSender

__all__ = ["EmailGenerator", "EmailSender"]
