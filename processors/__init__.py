# -*- coding: utf-8 -*-
"""
@Project ：b2b-email-automation
@File    ：__init__.py
@IDE     ：PyCharm
@Author  ：sunny
@Date    ：2026/4/13
@Description：处理器层统一导出
"""
from processors.contact_parser import load_contacts

__all__ = ["load_contacts"]
