# Email Configuration Troubleshooting Guide

## 🔧 Common Email Setup Issues and Solutions

---

### ❌ "Sender Email Setting Error" - FIXED!

This error has been resolved with enhanced validation and error messages.

---

## 📧 Email Configuration Steps

### 1. Access Email Settings
1. Login as Admin (admin/admin123)
2. Click "⚙️ Settings" in sidebar
3. Click "📧 Email Configuration" tab

### 2. Fill Email Fields

#### For Gmail Users (Recommended):
- **SMTP Server:** `smtp.gmail.com`
- **SMTP Port:** `587`
- **Sender Email:** `your-email@gmail.com`
- **Sender Password:** `your-app-password` (NOT your regular password!)

#### For Outlook/Hotmail Users:
- **SMTP Server:** `smtp-mail.outlook.com`
- **SMTP Port:** `587`
- **Sender Email:** `your-email@outlook.com`
- **Sender Password:** `your-password`

---

## 🔑 Gmail App Password Setup

### Why You Need App Password:
- Gmail blocks regular password access for security
- App Password is a 16-digit code for specific apps

### How to Generate App Password:
1. Go to your Google Account: https://myaccount.google.com/
2. Enable 2-Step Verification (if not enabled)
3. Go to Security → 2-Step Verification → App passwords
4. Select "Mail" for app and "Other (Custom name)" for device
5. Enter "Face Recognition System" as name
6. Click Generate
7. Copy the 16-digit password (without spaces)

### Use App Password:
- Paste the 16-digit code in "Sender Password" field
- Do NOT include spaces

---

## ✅ Testing Your Configuration

### Step 1: Validate Fields
- All fields are required
- Email must contain @ and .
- Port must be a number (587)

### Step 2: Test Connection
- Click "📧 Test Email" button
- If successful: "✅ Email Configuration Valid!"
- If failed: Check error message below

### Step 3: Save Settings
- Click "💾 Submit Email Settings" button
- Confirmation: "✅ Email Settings Saved!"

---

## 🚨 Common Error Messages and Solutions

### ❌ "SMTP Server is required"
**Solution:** Enter smtp.gmail.com or your provider's server

### ❌ "SMTP Port must be a number"
**Solution:** Enter 587 (not "587" with quotes)

### ❌ "Please enter a valid sender email address"
**Solution:** Check email format (user@domain.com)

### ❌ "Sender Password is required"
**Solution:** Enter your App Password (for Gmail) or regular password

### ❌ "Authentication Failed"
**Causes:**
- Wrong email/password
- Using regular Gmail password (need App Password)
- 2-Step Verification not enabled

**Solutions:**
- Generate Gmail App Password (see above)
- Double-check email spelling
- Enable 2-Step Verification

### ❌ "Connection Failed"
**Causes:**
- Wrong SMTP server
- Wrong port number
- Firewall blocking port 587

**Solutions:**
- Use correct SMTP server
- Use port 587 (not 465 or 25)
- Check internet connection

---

## 📋 Email Provider Settings

### Gmail:
- Server: `smtp.gmail.com`
- Port: `587`
- TLS: Yes
- Password: App Password (16 digits)

### Outlook/Hotmail:
- Server: `smtp-mail.outlook.com`
- Port: `587`
- TLS: Yes
- Password: Regular password

### Yahoo:
- Server: `smtp.mail.yahoo.com`
- Port: `587`
- TLS: Yes
- Password: App Password

### Custom SMTP:
- Use your provider's settings
- Usually port 587 with TLS

---

## 🔍 Quick Test Checklist

Before testing, verify:
- [ ] All fields filled
- [ ] Email format correct (user@domain.com)
- [ ] Port is 587
- [ ] Using App Password for Gmail
- [ ] Internet connection active
- [ ] Firewall allows port 587

---

## 💡 Pro Tips

1. **Test with Gmail first** - Most reliable
2. **Use App Password** - Required for Gmail
3. **Copy-paste password** - Avoid typos
4. **Check spam folder** - Test emails might go there
5. **Save after testing** - Click "Submit Email Settings"

---

## 🆘 Still Having Issues?

### Debug Steps:
1. Check exact error message
2. Verify all field values
3. Try with different email provider
4. Check network/firewall settings
5. Contact IT admin for corporate networks

### Log Files:
Check console output for detailed error messages when testing.

---

## ✅ Success Indicators

You'll know it's working when you see:
- "✅ Email Configuration Valid!" (test button)
- "✅ Email Settings Saved!" (save button)
- Students receive attendance notifications

---

**Need Help?** The enhanced error messages will guide you through any issues! 🎯
