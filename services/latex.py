from pylatex.utils import NoEscape
from pylatex import Document, Section, Subsection, Command
import re
import subprocess
import os
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

ADDRESS = os.getenv("ADDRESS")
NUMBER = os.getenv("NUMBER")
NAME = os.getenv("NAME")
EMAIL = os.getenv("EMAIL")
PORTFOLIO = os.getenv("PORTFOLIO")

def clean_latex_text(text):
    """
    Clean and fix LaTeX text to ensure proper compilation
    """
    # Remove any code block markers that might be present
    text = re.sub(r'```latex\n?', '', text)
    text = re.sub(r'```\n?', '', text)
    
    # Fix common issues with quotes
    text = re.sub(r'"([^"]*)"', r'``\1\'\'', text)  # Replace "text" with ``text''
    text = re.sub(r"'([^']*)'", r'`\1\'', text)    # Replace 'text' with `text'
    
    # Handle special characters that need escaping, but preserve LaTeX commands
    # Only escape these characters when they're not part of LaTeX commands
    
    # Escape & when not part of \& 
    text = re.sub(r'(?<!\\)&', r'\\&', text)
    
    # Escape % when not already escaped
    text = re.sub(r'(?<!\\)%', r'\\%', text)
    
    # Escape $ when not part of math mode or already escaped
    text = re.sub(r'(?<!\\)\$(?![^$]*\$)', r'\\$', text)
    
    # Escape # when not already escaped
    text = re.sub(r'(?<!\\)#', r'\\#', text)
    
    # Escape _ when not already escaped or in math mode
    text = re.sub(r'(?<!\\)_(?![^$]*\$)', r'\\_', text)
    
    # Handle problematic URLs and email addresses
    # Find URLs and wrap them in \url{} if not already wrapped
    url_pattern = r'(?<!\\url\{)(?<!\\href\{)(https?://[^\s\}]+)'
    text = re.sub(url_pattern, r'\\url{\1}', text)
    
    # Clean up multiple spaces and newlines
    text = re.sub(r'\n\s*\n\s*\n', '\n\n', text)  # Max 2 consecutive newlines
    text = re.sub(r'[ \t]+', ' ', text)  # Multiple spaces to single space
    
    # Fix common LaTeX syntax issues
    text = text.replace('\\\\n', '\n')  # Fix escaped newlines
    text = text.replace('\\n', '\n')    # Fix literal \n
    
    # Ensure proper paragraph breaks
    text = re.sub(r'\n\n+', '\n\n', text)
    
    return text.strip()

def create_pdf_from_latex(latex_code, output_filename):
    # Write the LaTeX code to a file
    tex_filename = f"{output_filename}.tex"
    with open(tex_filename, 'w', encoding='utf-8') as f:
        f.write(latex_code)
    
    try:
        # Run pdflatex to generate PDF
        result = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", tex_filename], 
            check=True, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE,
            cwd=os.getcwd()
        )
        print(f"PDF generated successfully: {output_filename}.pdf")
        
        # Clean up auxiliary files
        aux_extensions = ['.aux', '.log', '.out']
        for ext in aux_extensions:
            aux_file = f"{output_filename}{ext}"
            if os.path.exists(aux_file):
                try:
                    os.remove(aux_file)
                except:
                    pass  # Ignore cleanup errors
                    
    except subprocess.CalledProcessError as e:
        error_msg = e.stderr.decode() if e.stderr else "Unknown LaTeX error"
        print(f"Error during PDF generation: {error_msg}")
        
        # Try to read the log file for more details
        log_file = f"{output_filename}.log"
        if os.path.exists(log_file):
            try:
                with open(log_file, 'r', encoding='utf-8', errors='ignore') as f:
                    log_content = f.read()
                    # Look for error lines
                    error_lines = [line for line in log_content.split('\n') if 'Error' in line or '!' in line]
                    if error_lines:
                        error_msg += f"\nLaTeX errors found:\n" + "\n".join(error_lines[:5])
            except:
                pass
        
        raise Exception(f"LaTeX compilation failed: {error_msg}")
    except FileNotFoundError:
        raise Exception("pdflatex not found. Please ensure LaTeX is installed and pdflatex is in your PATH.")
    
def generate_latex_document(content, output_filename="cover_letter"):
    latex_code = clean_latex_text(content)
    
    # Provide default values if environment variables are not set
    name = NAME or "Your Name"
    address = ADDRESS or "Your Address"
    number = NUMBER or "Your Phone"
    email = EMAIL or "your.email@example.com"
    portfolio = PORTFOLIO or "your.portfolio.url"

    latex_document = rf"""\documentclass{{letter}}
\usepackage[utf8]{{inputenc}}
\usepackage[T1]{{fontenc}}
\usepackage{{hyperref}}
\usepackage[margin=1in, top=1in]{{geometry}}

\signature{{{name}}}
\address{{{address} \\ {number} \\ \href{{mailto:{email}}}{{{email}}} \\ \href{{{portfolio}}}{{{portfolio}}}}}

\begin{{document}}

\begin{{letter}}{{}}
\opening{{Dear Hiring Manager,}}

{latex_code}

\closing{{Sincerely,}}

\end{{letter}}

\end{{document}}"""
    create_pdf_from_latex(latex_document, output_filename)