"""Tests for CodeAnalyzer."""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.code_analyzer import CodeAnalyzer, CodeIssue


class TestCodeAnalyzer:
    """Test cases for CodeAnalyzer."""
    
    def test_analyzer_initialization(self):
        """Test that analyzer initializes correctly."""
        analyzer = CodeAnalyzer()
        assert analyzer.issues == []
    
    def test_sql_injection_detection(self):
        """Test detection of SQL injection vulnerabilities."""
        code = '''
def get_user(user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return db.execute(query)
'''
        analyzer = CodeAnalyzer()
        issues = analyzer.analyze(code, "test.py")
        
        assert len(issues) > 0
        sql_issues = [i for i in issues if "SQL Injection" in i.issue]
        assert len(sql_issues) > 0
        assert sql_issues[0].severity == "CRITICAL"
    
    def test_hardcoded_secrets_detection(self):
        """Test detection of hardcoded secrets."""
        code = 'api_key = "sk-1234567890abcdef"'
        analyzer = CodeAnalyzer()
        issues = analyzer.analyze(code, "test.py")
        
        secret_issues = [i for i in issues if "API key" in i.issue or "secret" in i.issue.lower()]
        assert len(secret_issues) > 0
    
    def test_no_issues_in_clean_code(self):
        """Test that clean code produces no critical issues."""
        code = '''
def get_user(user_id):
    """Get user by ID."""
    query = "SELECT * FROM users WHERE id = %s"
    return db.execute(query, (user_id,))
'''
        analyzer = CodeAnalyzer()
        issues = analyzer.analyze(code, "test.py")
        
        critical_issues = [i for i in issues if i.severity == "CRITICAL"]
        assert len(critical_issues) == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

