
import smtplib
from email.message import EmailMessage

def sendForgotPasswordEmail(receiverEmailId, username):
    """
    Sends a forgot password email with a secure reset link.

    Args:
        receiverEmailId (str): The user's email address.
        username (str): The user's unique username (used in reset link).

    Returns:
        str: 'msg sent success' if successful, otherwise 'failed'
    """
    senderEmail = "sweepsmartproject@gmail.com"  # Replace with your Gmail
    appPassword = "gcru esdw bvxn epgc"  # Use a secure app password

    try:
        resetLink = f"https://sweepsmart.pythonanywhere.com/forgotpass/{username}"
        emailSubject = "🔒 Reset Your Password - SweepSmart"

        plainBody = f"Please click the link to reset your password:\n{resetLink}"

        htmlBody = f"""
        <html>
        <body style="font-family: Arial, sans-serif; background-color: #f9f9f9; padding: 20px;">
            <div style="max-width: 600px; margin: auto; background: white; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
                <div style="background-color: #007bff; color: white; padding: 15px 20px; border-top-left-radius: 8px; border-top-right-radius: 8px;">
                    <h2 style="margin: 0;">🔐 Password Reset Request</h2>
                </div>
                <div style="padding: 20px;">
                    <p style="font-size: 16px; color: #333;">We received a request to reset your password. Click the button below to proceed:</p>
                    <p style="text-align: center; margin: 30px 0;">
                        <a href="{resetLink}" style="background-color: #28a745; color: white; padding: 12px 25px; border-radius: 5px; text-decoration: none;">Reset Password</a>
                    </p>
                    <p style="font-size: 14px; color: #666;">If you didn't request this, please ignore this email.</p>
                </div>
                <div style="background-color: #f1f1f1; padding: 10px 20px; text-align: center; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px;">
                    <small style="color: #888;">SweepSmart • Maid App</small>
                </div>
            </div>
        </body>
        </html>
        """

        email = EmailMessage()
        email['From'] = senderEmail
        email['To'] = receiverEmailId
        email['Subject'] = emailSubject

        email.set_content(plainBody)
        email.add_alternative(htmlBody, subtype='html')

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(senderEmail, appPassword)
            smtp.send_message(email)

        return "msg sent success"
    except Exception as e:
        print(f"Error: {e}")
        return "failed"


sendForgotPasswordEmail("talktoatharva14@gmail.com", "username2387462382")
