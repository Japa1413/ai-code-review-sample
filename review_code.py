#!/usr/bin/env python3
"""
Command-line tool for reviewing Python code files.
"""

import sys
import argparse
from src.code_analyzer import review_code, print_review
from src.security_scanner import SecurityScanner
from src.quality_reviewer import QualityReviewer


def main():
    """Main entry point for code review tool."""
    parser = argparse.ArgumentParser(
        description="Review AI-generated Python code for issues"
    )
    parser.add_argument(
        "filepath",
        help="Path to Python file to review"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Show detailed review information"
    )
    parser.add_argument(
        "--security-only",
        action="store_true",
        help="Only check for security issues"
    )
    parser.add_argument(
        "--quality-only",
        action="store_true",
        help="Only check for code quality issues"
    )
    
    args = parser.parse_args()
    
    try:
        with open(args.filepath, 'r', encoding='utf-8') as f:
            code = f.read()
    except FileNotFoundError:
        print(f"Error: File '{args.filepath}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)
    
    print(f"Reviewing: {args.filepath}\n")
    print("=" * 60)
    
    if args.security_only:
        issues = SecurityScanner.scan(code, args.filepath)
    elif args.quality_only:
        issues = QualityReviewer.review(code, args.filepath)
    else:
        issues = review_code(args.filepath)
    
    print_review(issues)
    
    # Exit with error code if critical issues found
    critical_count = sum(1 for issue in issues if issue.severity == "CRITICAL")
    if critical_count > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()

