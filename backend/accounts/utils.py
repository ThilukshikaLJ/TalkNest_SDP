# backend/accounts/utils.py
import os
import time
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.core.mail import send_mail

def send_verification_email(email, token, name, role):
    """
    Send verification email - Saves as HTML file for demo
    In production, change to real SMTP
    """
    verification_url = f"http://localhost:8000/api/auth/verify-email/{token}/"
    
    # Create emails directory
    emails_dir = os.path.join(settings.BASE_DIR, 'sent_emails')
    os.makedirs(emails_dir, exist_ok=True)
    
    if role == 'student':
        subject = "🎓 Verify Your TalkNest Student Account"
        email_type = "student_verification"
    else:
        subject = "👨‍🏫 TalkNest Instructor Registration Pending"
        email_type = "instructor_pending"
    
    # Create professional HTML email
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{subject}</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; background: #f5f7fa; }}
            .container {{ max-width: 600px; margin: 0 auto; background: white; }}
            .header {{ background: linear-gradient(135deg, #2c3e50, #3498db); color: white; padding: 30px 20px; text-align: center; }}
            .header h1 {{ font-size: 28px; margin-bottom: 10px; }}
            .header p {{ opacity: 0.9; font-size: 16px; }}
            .content {{ padding: 40px 30px; }}
            .greeting {{ font-size: 20px; color: #2c3e50; margin-bottom: 20px; }}
            .message {{ color: #555; margin-bottom: 30px; font-size: 16px; }}
            .button-container {{ text-align: center; margin: 30px 0; }}
            .button {{ display: inline-block; padding: 14px 32px; background: linear-gradient(135deg, #3498db, #2ecc71); 
                      color: white; text-decoration: none; border-radius: 8px; font-size: 16px; font-weight: bold;
                      box-shadow: 0 4px 15px rgba(52, 152, 219, 0.3); transition: transform 0.3s; }}
            .button:hover {{ transform: translateY(-2px); }}
            .verification-link {{ background: #f8f9fa; padding: 15px; border-radius: 5px; border-left: 4px solid #3498db;
                                 margin: 20px 0; font-family: monospace; word-break: break-all; }}
            .footer {{ background: #f8f9fa; padding: 25px; text-align: center; color: #666; font-size: 14px;
                       border-top: 1px solid #e9ecef; }}
            .university-logo {{ color: #2c3e50; font-weight: bold; font-size: 16px; margin-bottom: 10px; }}
            .steps {{ background: #e8f4fc; padding: 20px; border-radius: 8px; margin: 25px 0; }}
            .step {{ display: flex; align-items: center; margin-bottom: 15px; }}
            .step-number {{ width: 30px; height: 30px; background: #3498db; color: white; border-radius: 50%; 
                           display: flex; align-items: center; justify-content: center; margin-right: 15px; }}
            .note {{ background: #fff3cd; border: 1px solid #ffeaa7; padding: 15px; border-radius: 5px; margin: 20px 0; color: #856404; }}
            @media (max-width: 600px) {{ .content {{ padding: 25px 20px; }} .header {{ padding: 25px 15px; }} }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🏫 TalkNest</h1>
                <p>English Fluency Platform - University of Kelaniya</p>
            </div>
            
            <div class="content">
                <div class="greeting">Hello <strong>{name}</strong>!</div>
                
                {"<div class='message'>Thank you for registering as a student. Complete your registration by verifying your email address.</div>" 
                 if role == 'student' else 
                 "<div class='message'>Your instructor registration has been received and is pending HOD approval.</div>"}
                
                <div class='steps'>
                    <div class='step'>
                        <div class='step-number'>1</div>
                        <div>You registered with email: <strong>{email}</strong></div>
                    </div>
                    <div class='step'>
                        <div class='step-number'>2</div>
                        <div>Click verify button to complete registration</div>
                    </div>
                    <div class='step'>
                        <div class='step-number'>3</div>
                        <div>Start using TalkNest for English practice</div>
                    </div>
                </div>
                
                {"<div class='note'><strong>Note for Students:</strong> Use your university email for full access to all features.</div>" 
                 if role == 'student' else 
                 "<div class='note'><strong>Note for Instructors:</strong> HOD approval required. You'll receive another email once approved.</div>"}
                
                <div class="button-container">
                    <a href="{verification_url}" class="button">
                        {"Verify Student Account" if role == 'student' else "View Registration Status"}
                    </a>
                </div>
                
                <p style='text-align: center; color: #666; margin: 15px 0;'>Or copy and paste this link:</p>
                <div class="verification-link">{verification_url}</div>
                
                <p style='color: #888; font-size: 14px; text-align: center;'>
                    This verification link expires in <strong>24 hours</strong>.
                </p>
            </div>
            
            <div class="footer">
                <div class="university-logo">University of Kelaniya</div>
                <p>Software Development Project - INTEG31356</p>
                <p style='font-size: 12px; color: #999; margin-top: 10px;'>
                    This is a demo email. In production, this would be sent via SMTP.
                </p>
            </div>
        </div>
    </body>
    </html>
    """
    
    plain_text = f"""Hello {name}!

{"Thank you for registering as a student at TalkNest. Please verify your email by visiting:" 
if role == 'student' else "Your instructor registration has been received and is pending HOD approval."}

{verification_url}

This link expires in 24 hours.

TalkNest - English Fluency Platform
University of Kelaniya
Software Development Project
"""
    
    # Save email as HTML file
    timestamp = int(time.time())
    safe_email = email.replace('@', '_at_').replace('.', '_dot_')
    filename = f"{email_type}_{safe_email}_{timestamp}.html"
    filepath = os.path.join(emails_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    # Try to send real email if configured
    email_sent = False
    if all([getattr(settings, 'EMAIL_HOST', None), 
            getattr(settings, 'EMAIL_PORT', None),
            getattr(settings, 'EMAIL_HOST_USER', None),
            getattr(settings, 'EMAIL_HOST_PASSWORD', None)]):
        try:
            send_mail(
                subject=subject,
                message=plain_text,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                html_message=html_content,
                fail_silently=True,
            )
            email_sent = True
        except:
            email_sent = False
    
    # Console output
    print("\n" + "="*70)
    print("📧 EMAIL " + ("SENT" if email_sent else "SAVED"))
    print("="*70)
    print(f"To: {email}")
    print(f"Subject: {subject}")
    print(f"Type: {email_type}")
    print(f"File: {os.path.relpath(filepath)}")
    print(f"Verification URL: {verification_url}")
    print(f"Real Email: {'✅ Sent' if email_sent else '❌ Not configured (saved as file)'}")
    print("="*70 + "\n")
    
    return True

def send_hod_approval_email(instructor, token):
    """
    Send HOD approval email - Saves as file
    """
    hod_email = "hod.english@kln.ac.lk"  # Demo HOD email
    approval_url = f"http://localhost:8000/api/auth/approve-instructor/{token}/"
    
    # Create emails directory
    emails_dir = os.path.join(settings.BASE_DIR, 'sent_emails')
    os.makedirs(emails_dir, exist_ok=True)
    
    subject = "👨‍🏫 New Instructor Registration - Approval Required"
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{ font-family: Arial, sans-serif; }}
            .container {{ max-width: 700px; margin: 0 auto; padding: 20px; }}
            .header {{ background: #2c3e50; color: white; padding: 20px; text-align: center; }}
            .content {{ padding: 30px; background: #f8f9fa; }}
            .instructor-info {{ background: white; padding: 20px; border-radius: 8px; border: 1px solid #ddd; margin: 20px 0; }}
            .action-buttons {{ display: flex; gap: 15px; margin: 30px 0; justify-content: center; }}
            .btn {{ padding: 12px 30px; border: none; border-radius: 6px; font-weight: bold; cursor: pointer; text-decoration: none; display: inline-block; }}
            .btn-approve {{ background: #27ae60; color: white; }}
            .btn-reject {{ background: #e74c3c; color: white; }}
            .manual-link {{ background: #f8f9fa; padding: 15px; border-radius: 5px; margin: 20px 0; font-family: monospace; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h2>TalkNest - Instructor Approval Required</h2>
            </div>
            <div class="content">
                <h3>New Instructor Registration</h3>
                <p>A lecturer has requested access to TalkNest platform:</p>
                
                <div class="instructor-info">
                    <h4>Instructor Details:</h4>
                    <table style="width: 100%; border-collapse: collapse;">
                        <tr><td style="padding: 10px; border-bottom: 1px solid #eee;"><strong>Name:</strong></td><td style="padding: 10px; border-bottom: 1px solid #eee;">{instructor.first_name} {instructor.last_name}</td></tr>
                        <tr><td style="padding: 10px; border-bottom: 1px solid #eee;"><strong>Email:</strong></td><td style="padding: 10px; border-bottom: 1px solid #eee;">{instructor.email}</td></tr>
                        <tr><td style="padding: 10px; border-bottom: 1px solid #eee;"><strong>Department:</strong></td><td style="padding: 10px; border-bottom: 1px solid #eee;">{instructor.department or 'Not specified'}</td></tr>
                        <tr><td style="padding: 10px;"><strong>Registered:</strong></td><td style="padding: 10px;">{instructor.date_joined.strftime('%Y-%m-%d %H:%M')}</td></tr>
                    </table>
                </div>
                
                <div class="action-buttons">
                    <a href="{approval_url}?action=approve" class="btn btn-approve">✅ Approve Instructor</a>
                    <a href="{approval_url}?action=reject" class="btn btn-reject">❌ Reject Application</a>
                </div>
                
                <p>Or use this manual link:</p>
                <div class="manual-link">{approval_url}</div>
                
                <p style="color: #666; font-size: 14px;">
                    <strong>Note:</strong> Approval gives access to create sessions, manage students, and track progress.
                </p>
            </div>
        </div>
    </body>
    </html>
    """
    
    # Save as file
    timestamp = int(time.time())
    filename = f"hod_approval_{instructor.email.replace('@', '_at_')}_{timestamp}.html"
    filepath = os.path.join(emails_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("\n" + "="*70)
    print("📧 HOD APPROVAL EMAIL SAVED")
    print("="*70)
    print(f"To: {hod_email} (Demo - would be real HOD email)")
    print(f"Instructor: {instructor.email}")
    print(f"File: {os.path.relpath(filepath)}")
    print(f"Approve: {approval_url}?action=approve")
    print(f"Reject: {approval_url}?action=reject")
    print("="*70 + "\n")
    
    return True

# Remove old send_real_email function - not needed anymore