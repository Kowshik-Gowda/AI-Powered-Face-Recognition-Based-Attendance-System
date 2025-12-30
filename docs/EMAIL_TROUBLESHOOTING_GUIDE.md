# Email Not Sending - Complete Fix Guide

## 🚨 Problem: Students Not Receiving Attendance Emails

---

## 🔍 Step 1: Check Email Configuration

### Run Email Tester:
```bash
python test_email.py
```

This will show:
- ✅ Current email settings
- 📧 Test email sending
- 📋 Email logs
- 🔧 Configuration status

---

## 🔧 Common Issues & Solutions

### ❌ Issue 1: Email Not Configured
**Symptoms:**
- Console shows: `[EMAIL STUB] Attendance notification (email not configured)`
- Students don't receive any emails

**Solution:**
1. Login as Admin (admin/admin123)
2. Go to Settings → Email Configuration
3. Fill in ALL fields:
   - **SMTP Server:** `smtp.gmail.com` (or your provider)
   - **SMTP Port:** `587`
   - **Sender Email:** `your-email@gmail.com`
   - **Sender Password:** `your-app-password`
4. Click "💾 Submit Email Settings"

---

### ❌ Issue 2: Gmail Authentication Failed
**Symptoms:**
- Error: "Authentication failed"
- Error: "Invalid username or password"

**Solution:**
1. **Enable 2-Step Verification:**
   - Go to: https://myaccount.google.com/
   - Security → 2-Step Verification → Enable

2. **Generate App Password:**
   - Go to: https://myaccount.google.com/apppasswords
   - Select "Mail" for app
   - Select "Other (Custom name)" for device
   - Enter: `Face Recognition System`
   - Click Generate
   - Copy the 16-digit code (no spaces)

3. **Use App Password:**
   - Use the 16-digit code in "Sender Password" field
   - NOT your regular Gmail password

---

### ❌ Issue 3: Wrong SMTP Settings
**Symptoms:**
- Error: "Connection failed"
- Error: "Server not reachable"

**Solution:**

#### For Gmail Users (Recommended):
```
SMTP Server: smtp.gmail.com
SMTP Port: 587
Sender Email: your-email@gmail.com
Sender Password: your-16-digit-app-password
```

#### For Outlook/Hotmail Users:
```
SMTP Server: smtp-mail.outlook.com
SMTP Port: 587
Sender Email: your-email@outlook.com
Sender Password: your-regular-password
```

#### For Yahoo Users:
```
SMTP Server: smtp.mail.yahoo.com
SMTP Port: 587
Sender Email: your-email@yahoo.com
Sender Password: your-app-password
```

---

### ❌ Issue 4: Firewall/Network Issues
**Symptoms:**
- Timeout errors
- Connection refused
- Network unreachable

**Solution:**
1. Check internet connection
2. Try different network (WiFi vs mobile)
3. Check firewall settings (port 587)
4. Try from different computer

---

### ❌ Issue 5: Student Email Address Wrong
**Symptoms:**
- Email sent but student doesn't receive
- Bounce-back emails

**Solution:**
1. Check student registration email
2. Verify email format (user@domain.com)
3. Check student's spam/junk folder
4. Ask student to whitelist sender email

---

## 🔍 Step-by-Step Troubleshooting

### Step 1: Test Configuration
```bash
python test_email.py
```
- Click "🔄 Check Configuration"
- Verify all settings are filled

### Step 2: Send Test Email
- Enter your personal email
- Click "📧 Send Test Email"
- Check if you receive the test email

### Step 3: Check Logs
- Click "🔄 Refresh Logs"
- Look for recent email attempts
- Check status (✅ SENT or ❌ FAILED)

### Step 4: Test Attendance
- Mark attendance for a student
- Check console for email messages
- Verify student receives email

---

## 📋 Email Configuration Checklist

Before sending emails, verify:

### Admin Settings:
- [ ] Email settings configured in Admin Dashboard
- [ ] Test email sends successfully
- [ ] No authentication errors

### Student Data:
- [ ] Student email addresses are correct
- [ ] Email format is valid (user@domain.com)
- [ ] Students check spam/junk folders

### Technical:
- [ ] Internet connection is working
- [ ] Port 587 is not blocked
- [ ] SMTP server is reachable

---

## 🚨 Error Messages & Solutions

### `[EMAIL STUB] Attendance notification (email not configured)`
**Cause:** Email settings not filled
**Fix:** Configure email in Admin Settings

### `Authentication failed`
**Cause:** Wrong email/password
**Fix:** Use App Password for Gmail

### `Connection failed`
**Cause:** Wrong SMTP server/port
**Fix:** Use correct SMTP settings

### `Server not reachable`
**Cause:** Network/firewall issues
**Fix:** Check network, try different connection

---

## 🎯 Quick Fix Summary

### Most Common Fix (90% of cases):
1. **Gmail Users:** Generate App Password
2. **Fill Settings:** Admin → Settings → Email Configuration
3. **Test:** Send test email to yourself
4. **Done:** Students will receive emails

### Alternative Solutions:
1. **Use Outlook:** Easier password setup
2. **Check Network:** Try different WiFi
3. **Check Spam:** Ask students to check junk folder

---

## 📞 Advanced Debugging

### Check Console Output:
```bash
python main_new.py
```
Look for:
- `[EMAIL SENT]` - Email sent successfully
- `[EMAIL ERROR]` - Email failed with error
- `[EMAIL STUB]` - Email not configured

### Database Check:
```bash
python -c "import database; print(database.get_admin_setting('email_sender', 'NOT SET'))"
```

### SMTP Test:
```bash
python -c "
import smtplib
try:
    server = smtplib.SMTP('smtp.gmail.com', 587)
    print('SMTP connection: OK')
    server.quit()
except Exception as e:
    print(f'SMTP connection: FAILED - {e}')
"
```

---

## 🎉 Success Indicators

You'll know it's working when:
- ✅ Test email sends successfully
- ✅ Console shows `[EMAIL SENT]` messages
- ✅ Students receive attendance emails
- ✅ Email logs show "✅ SENT" status
- ✅ No error messages in console

---

## 🆘 Still Not Working?

### Final Checklist:
1. ✅ Generated Gmail App Password
2. ✅ Used correct SMTP settings
3. ✅ Test email works
4. ✅ Student emails are correct
5. ✅ Network connection is good

### Last Resort:
1. Try different email provider (Outlook)
2. Check with IT department
3. Try from different network
4. Contact email provider support

---

**The email system is designed to work with any SMTP provider. Follow this guide and emails will send successfully!** 🎯
