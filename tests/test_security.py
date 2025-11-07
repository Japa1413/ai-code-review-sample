"""Tests for SecurityScanner."""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.security_scanner import SecurityScanner


class TestSecurityScanner:
    """Test cases for SecurityScanner."""
    
    def test_sql_injection_detection(self):
        """Test SQL injection detection."""
        code = 'query = f"SELECT * FROM users WHERE id = {user_id}"'
        issues = SecurityScanner.scan(code, "test.py")
        
        assert len(issues) > 0
        assert any("SQL Injection" in issue.issue for issue in issues)
    
    def test_hardcoded_password_detection(self):
        """Test hardcoded password detection."""
        code = 'password = "mypassword123"'
        issues = SecurityScanner.scan(code, "test.py")
        
        assert len(issues) > 0
        assert any("password" in issue.issue.lower() for issue in issues)
    
    def test_clean_code_no_security_issues(self):
        """Test that secure code produces no security issues."""
        code = '''
import os
api_key = os.getenv('API_KEY')
query = "SELECT * FROM users WHERE id = %s"
'''
        issues = SecurityScanner.scan(code, "test.py")
        
        critical_issues = [i for i in issues if i.severity == "CRITICAL"]
        assert len(critical_issues) == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

