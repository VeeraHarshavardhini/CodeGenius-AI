from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import ast
from datetime import datetime
import os
from flask_cors import CORS
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Create app
app = Flask(__name__)
CORS(app)

app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'super-secret-key')

# GROQ API KEY
GROQ_API_KEY = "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"

# Initialize Groq client with new API key - try different initialization
try:
    # Try without any additional parameters
    client = Groq(api_key=GROQ_API_KEY)
    print("Groq client initialized successfully")
except TypeError as e:
    print(f"TypeError with Groq client: {e}")
    # Try with minimal parameters
    try:
        client = Groq(api_key=GROQ_API_KEY)
        print("Groq client initialized with minimal params")
    except Exception as e2:
        print(f"Still error: {e2}")
        client = None
except Exception as e:
    print(f"Other error initializing Groq client: {e}")
    client = None

# ---------------- AI CLASS ---------------- #

class CodeGeniusAI:
    def __init__(self):
        self.supported_languages = ['python', 'java', 'javascript', 'c', 'cpp']

    def generate_code(self, requirements, language='python'):
        try:
            if client is None:
                # Fallback mock response with better code generation
                req_lower = requirements.lower()
                
                # Hello World programs
                if "hello world" in req_lower or "hello" in req_lower:
                    if language == 'python':
                        return '''# Hello World Program in Python
print("Hello, World!")

# You can also use variables
message = "Hello, World!"
print(message)

# Or with user input
name = input("Enter your name: ")
print(f"Hello, {name}!")'''
                    elif language == 'java':
                        return '''// Hello World Program in Java
public class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}'''
                    elif language == 'javascript':
                        return '''// Hello World Program in JavaScript
console.log("Hello, World!");

// Or in browser
// alert("Hello, World!");'''
                    elif language == 'c':
                        return '''// Hello World Program in C
#include <stdio.h>

int main() {
    printf("Hello, World!\\n");
    return 0;
}'''
                    elif language == 'cpp':
                        return '''// Hello World Program in C++
#include <iostream>
using namespace std;

int main() {
    cout << "Hello, World!" << endl;
    return 0;
}'''
                
                # Binary Search
                elif "binary search" in req_lower or "search" in req_lower:
                    if language == 'python':
                        return '''# Binary Search Algorithm in Python
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

# Example usage
arr = [1, 3, 5, 7, 9, 11, 13, 15]
target = 7
result = binary_search(arr, target)
print(f"Element found at index: {result}")'''
                    elif language == 'java':
                        return '''// Binary Search Algorithm in Java
public class BinarySearch {
    public static int binarySearch(int[] arr, int target) {
        int left = 0, right = arr.length - 1;
        
        while (left <= right) {
            int mid = left + (right - left) / 2;
            
            if (arr[mid] == target) {
                return mid;
            } else if (arr[mid] < target) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        
        return -1;
    }
    
    public static void main(String[] args) {
        int[] arr = {1, 3, 5, 7, 9, 11, 13, 15};
        int target = 7;
        int result = binarySearch(arr, target);
        System.out.println("Element found at index: " + result);
    }
}'''
                
                # Calculator
                elif "calculator" in req_lower or "calculate" in req_lower:
                    if language == 'python':
                        return '''# Simple Calculator in Python
def calculator():
    print("Simple Calculator")
    print("1. Addition")
    print("2. Subtraction") 
    print("3. Multiplication")
    print("4. Division")
    
    choice = input("Enter choice (1/2/3/4): ")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    
    if choice == '1':
        result = num1 + num2
    elif choice == '2':
        result = num1 - num2
    elif choice == '3':
        result = num1 * num2
    elif choice == '4':
        if num2 != 0:
            result = num1 / num2
        else:
            return "Error: Division by zero"
    else:
        return "Invalid choice"
    
    return f"Result: {result}"

# Run calculator
print(calculator())'''
                
                # Factorial
                elif "factorial" in req_lower:
                    if language == 'python':
                        return '''# Factorial Program in Python
def factorial(n):
    if n < 0:
        return "Factorial not defined for negative numbers"
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Iterative approach
def factorial_iterative(n):
    if n < 0:
        return "Factorial not defined for negative numbers"
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Example usage
num = 5
print(f"Factorial of {num} (recursive): {factorial(num)}")
print(f"Factorial of {num} (iterative): {factorial_iterative(num)}")'''
                
                # Default response for other requests
                else:
                    if language == 'python':
                        return f'''# {language.title()} Program for: {requirements}
# (This is a mock response - API client not available)

def main():
    """
    Main function to handle the request: {requirements}
    """
    print("Program for: {requirements}")
    # Add your logic here
    pass

if __name__ == "__main__":
    main()'''
                    else:
                        return f'''// {language.title()} Program for: {requirements}
// (This is a mock response - API client not available)

public class Main {{
    public static void main(String[] args) {{
        System.out.println("Program for: {requirements}");
        // Add your logic here
    }}
}}'''
            
            prompt = f"Write only {language} code for: {requirements}"

            response = client.chat.completions.create(
                messages=[
                    {"role": "system", "content": f"You are a professional {language} programmer."},
                    {"role": "user", "content": prompt}
                ],
                model="llama-3.3-70b-versatile",
                max_tokens=1024,
                temperature=0.7
            )

            code = response.choices[0].message.content
            code = code.replace("```python", "").replace("```", "")

            return code.strip()

        except Exception as e:
            print("ERROR:", e)
            return f"# Error generating code: {e}\nprint('Hello, World!')"

    def explain_code(self, code, language='python'):
        try:
            lines = code.split('\n')
            explanations = []

            for i, line in enumerate(lines, 1):
                if not line.strip():
                    continue

                try:
                    response = client.chat.completions.create(
                        messages=[
                            {
                                "role": "system",
                                "content": "Explain code in VERY SIMPLE words (2-3 lines only). Also tell WHY it is used."
                            },
                            {
                                "role": "user",
                                "content": f"Explain this line: {line}"
                            }
                        ],
                        model="llama-3.1-8b-instant"
                    )

                    explanation = response.choices[0].message.content.strip()

                except Exception as e:
                    explanation = "Explanation not available"

                explanations.append({
                    "line_number": i,
                    "code": line,
                    "explanation": explanation
                })

            return explanations

        except:
            return []
        
    def detect_bugs(self, code, language='python'):
        try:
            response = client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a strict code debugger. Return ONLY JSON."
                    },
                    {
                        "role": "user",
                        "content": f"""
    Find bugs in this {language} code.

    Code:
    {code}

    Return strictly in this format:
    {{
    "bugs": [
        {{
        "type": "Error type",
        "line": number,
        "message": "what is wrong",
        "suggestion": "fix"
        }}
    ],
    "suggestions": ["improvement1", "improvement2"]
    }}
    """
                    }
                ],
                model="llama-3.1-8b-instant"
            )

            import json
            result = response.choices[0].message.content.strip()

            try:
                return json.loads(result)
            except:
                return {
                    "bugs": [],
                    "suggestions": [result]
                }

        except Exception as e:
            return {
                "bugs": [],
                "suggestions": [str(e)]
            }
    
    def optimize_code(self, code, language='python'):
        try:
            response = client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a code optimizer. Be clear and short."
                    },
                    {
                        "role": "user",
                        "content": f"""
    Optimize this {language} code.

    Code:
    {code}

    Give:
    1. Short improvements
    2. Optimized code
    """
                    }
                ],
                model="llama-3.1-8b-instant"
            )

            result = response.choices[0].message.content.strip()

            return [{
                "type": "Optimization",
                "suggestion": result,
                "example": "Improved code above"
            }]

        except Exception as e:
            return [{
                "type": "Error",
                "suggestion": str(e),
                "example": ""
            }]
            
    def calculate_quality_score(self, code, language='python'):
        return {
            'score': 85,
            'feedback': ['Good code'],
            'grade': 'B'
        }

    def generate_mini_project(self, topic, language='python'):
        try:
            response = client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "You are a project generator."},
                    {"role": "user", "content": f"""
    Create a mini project in {language}.

    Topic: {topic}

    Give:
    - Project name
    - Description
    - Files with code
    """}
                ],
                model="llama-3.1-8b-instant"
            )

            return {
                "name": topic,
                "description": "AI generated project",
                "files": [
                    {
                        "name": "project.txt",
                        "content": response.choices[0].message.content
                    }
                ]
            }

        except Exception as e:
            return {
                "name": topic,
                "description": "Error",
                "files": [{"name": "error.txt", "content": str(e)}]
            }
