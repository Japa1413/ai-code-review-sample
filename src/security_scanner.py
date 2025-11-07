"""
Security Scanner - Detects security vulnerabilities in code.
"""

import re
from typing import List
from .code_analyzer import CodeIssue


class SecurityScanner:
    """Scans code for security vulnerabilities."""
    
    @staticmethod
    def scan(code: str, filename: str = "unknown") -> List[CodeIssue]:
        """
        Scan code for security issues.
        
        Args:
            code: Source code to scan
            filename: Name of the file being scanned
            
        Returns:
            List of security-related CodeIssue objects
        """
        issues = []
        lines = code.split('\n')
        
        # SQL Injection
        for i, line in enumerate(lines, 1):
            if re.search(r'f["\'].*SELECT.*\{', line, re.IGNORECASE):
                if 'execute' in line.lower() or 'query' in line.lower():
                    issues.append(CodeIssue(
                        issue="SQL Injection vulnerability - f-string in SQL query",
                        location=f"{filename}:{i}",
                        severity="CRITICAL",
                        suggestion="Use parameterized queries: cursor.execute('SELECT * FROM users WHERE id = %s', (user_id,))",
                        reason="F-strings in SQL queries allow SQL injection attacks"
                    ))
        
        # Hardcoded credentials
        credential_patterns = [
            (r'password\s*=\s*["\']([^"\']{3,})["\']', "Hardcoded password"),
            (r'api[_-]?key\s*=\s*["\']([^"\']{10,})["\']', "Hardcoded API key"),
            (r'secret[_-]?key\s*=\s*["\']([^"\']{10,})["\']', "Hardcoded secret key"),
            (r'token\s*=\s*["\']([^"\']{10,})["\']', "Hardcoded token"),
        ]
        
        for pattern, description in credential_patterns:
            matches = re.finditer(pattern, code, re.IGNORECASE)
            for match in matches:
                line_num = code[:match.start()].count('\n') + 1
                issues.append(CodeIssue(
                    issue=description,
                    location=f"{filename}:{line_num}",
                    severity="CRITICAL",
                    suggestion="Use environment variables: os.getenv('API_KEY') or a secrets manager",
                    reason="Hardcoded credentials can be exposed in version control and compromise security"
                ))
        
        # Missing input validation
        if re.search(r'def\s+\w+\(.*request', code, re.IGNORECASE):
            if not re.search(r'validate|sanitize|check', code, re.IGNORECASE):
                issues.append(CodeIssue(
                    issue="Missing input validation",
                    location=filename,
                    severity="HIGH",
                    suggestion="Add input validation for all user inputs",
                    reason="Unvalidated inputs can lead to security vulnerabilities"
                ))
        
        return issues

