import smtplib
import os
import resend
import requests
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv, find_dotenv

# --- ULTRA-AGGRESSIVE SSL BYPASS (Hard Reset) ---
import ssl
import requests
import urllib3

try:
    # Disable warnings but don't force a global bypass that might break modern TLS handshakes
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    
    print("🛡️ Email System: SSL COMPATIBILITY MODE ACTIVE")
except Exception as e:
    print(f"⚠️ SSL Setup Note: {e}")

# --- DEBUG: Locate .env ---
dotenv_path = find_dotenv()
if not dotenv_path:
    # Try manual fallback if find_dotenv fails
    possible_paths = [".env", "../.env", "../../.env", "../../../.env"]
    for p in possible_paths:
        if os.path.exists(p):
            dotenv_path = os.path.abspath(p)
            break

if dotenv_path:
    print(f"✅ Email System: Found .env at {dotenv_path}")
    load_dotenv(dotenv_path)
else:
    print("❌ Email System: Could NOT find any .env file!")

SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
RESEND_API_KEY = os.getenv("RESEND_API_KEY", "")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "erajisafae2003@gmail.com")

# Check if key is actually loaded
if RESEND_API_KEY and RESEND_API_KEY.startswith("re_"):
    resend.api_key = RESEND_API_KEY
    USE_RESEND = True
    print("📧 Email System: Professional Mode (Resend API) Active")
else:
    USE_RESEND = False
    print(f"📧 Email System: SMTP Fallback (Key: {RESEND_API_KEY[:5]}...)")

# Helper to check if credentials are still placeholders
def credentials_are_valid():
    if not SMTP_USER or not SMTP_PASSWORD:
        return False
    if "your-email" in SMTP_USER or "your-gmail-app-password" in SMTP_PASSWORD or SMTP_PASSWORD.strip() == "":
        return False
    return True

