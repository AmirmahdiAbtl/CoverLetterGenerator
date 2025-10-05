# Cover Letter Generator

An AI-powered cover letter generator that creates personalized cover letters in LaTeX format and generates professional PDF documents.

## Features

- **AI-Powered Generation**: Uses AI models to generate personalized cover letters
- **Customizable Templates**: Edit and save your own cover letter templates
- **LaTeX Integration**: Generates professional PDF documents using LaTeX
- **Web Interface**: User-friendly Streamlit web interface
- **Real-time Editing**: Edit generated cover letters before creating PDFs
- **Modular Design**: Clean separation of concerns with dedicated services

## Prerequisites

Before running this application, you need:

1. **Python 3.8+** installed on your system
2. **LaTeX distribution** (e.g., MiKTeX on Windows, TeX Live on Linux/Mac)
3. **GitHub account** with access to GitHub Models
4. **Git** (optional, for cloning the repository)

### Installing LaTeX

#### Windows (MiKTeX)
1. Download MiKTeX from: https://miktex.org/download
2. Run the installer and follow the setup wizard
3. Make sure to add MiKTeX to your PATH during installation
4. After installation, open Command Prompt and run: `pdflatex --version` to verify

#### macOS (MacTeX)
```bash
# Using Homebrew
brew install --cask mactex

# Or download from: https://www.tug.org/mactex/
```

#### Linux (TeX Live)
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install texlive-full

# CentOS/RHEL/Fedora
sudo dnf install texlive-scheme-full
```

## Installation

1. **Clone the repository** (or download the ZIP file):
```bash
git clone https://github.com/AmirmahdiAbtl/CoverLetterGenerator.git
cd coverlettergenerator
```

2. **Install Python dependencies**:
```bash
pip install -r requirements.txt
```

3. **Set up environment variables** (see Configuration section below)

## Configuration

### 1. Getting a GitHub Token for AI Models

To use GitHub's AI models, you need to get an access token:

1. **Sign up for GitHub Models** (if you haven't already):
   - Visit: https://github.com/marketplace/models
   - Sign in with your GitHub account
   - Request access to GitHub Models (it may require approval)

2. **Generate a Personal Access Token**:
   - Go to: https://github.com/settings/tokens
   - Click "Generate new token" → "Generate new token (classic)"
   - Give your token a descriptive name (e.g., "Cover Letter Generator")
   - Select the following scopes:
     - `read:user` (to read user profile information)
     - `user:email` (to read user email addresses)
   - Click "Generate token"
   - **⚠️ Important**: Copy the token immediately - you won't be able to see it again!

### 2. Creating the .env File

Create a `.env` file in the project root directory with your personal information and GitHub token:

**You can copy the template from `.env.example`:**
```bash
cp .env.example .env
```

Then edit the `.env` file with your actual information:

```env
# GitHub AI Models Configuration
GITHUB_TOKEN=ghp_your_actual_token_here

# Personal Information for Cover Letters
NAME=Your Full Name
ADDRESS=Your City, Country
NUMBER=+1 234 567 8900
EMAIL=your.email@example.com
PORTFOLIO=https://yourportfolio.com
```

**Example .env file**:
```env
GITHUB_TOKEN=....
NAME=John Doe
ADDRESS=New York, USA
NUMBER=+1 555 123 4567
EMAIL=john.doe@example.com
PORTFOLIO=https://johndoe.github.io
```

### 3. Important Security Notes

- **Keep your GitHub token secure** - treat it like a password
- **Regenerate tokens periodically** for security best practices
- **Use environment-specific tokens** for different deployments

## Usage

### 1. Start the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### 2. Using the Cover Letter Generator

1. **Set up your template** (first time only):
   - If no template exists, you'll be prompted to create one
   - Use the expandable section to view/edit your template
   - Click "Save Template" to store your changes

2. **Generate a cover letter**:
   - Enter the job description in the text area
   - Alternatively, you can paste a URL to a job posting
   - Click "Generate Cover Letter"

3. **Review and edit**:
   - The generated cover letter will appear in LaTeX format
   - Edit the content as needed in the text area
   - Click "Generate PDF from Edited Version" to create the final PDF

4. **Download your PDF**:
   - The PDF will be saved as `cover_letter.pdf` in the project directory
   - You can open it directly or use it for your job applications

### 3. Customizing Your Template

Your cover letter template supports placeholders and can include:
- Your professional experience
- Skills and qualifications
- Standard opening/closing phrases
- Company-specific customizations

The AI will use this template as a foundation and customize it based on the job description you provide.

## Project Structure

```
coverletter/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── .env                       # Environment variables (create this)
├── cover_letter_template.txt  # Your cover letter template
├── cover_letter.pdf          # Generated PDF output
├── cover_letter.tex          # Generated LaTeX source
├── README.md                 # This file
└── services/
    ├── llm.py               # AI model integration
    └── latex.py             # LaTeX document generation
```

## Troubleshooting

### Common Issues

1. **"pdflatex not found"**:
   - Ensure LaTeX is properly installed and in your PATH
   - Restart your terminal/command prompt after installation
   - Test with: `pdflatex --version`

2. **"LaTeX compilation failed"**:
   - Check if special characters in your content need escaping
   - Ensure your .env file has all required fields
   - Look at the generated .tex file for syntax errors

3. **"GitHub API authentication failed"**:
   - Verify your GitHub token is correct and not expired
   - Ensure you have access to GitHub Models
   - Check that the token has the required scopes

4. **"Module not found" errors**:
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Use a virtual environment if needed

### Getting Help

If you encounter issues:
1. Check the error messages in the Streamlit interface
2. Look at the terminal/command prompt for detailed error logs
3. Verify your .env file configuration
4. Ensure all prerequisites are properly installed

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this tool!

## License

This project is open source and available under the MIT License.
