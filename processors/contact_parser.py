# -*- coding: utf-8 -*-
"""
@Project ：b2b-email-automation
@File    ：contact_parser.py
@IDE     ：PyCharm
@Author  ：sunny
@Date    ：2026/4/13
@Description：联系人解析 - 从 Excel/CSV 提取姓名和邮箱
"""
import pandas as pd
from typing import List, Dict


def load_contacts(file_path: str) -> List[Dict[str, str]]:
    """
    读取联系人文件，统一字段并返回干净的数据

    Args:
        file_path: Excel (.xlsx) 或 CSV (.csv) 文件路径

    Returns:
        [{"name": "张三", "email": "zhangsan@example.com"}, ...]
    """
    if file_path.endswith(".xlsx"):
        df = pd.read_excel(file_path)
    else:
        df = pd.read_csv(file_path)

    # 统一字段名为小写
    df.columns = [col.lower().strip() for col in df.columns]

    contacts = []
    for _, row in df.iterrows():
        name = row.get("name")
        email = row.get("email")

        if pd.notna(name) and pd.notna(email):
            contacts.append({
                "name": str(name).strip(),
                "email": str(email).strip().lower()
            })

    return contacts
