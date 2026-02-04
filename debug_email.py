#!/usr/bin/env python3
"""
Debug script for Windfinder-Notify email functionality
Tests SMTP authentication and email sending
"""

import os
import smtplib
import sys
from email.mime.text import MIMEText

def test_smtp():
    print("🔍 Testing Windfinder-Notify email setup...")
    print("=" * 50)
    
    # Check environment
    smtp_password = os.getenv('SMTP_PASSWORD')
    if not smtp_password:
        print("❌ ERROR: SMTP_PASSWORD not set in environment")
        print("   → For GitHub Actions: Set as GitHub Secret")
        print("   → For local testing: export SMTP_PASSWORD='your-password'")
        return False
    
    print("✅ SMTP_PASSWORD found in environment")
    
    # Check Gmail setup
    print("\n📧 Testing SMTP connection to Gmail...")
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        print("✅ Connected to smtp.gmail.com:587")
        
        # Try login
        server.login("je.vanderelst@gmail.com", smtp_password)
        print("✅ Gmail authentication successful")
        
        # Test email
        msg = MIMEText("Test email from Windfinder-Notify debug script")
        msg['Subject'] = "Windfinder-Notify Debug Test"
        msg['From'] = "je.vanderelst@gmail.com"
        msg['To'] = "je.vanderelst@gmail.com"
        
        server.sendmail("je.vanderelst@gmail.com", ["je.vanderelst@gmail.com"], msg.as_string())
        print("✅ Test email sent successfully!")
        server.quit()
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"❌ Gmail authentication failed: {e}")
        print("\n   🔧 To fix:")
        print("   1. Go to Google Account → Security")
        print("   2. Enable 2-Factor Authentication (required)")
        print("   3. Generate App Password:")
        print("      → Security → App passwords → Generate")
        print("   4. Use the 16-char app password as SMTP_PASSWORD")
        return False
    except Exception as e:
        print(f"❌ SMTP error: {e}")
        return False

if __name__ == "__main__":
    success = test_smtp()
    sys.exit(0 if success else 1)