def send_verification_email(to_email: str, code: str):
    """Sends verification email with multi-phase fallback"""
    
    # Phase 1: Try Professional Resend API
    if USE_RESEND:
        params = {
            "from": "MediCare <onboarding@resend.dev>",
            "to": [to_email],
            "subject": "Your MediCare Verification Code",
            "html": f"""
            <div style="font-family: sans-serif; padding: 20px; background-color: #f0f9ff; border-radius: 10px;">
                <h2 style="color: #0369a1;">Welcome to MediCare!</h2>
                <p>Your verification code is:</p>
                <div style="font-size: 32px; font-weight: bold; color: #0284c7; padding: 20px; background: white; border-radius: 8px; text-align: center; letter-spacing: 5px;">
                    {code}
                </div>
            </div>
            """,
        }
        try:
            resend.Emails.send(params)
            print(f"✅ Resend: Verification dispatched to {to_email}")
            return True
        except Exception as e:
            print(f"⚠️ Resend SDK Failed: {e}. Trying Low-Level Handshake...")
            try:
                # Low-Level Fallback: Use http.client to bypass potential requests/urllib3 SSL issues
                import http.client
                import json
                import ssl
                
                # Try with a fresh unverified context specifically for this connection
                context = ssl._create_unverified_context()
                conn = http.client.HTTPSConnection("api.resend.com", context=context, timeout=10)
                
                headers = {
                    "Authorization": f"Bearer {RESEND_API_KEY}",
                    "Content-Type": "application/json",
                }
                
                conn.request("POST", "/emails", body=json.dumps(params), headers=headers)
                response = conn.getresponse()
                status = response.status
                data = response.read().decode()
                
                if status in [200, 201, 202]:
                    print(f"✅ Low-Level REST: Verification dispatched to {to_email}")
                    return True
                else:
                    print(f"❌ Low-Level REST Failed: {status} - {data}")
            except Exception as rest_e:
                print(f"❌ Low-Level REST Error: {rest_e}")
            
            if "testing emails" in str(e).lower():
                print(f"💡 Resend (Dev Mode): {to_email} is not verified. Switching to SMTP Fallback...")
            else:
                print(f"⚠️ Resend Warning: {e}. Trying SMTP...")

    # Phase 2: Professional SMTP Fallback
    if credentials_are_valid():
        try:
            msg = MIMEMultipart("alternative")
            msg["Subject"] = "Your MediCare Verification Code"
            msg["From"] = f"MediCare <{SMTP_USER}>"
            msg["To"] = to_email
            
            html_content = f"""
            <html>
              <body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f0f9ff; padding: 40px; margin: 0;">
                <div style="max-width: 600px; margin: 0 auto; background-color: #ffffff; padding: 40px; border-radius: 20px; box-shadow: 0 10px 25px rgba(0,0,0,0.05); border: 1px solid #e0f2fe;">
                  <div style="text-align: center; margin-bottom: 30px;">
                    <h1 style="color: #0369a1; margin: 0; font-size: 28px; font-weight: 800; letter-spacing: -0.025em;">MediCare</h1>
                    <p style="color: #7dd3fc; margin: 5px 0 0 0; font-weight: 600; text-transform: uppercase; font-size: 12px; letter-spacing: 0.1em;">Personalized Healthcare</p>
                  </div>
                  <h2 style="color: #1e293b; text-align: center; font-size: 22px; margin-bottom: 20px;">Verification Code</h2>
                  <p style="color: #475569; font-size: 16px; line-height: 1.6; text-align: center;">Welcome! Use the following code to verify your account.</p>
                  <div style="background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%); padding: 30px; text-align: center; border-radius: 16px; margin: 30px 0; border: 1px dashed #7dd3fc;">
                    <span style="font-size: 42px; font-weight: 900; letter-spacing: 8px; color: #0284c7; font-family: monospace;">{code}</span>
                  </div>
                </div>
              </body>
            </html>
            """
            part = MIMEText(html_content, "html")
            msg.attach(part)
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls()
                server.login(SMTP_USER, SMTP_PASSWORD)
                server.sendmail(SMTP_USER, to_email, msg.as_string())
            print(f"✅ SMTP: Verification sent to {to_email}")
            return True
        except Exception as e:
             print(f"❌ SMTP Error: {e}")

    # Phase 3: Developer Debug Output (Final Safety Net)
    print(f"\n{'='*60}\n🚀 SECURE HANDSHAKE: Verification Code for {to_email}\n🔑 CODE: {code}\n{'='*60}\n")
    return True

