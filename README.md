# CodeGenius AI - Smart Programming Assistant 🤖💻

An intelligent programming assistant developed using Agentic AI to automatically generate programming code based on user requirements. The system analyzes the user's problem statement and produces accurate code solutions in multiple programming languages.

## 🌟 Features

### Core Features
- **Code Generation** - Automatically generate code based on user requirements
- **Code Explanation** - Line-by-line explanations of generated code
- **Bug Detection** - Identify errors and suggest corrected versions
- **Code Optimization** - Improve program performance with AI suggestions
- **Quality Score** - Analyze code quality with readability and efficiency metrics

### Learning Features
- **Beginner Friendly Mode** - Simplified explanations for beginners
- **Learning Mode** - Educational explanations and examples
- **Example Generator** - Generate sample inputs and outputs
- **Mini Project Generator** - Create complete small project structures

### Supported Languages
- Python 🐍
- Java ☕
- JavaScript 🟨
- C/C++ ⚙️

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd CodeGenuisAI
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:5000`

## 🎯 How to Use

### 1. Generate Code
1. Go to the "Generate Code" tab
2. Describe your requirements in plain English
3. Select your preferred programming language
4. Click "Generate Code" to get your solution

### 2. Explain Code
1. Switch to the "Explain Code" tab
2. Paste your code in the input area
3. Select the programming language
4. Click "Explain Code" for line-by-line analysis

### 3. Debug Code
1. Use the "Debug Code" tab
2. Paste your code that might have bugs
3. Select the programming language
4. Click "Detect Bugs" to find issues and suggestions

### 4. Optimize Code
1. Navigate to the "Optimize" tab
2. Paste your code for optimization
3. Select the programming language
4. Choose "Optimize" for performance suggestions or "Quality Score" for code analysis

### 5. Generate Mini Projects
1. Go to the "Mini Project" tab
2. Enter a project topic (e.g., "Calculator", "Todo App")
3. Select the programming language
4. Click "Generate Project" to get a complete project structure

## 🔧 Configuration

### OpenAI Integration (Optional)
For enhanced AI capabilities, you can integrate OpenAI API:

1. Get your OpenAI API key from [OpenAI Platform](https://platform.openai.com/)
2. Update the `app.py` file:
   ```python
   openai.api_key = 'your-openai-api-key-here'
   ```
3. Uncomment and modify the AI integration functions

### Customization
- Modify the `code_templates` in `CodeGeniusAI` class to add more templates
- Extend the `_analyze_line` method for better code explanations
- Add more optimization rules in the `optimize_code` method

## 📁 Project Structure

```
CodeGenuisAI/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── templates/
    └── index.html        # Main HTML template with modern UI
```

## 🎨 UI Features

- **Modern Dark Theme** - Eye-friendly dark interface with gradient accents
- **Responsive Design** - Works perfectly on desktop, tablet, and mobile
- **Interactive Tabs** - Organized interface for different features
- **Syntax Highlighting** - Code display with proper syntax highlighting
- **Loading Animations** - Visual feedback during AI processing
- **Copy & Download** - Easy code sharing and saving options
- **Floating Animations** - Subtle background animations for visual appeal

## 🔍 Code Analysis Features

### Bug Detection
- Syntax error detection
- Logical error identification
- Best practices violations
- Security vulnerability checks

### Code Quality Metrics
- Code readability score
- Complexity analysis
- Performance optimization suggestions
- Documentation completeness

### Optimization Suggestions
- Loop optimization
- Memory usage improvements
- Algorithm efficiency
- Code structure improvements

## 🌐 Browser Compatibility

- Chrome 80+
- Firefox 75+
- Safari 13+
- Edge 80+

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Examples

### Code Generation Example
**Input:** "Create a function that calculates factorial of a number"
**Output (Python):**
```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```

### Bug Detection Example
**Input:** 
```python
def add(a, b)
    return a + b
```
**Output:** "Syntax Error: Missing colon in function definition"

### Optimization Example
**Input:**
```python
for i in range(len(items)):
    print(items[i])
```
**Output:** "Use enumerate() instead of range(len()) for better readability"

## 🆘 Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Try a different port
   python app.py --port 5001
   ```

2. **Module not found**
   ```bash
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

3. **Template not found**
   - Ensure `templates/index.html` exists
   - Check file permissions

### Performance Tips
- Use a virtual environment for better dependency management
- For production, use a WSGI server like Gunicorn
- Consider using Redis for caching in production

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Flask framework for the web backend
- Bootstrap for responsive UI components
- Prism.js for syntax highlighting
- Font Awesome for beautiful icons

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Search existing issues (if on GitHub)
3. Create a new issue with detailed information
4. Include your OS, Python version, and error messages

---

**CodeGenius AI** - Enhancing software development, learning, and productivity in programming with AI 🚀

Built with ❤️ for developers worldwide.
