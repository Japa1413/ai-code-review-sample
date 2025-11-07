"""
Code Analyzer - Main analysis engine for reviewing AI-generated code.
"""

import ast
import re
from typing import List, Dict
from dataclasses import dataclass


@dataclass
class CodeIssue:
    """Represents a code issue found during analysis."""
    issue: str
    location: str
    severity: str
    suggestion: str
    reason: str


class CodeAnalyzer:
    """Analyzes Python code for common issues in AI-generated code."""
    
    def __init__(self):
        self.issues: List[CodeIssue] = []
    
    def analyze(self, code: str, filename: str = "unknown") -> List[CodeIssue]:
        """
        Analyze code and return list of issues.
        
        Args:
            code: Source code to analyze
            filename: Name of the file being analyzed
            
        Returns:
            List of CodeIssue objects
        """
        self.issues = []
        
        try:
            tree = ast.parse(code)
            self._check_security_issues(code, filename)
            self._check_performance_issues(tree, filename)
            self._check_code_quality(tree, filename)
        except SyntaxError as e:
            self.issues.append(CodeIssue(
                issue="Syntax error in code",
                location=f"{filename}:{e.lineno}",
                severity="CRITICAL",
                suggestion="Fix syntax errors before analysis",
                reason="Code cannot be executed with syntax errors"
            ))
        
        return self.issues
    
    def _check_security_issues(self, code: str, filename: str):
        """Check for security vulnerabilities."""
        lines = code.split('\n')
        
        # SQL Injection patterns
        sql_pattern = re.compile(r'f["\'].*SELECT.*\{.*\}.*["\']', re.IGNORECASE)
        for i, line in enumerate(lines, 1):
            if sql_pattern.search(line) and 'execute' in line.lower():
                self.issues.append(CodeIssue(
                    issue="SQL Injection vulnerability",
                    location=f"{filename}:{i}",
                    severity="CRITICAL",
                    suggestion="Use parameterized queries with placeholders",
                    reason="Direct string interpolation allows SQL injection attacks"
                ))
        
        # Hardcoded secrets
        secret_patterns = [
            (r'password\s*=\s*["\']([^"\']+)["\']', "Hardcoded password"),
            (r'api[_-]?key\s*=\s*["\']([^"\']+)["\']', "Hardcoded API key"),
            (r'secret\s*=\s*["\']([^"\']+)["\']', "Hardcoded secret"),
        ]
        
        for pattern, description in secret_patterns:
            if re.search(pattern, code, re.IGNORECASE):
                self.issues.append(CodeIssue(
                    issue=description,
                    location=filename,
                    severity="CRITICAL",
                    suggestion="Use environment variables or secure secret management",
                    reason="Hardcoded secrets can be exposed in version control"
                ))
    
    def _check_performance_issues(self, tree: ast.AST, filename: str):
        """Check for performance issues."""
        # Check for inefficient loops and patterns
        for node in ast.walk(tree):
            if isinstance(node, ast.For):
                # Check for nested loops (potential O(n²) complexity)
                for child in ast.walk(node):
                    if isinstance(child, ast.For) and child != node:
                        self.issues.append(CodeIssue(
                            issue="Nested loops detected - potential performance issue",
                            location=f"{filename}:{node.lineno}",
                            severity="MEDIUM",
                            suggestion="Consider using list comprehensions or optimized algorithms",
                            reason="Nested loops can lead to O(n²) or worse time complexity"
                        ))
                        break
    
    def _check_code_quality(self, tree: ast.AST, filename: str):
        """Check for code quality issues."""
        # Check for functions without docstrings
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                if not ast.get_docstring(node):
                    self.issues.append(CodeIssue(
                        issue="Function missing docstring",
                        location=f"{filename}:{node.lineno}",
                        severity="LOW",
                        suggestion="Add docstring explaining function purpose and parameters",
                        reason="Documentation improves code maintainability"
                    ))


def review_code(filepath: str) -> List[CodeIssue]:
    """
    Review a Python file and return issues.
    
    Args:
        filepath: Path to Python file
        
    Returns:
        List of CodeIssue objects
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        code = f.read()
    
    analyzer = CodeAnalyzer()
    return analyzer.analyze(code, filepath)


def print_review(issues: List[CodeIssue]):
    """Print formatted code review."""
    if not issues:
        print("✓ No issues found!")
        return
    
    print(f"\nFound {len(issues)} issue(s):\n")
    for i, issue in enumerate(issues, 1):
        print(f"[{i}] {issue.severity}: {issue.issue}")
        print(f"    Location: {issue.location}")
        print(f"    Suggestion: {issue.suggestion}")
        print(f"    Reason: {issue.reason}\n")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python code_analyzer.py <filepath>")
        sys.exit(1)
    
    filepath = sys.argv[1]
    issues = review_code(filepath)
    print_review(issues)

