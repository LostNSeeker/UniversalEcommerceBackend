import emails
from emails.template import JinjaTemplate
from .config import settings
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class EmailService:
    def __init__(self):
        self.smtp_server = settings.smtp_server
        self.smtp_port = settings.smtp_port
        self.smtp_username = settings.smtp_username
        self.smtp_password = settings.smtp_password
        self.from_email = settings.from_email
    
    def send_verification_email(self, email: str, token: str, username: str):
        """Send email verification link."""
        verification_url = f"http://localhost:8000/auth/verify-email?token={token}"
        
        html_content = f"""
        <html>
        <body>
            <h2>Welcome to Cosmetics Ecommerce!</h2>
            <p>Hi {username},</p>
            <p>Thank you for registering with us. Please click the link below to verify your email address:</p>
            <a href="{verification_url}" style="background-color: #4CAF50; color: white; padding: 14px 20px; text-decoration: none; border-radius: 4px;">
                Verify Email Address
            </a>
            <p>If the button doesn't work, copy and paste this link into your browser:</p>
            <p>{verification_url}</p>
            <p>This link will expire in 24 hours.</p>
            <p>Best regards,<br>Cosmetics Ecommerce Team</p>
        </body>
        </html>
        """
        
        return self._send_email(
            to_email=email,
            subject="Verify Your Email Address",
            html_content=html_content
        )
    
    def send_password_reset_email(self, email: str, token: str, username: str):
        """Send password reset link."""
        reset_url = f"http://localhost:3000/reset-password?token={token}"
        
        html_content = f"""
        <html>
        <body>
            <h2>Password Reset Request</h2>
            <p>Hi {username},</p>
            <p>We received a request to reset your password. Click the link below to create a new password:</p>
            <a href="{reset_url}" style="background-color: #4CAF50; color: white; padding: 14px 20px; text-decoration: none; border-radius: 4px;">
                Reset Password
            </a>
            <p>If you didn't request this, please ignore this email.</p>
            <p>This link will expire in 1 hour.</p>
            <p>Best regards,<br>Cosmetics Ecommerce Team</p>
        </body>
        </html>
        """
        
        return self._send_email(
            to_email=email,
            subject="Password Reset Request",
            html_content=html_content
        )
    
    def send_order_confirmation(self, email: str, username: str, order_id: int, total_amount: float):
        """Send order confirmation email."""
        html_content = f"""
        <html>
        <body>
            <h2>Order Confirmation</h2>
            <p>Hi {username},</p>
            <p>Thank you for your order! Your order has been confirmed.</p>
            <p><strong>Order ID:</strong> {order_id}</p>
            <p><strong>Total Amount:</strong> ${total_amount:.2f}</p>
            <p>We'll send you updates on your order status.</p>
            <p>Best regards,<br>Cosmetics Ecommerce Team</p>
        </body>
        </html>
        """
        
        return self._send_email(
            to_email=email,
            subject=f"Order Confirmation - #{order_id}",
            html_content=html_content
        )
    
    def _send_email(self, to_email: str, subject: str, html_content: str):
        """Send email using SMTP."""
        try:
            msg = MIMEMultipart('alternative')
            msg['Subject'] = subject
            msg['From'] = self.from_email
            msg['To'] = to_email
            
            html_part = MIMEText(html_content, 'html')
            msg.attach(html_part)
            
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_username, self.smtp_password)
                server.send_message(msg)
            
            return True
        except Exception as e:
            print(f"Error sending email: {e}")
            return False

email_service = EmailService()
