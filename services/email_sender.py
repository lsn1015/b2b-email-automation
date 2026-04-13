# -*- coding: utf-8 -*-
"""
@Project ：b2b-email-automation
@File    ：email_sender.py
@IDE     ：PyCharm
@Author  ：sunny
@Date    ：2026/4/13
@Description：邮件发送器 - 通过 SMTP 发送邮件
"""
import smtplib
import time
from email.mime.text import MIMEText
from config import settings


class EmailSender:
    """邮件发送器"""

    def __init__(self):
        self.smtp_host = settings.email.smtp_host
        self.smtp_port = settings.email.smtp_port
        self.email_from = settings.email.email
        self.password = settings.email.password

    def send(self, to_email: str, to_name: str, content: str) -> bool:
        """
        发送邮件

        Args:
            to_email: 收件人邮箱
            to_name: 收件人姓名
            content: 邮件正文

        Returns:
            True if sent successfully, False otherwise
        """
        msg = MIMEText(content)
        msg["Subject"] = f"Hello {to_name}"
        msg["From"] = self.email_from
        msg["To"] = to_email

        try:
            server = smtplib.SMTP(self.smtp_host, self.smtp_port)
            server.starttls()
            server.login(self.email_from, self.password)
            server.send_message(msg)
            server.quit()

            print(f"✅ 已发送 → {to_name} ({to_email})")
            return True

        except Exception as e:
            print(f"❌ 发送失败 → {to_name}: {e}")
            return False

    def send_with_delay(self, to_email: str, to_name: str, content: str, delay: int = 5):
        """发送邮件并等待（防封）"""
        success = self.send(to_email, to_name, content)
        if success:
            time.sleep(delay)
        return success
