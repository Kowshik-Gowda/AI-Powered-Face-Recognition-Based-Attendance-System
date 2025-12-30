# Test Files

This folder contains test and demo scripts for development and debugging.

## Purpose

These files are used for:
- Testing individual modules
- Verifying system functionality
- Debugging issues
- Development demos

## Files

- **test_*.py** - Unit tests for various modules
- **check_*.py** - System check scripts
- **verify_*.py** - Verification scripts
- ***_DEMO.py** - Demo scripts for features

## Usage

These files are for developers only. End users don't need to run these.

### Running Tests

```bash
# Test attendance module
python tests/test_attendance.py

# Test email functionality
python tests/test_email.py

# Test login system
python tests/test_login.py

# Check deployment
python tests/check_deployment.py
```

## Production Deployment

These files are **not required** for production deployment. They can be excluded when deploying the system to end users.

## Can I Delete This Folder?

Yes, if you're not developing or debugging. The main system works without these files.
