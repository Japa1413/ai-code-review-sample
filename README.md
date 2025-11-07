# AI Code Review Sample

Scripts that analyze AI-generated Python code and report optimization suggestions. Includes evaluation examples and detailed explanations.

This repository was built to demonstrate backend design, testing, and API structure for AI model evaluation tasks.

## 🎯 Purpose

This project showcases my ability to:
- Review and analyze AI-generated code
- Identify security vulnerabilities, performance issues, and code quality problems
- Provide clear, actionable feedback in English
- Structure code reviews in a professional, systematic manner

## 📋 Features

- **Code Analysis Scripts**: Automated tools to scan Python code for common issues
- **Review Examples**: Real-world examples of AI-generated code reviews
- **Issue Classification**: Categorizes problems by severity (Critical, High, Medium, Low)
- **Detailed Explanations**: Clear reasoning behind each identified issue
- **Improvement Suggestions**: Specific, actionable recommendations

## 🛠️ Tech Stack

- **Language**: Python 3.11+
- **Libraries**: 
  - `ast` - Abstract Syntax Tree parsing
  - `re` - Pattern matching for security issues
  - `pytest` - Unit testing

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/seu-usuario/ai-code-review-sample.git
cd ai-code-review-sample

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 🚀 Usage

### Basic Code Review

```bash
python review_code.py examples/ai_generated_code.py
```

### Review with Detailed Output

```bash
python review_code.py examples/ai_generated_code.py --verbose
```

### Run Examples

```bash
# Review example AI-generated code
python examples/review_example.py

# Run unit tests
pytest tests/
```

## 📁 Project Structure

```
ai-code-review-sample/
├── src/
│   ├── __init__.py
│   ├── code_analyzer.py      # Main analysis engine
│   ├── security_scanner.py   # Security vulnerability detection
│   └── quality_reviewer.py   # Code quality assessment
├── examples/
│   ├── ai_generated_code.py  # Sample code with issues
│   └── review_example.py     # Example review output
├── tests/
│   ├── test_analyzer.py
│   └── test_security.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🔍 Review Format

Each code review follows this structure:

```
Issue: [Clear description of the problem]
Location: [File:Line or Function name]
Severity: [CRITICAL / HIGH / MEDIUM / LOW]
Suggestion: [Specific solution]
Reason: [Why this matters]
```

## 📝 Example Review

```python
# AI-Generated Code (with issues)
def get_user(user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return db.execute(query)
```

**Review Output:**

```
Issue: SQL Injection vulnerability
Location: get_user() - Line 2
Severity: CRITICAL
Suggestion: Use parameterized queries: 
    query = "SELECT * FROM users WHERE id = %s"
    return db.execute(query, (user_id,))
Reason: Direct string interpolation allows attackers to inject 
        malicious SQL, compromising database security.
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_security.py
```

## 📊 Categories of Issues Detected

- **Security**: SQL injection, XSS, exposed secrets, authentication flaws
- **Performance**: N+1 queries, inefficient algorithms, memory leaks
- **Code Quality**: Poor naming, missing error handling, code duplication
- **Best Practices**: SOLID violations, missing validation, lack of documentation

## 🤝 Contributing

This is a demonstration repository. Feel free to fork and adapt for your own use.

## 📄 License

MIT License - feel free to use this code for learning and demonstration purposes.

## 👤 Author

**Gabriel M. Maximo**
- Backend Developer
- AI Training Specialist
- Python • Node.js • Cloud

---

*This repository demonstrates professional code review practices and structured feedback for AI model training.*