# Initialize AI
ai = CodeGeniusAI()

# ---------------- ROUTES ---------------- #

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/try')
def try_now():
    return render_template('try.html')

@app.route('/features')
def features():
    return render_template('features.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Simple validation (in production, use proper authentication)
        if email and password:
            session['user_email'] = email
            session['logged_in'] = True
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error='Please enter both email and password')
    
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        firstname = request.form.get('firstname')
        lastname = request.form.get('lastname')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Simple validation
        if not all([firstname, lastname, email, password, confirm_password]):
            return render_template('signup.html', error='Please fill in all fields')
        
        if password != confirm_password:
            return render_template('signup.html', error='Passwords do not match')
        
        if len(password) < 6:
            return render_template('signup.html', error='Password must be at least 6 characters long')
        
        # In production, save to database
        session['user_email'] = email
        session['user_name'] = f"{firstname} {lastname}"
        session['logged_in'] = True
        
        return render_template('signup.html', success='Account created successfully! You can now login.')
    
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))                                                    

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    code = ai.generate_code(data.get('requirements'), data.get('language'))

    return jsonify({
        'code': code,
        'time': datetime.now().isoformat()
    })

@app.route('/explain', methods=['POST'])
def explain():
    data = request.get_json()
    
    explanations = ai.explain_code(
        data.get('code'),
        data.get('language')
    )

    return jsonify({
        "explanations": explanations
    })

@app.route('/detect_bugs', methods=['POST'])
def bugs():
    data = request.get_json()
    return jsonify(ai.detect_bugs(data.get('code'), data.get('language')))

@app.route('/optimize', methods=['POST'])
def optimize():
    data = request.get_json()
    return jsonify({
        'optimizations': ai.optimize_code(data.get('code'), data.get('language'))
    })

@app.route('/quality_score', methods=['POST'])
def quality():
    data = request.get_json()
    return jsonify(ai.calculate_quality_score(data.get('code'), data.get('language')))

@app.route('/mini_project', methods=['POST'])
def project():
    data = request.get_json()
    return jsonify(ai.generate_mini_project(data.get('topic'), data.get('language')))

# ---------------- RUN ---------------- #

if __name__ == '__main__':
    app.run(debug=True)