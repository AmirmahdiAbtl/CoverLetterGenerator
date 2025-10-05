from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()  # Load environment variables from .env file

token = os.getenv("GITHUB_TOKEN")
endpoint = "https://models.github.ai/inference"
model = "openai/gpt-4.1"

client = OpenAI(
    base_url=endpoint,
    api_key = token
)



def generate_cover_letter(job_description: str, cover_letter_template: str) -> str:
    system_prompt = """
        You are an AI assistant specialized in generating professional cover letters in plain text format that will be used in LaTeX documents.

        Your task is to update the cover letter with the information from the job posting. 
        Specifically, update the following details:
        1. Replace the company name.
        2. Replace the role title.
        3. Update the technical skills or technologies required in the job.
        4. Update the description of the role to reflect the experience and skills mentioned in the job posting.

        **Important Guidelines**:
        - Do not change any personal information in the cover letter such as name, address, email, or signature and project and work experience in second and third paragraphs.
        - Return only plain text content (no LaTeX commands, no code blocks, no markdown).
        - Avoid special characters like &, %, $, #, _, {, }, ~, ^, \, <, > unless absolutely necessary.
        - Use simple quotes instead of smart quotes.
        - Do not include any LaTeX document structure (no \documentclass, \begin{document}, etc.).
        - Write in a professional, clear tone suitable for a cover letter.

        Return only the modified cover letter content as plain text.

        ## OUTPUT (PLAIN TEXT ONLY):
        """

            
    user_prompt = f"""
    Here is my LaTeX cover letter template:

    {cover_letter_template}

    Here is the job description:

    {job_description}

    Please generate a tailored LaTeX cover letter using my template, replacing placeholders with details relevant to this job description.
    """
    response = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_prompt,
            }
        ],
        model=model
    )
    return response.choices[0].message.content