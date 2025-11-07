"""
Example of how to use the code analyzer to review AI-generated code.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.code_analyzer import review_code, print_review
from src.security_scanner import SecurityScanner
from src.quality_reviewer import QualityReviewer


def main():
    """Run example code review."""
    example_file = os.path.join(os.path.dirname(__file__), 'ai_generated_code.py')
    
    print("=" * 60)
    print("AI Code Review Example")
    print("=" * 60)
    print(f"\nReviewing: {example_file}\n")
    
    # Full review
    issues = review_code(example_file)
    
    # Security-specific scan
    with open(example_file, 'r') as f:
        code = f.read()
    security_issues = SecurityScanner.scan(code, example_file)
    
    # Quality review
    quality_issues = QualityReviewer.review(code, example_file)
    
    print("\n" + "=" * 60)
    print("FULL CODE REVIEW")
    print("=" * 60)
    print_review(issues)
    
    print("\n" + "=" * 60)
    print("SECURITY SCAN RESULTS")
    print("=" * 60)
    print_review(security_issues)
    
    print("\n" + "=" * 60)
    print("QUALITY REVIEW RESULTS")
    print("=" * 60)
    print_review(quality_issues)


if __name__ == "__main__":
    main()

