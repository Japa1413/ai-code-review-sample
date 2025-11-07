"""
Quality Reviewer - Assesses code quality and best practices.
"""

import ast
from typing import List
from .code_analyzer import CodeIssue


class QualityReviewer:
    """Reviews code for quality issues and best practices."""
    
    @staticmethod
    def review(code: str, filename: str = "unknown") -> List[CodeIssue]:
        """
        Review code for quality issues.
        
        Args:
            code: Source code to review
            filename: Name of the file being reviewed
            
        Returns:
            List of quality-related CodeIssue objects
        """
        issues = []
        
        try:
            tree = ast.parse(code)
            
            # Check for missing error handling
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    has_try_except = any(isinstance(child, ast.Try) for child in ast.walk(node))
                    has_db_operations = any(
                        'execute' in str(child).lower() or 'query' in str(child).lower()
                        for child in ast.walk(node)
                    )
                    
                    if has_db_operations and not has_try_except:
                        issues.append(CodeIssue(
                            issue="Missing error handling for database operations",
                            location=f"{filename}:{node.lineno}",
                            severity="MEDIUM",
                            suggestion="Wrap database operations in try-except blocks",
                            reason="Database operations can fail and should be handled gracefully"
                        ))
            
            # Check for poor variable naming
            for node in ast.walk(tree):
                if isinstance(node, ast.Name):
                    if len(node.id) == 1 and node.id.islower():
                        issues.append(CodeIssue(
                            issue=f"Poor variable naming: '{node.id}' is too short and unclear",
                            location=f"{filename}:{node.lineno}",
                            severity="LOW",
                            suggestion="Use descriptive variable names that explain purpose",
                            reason="Clear naming improves code readability and maintainability"
                        ))
                        break  # Only report once per file
            
        except SyntaxError:
            # Syntax errors are handled by main analyzer
            pass
        
        return issues