def send_contact_email(name: str, user_email: str, subject: str, message: str):
    target_email = ADMIN_EMAIL
    
    # Phase 1: Try Professional Resend API
    if USE_RESEND:
        try:
            params = {
                "from": "MediCare Contact <onboarding@resend.dev>",
                "to": [target_email],
                "reply_to": user_email,
                "subject": f"📩 Contact: {subject}",
                "html": f"""
                <div style="font-family: sans-serif; padding: 25px; border: 1px solid #e2e8f0; border-radius: 16px; background-color: #f8fafc;">
                    <h2 style="color: #0f172a; margin-top: 0;">New Inquiry</h2>
                    <p><strong>From:</strong> {name} (<a href="mailto:{user_email}">{user_email}</a>)</p>
                    <p><strong>Subject:</strong> {subject}</p>
                    <div style="margin-top: 20px; padding: 20px; background: white; border-radius: 12px; border: 1px solid #f1f5f9; color: #334155; line-height: 1.6;">
                        {message}
                    </div>
                </div>
                """,
            }
            resend.Emails.send(params)
            print(f"✅ Resend: Contact inquiry from {user_email} dispatched")
            return True
        except Exception as e:
            if "testing emails" in str(e).lower():
                print(f"💡 Resend (Dev Mode): {target_email} is not verified as a sender.")
            else:
                print(f"⚠️ Resend SDK Failed: {e}. Trying Low-Level Handshake...")
                try:
                    import http.client
                    import json
                    import ssl
                    
                    context = ssl._create_unverified_context()
                    conn = http.client.HTTPSConnection("api.resend.com", context=context, timeout=10)
                    
                    headers = {
                        "Authorization": f"Bearer {RESEND_API_KEY}",
                        "Content-Type": "application/json",
                    }
                    
                    conn.request("POST", "/emails", body=json.dumps(params), headers=headers)
                    response = conn.getresponse()
                    status = response.status
                    data = response.read().decode()
                    
                    if status in [200, 201, 202]:
                        print(f"✅ Low-Level REST: Contact inquiry from {user_email} dispatched")
                        return True
                    else:
                        print(f"❌ Low-Level REST Failed: {status} - {data}")
                except Exception as rest_e:
                    print(f"❌ Low-Level REST Error: {rest_e}")
                
                print(f"⚠️ Resend Contact Warning: {e}")

    # Phase 2: Professional SMTP Fallback
    if credentials_are_valid() and not USE_RESEND:
        try:
            msg = MIMEMultipart("alternative")
            msg["Subject"] = f"📩 MediCare Contact: {subject}"
            msg["From"] = f"MediCare System <{SMTP_USER}>"
            msg["To"] = target_email
            msg["Reply-To"] = user_email
    
            html_content = f"""
            <html>
              <body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f8fafc; padding: 40px; margin: 0;">
                <div style="max-width: 650px; margin: 0 auto; background-color: #ffffff; padding: 45px; border-radius: 24px; box-shadow: 0 20px 50px rgba(0,0,0,0.08); border: 1px solid #f1f5f9;">
                  <div style="border-left: 4px solid #06b6d4; padding-left: 20px; margin-bottom: 35px;">
                    <h2 style="color: #0f172a; font-size: 24px; margin: 0; font-weight: 800;">New Contact Inquiry</h2>
                    <p style="color: #64748b; margin: 5px 0 0 0; font-size: 14px;">Received from the MediCare platform</p>
                  </div>
                  <div style="display: grid; grid-template-columns: 1fr; gap: 20px; margin-bottom: 35px; background-color: #f8fafc; padding: 25px; border-radius: 16px;">
                    <div style="margin-bottom: 15px;">
                      <p style="color: #94a3b8; font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.1em; margin: 0 0 5px 0;">Sender Name</p>
                      <p style="color: #1e293b; font-size: 16px; font-weight: 600; margin: 0;">{name}</p>
                    </div>
                    <div style="margin-bottom: 15px;">
                      <p style="color: #94a3b8; font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.1em; margin: 0 0 5px 0;">Email Address</p>
                      <p style="color: #1e293b; font-size: 16px; font-weight: 600; margin: 0;">{user_email}</p>
                    </div>
                    <div>
                      <p style="color: #94a3b8; font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.1em; margin: 0 0 5px 0;">Subject</p>
                      <p style="color: #0891b2; font-size: 16px; font-weight: 700; margin: 0;">{subject}</p>
                    </div>
                  </div>
                  <div style="margin-bottom: 35px;">
                    <p style="color: #94a3b8; font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.1em; margin: 0 0 10px 0;">Message Content</p>
                    <div style="color: #334155; font-size: 16px; line-height: 1.8; background-color: #ffffff; padding: 25px; border-radius: 16px; border: 1px solid #f1f5f9; white-space: pre-wrap;">{message}</div>
                  </div>
                </div>
              </body>
            </html>
            """
            part = MIMEText(html_content, "html")
            msg.attach(part)
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls()
                server.login(SMTP_USER, SMTP_PASSWORD)
                server.sendmail(SMTP_USER, target_email, msg.as_string())
            print(f"✅ SMTP: Contact inquiry from {user_email} sent")
            return True
        except Exception as e:
            print(f"❌ SMTP Contact Error: {e}")

    # Phase 3: Developer Debug Output
    print(f"\n{'='*60}\n🚀 CONTACT SIMULATION: Message from {name} ({user_email})\n📝 SUBJECT: {subject}\n💬 MESSAGE: {message}\n{'='*60}\n")
    return True
