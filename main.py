# -*- coding: utf-8 -*-
"""
@Project ：b2b-email-automation
@File    ：main.py
@IDE     ：PyCharm
@Author  ：sunny
@Date    ：2026/4/13
@Description：主入口 - 自动化邮件发送
"""
from processors import load_contacts
from services import EmailGenerator, EmailSender


def main():
    # 1️⃣ 加载联系人
    contacts_file = "data/contacts/contacts.xlsx"  # 或 .csv
    contacts = load_contacts(contacts_file)
    print(f"📊 共加载 {len(contacts)} 个联系人\n")

    # 2️⃣ 初始化服务
    generator = EmailGenerator()
    sender = EmailSender()

    # 3️⃣ 逐个发送
    for contact in contacts:
        name = contact["name"]
        email = contact["email"]

        print(f"\n👤 正在处理: {name}")

        # 生成邮件
        content = generator.generate(name)
        print("📧 邮件内容：")
        print(content)

        # 发送邮件（带 5 秒延迟防封）
        sender.send_with_delay(email, name, content, delay=5)


if __name__ == "__main__":
    main()
