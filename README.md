```markdown
# CONSOLE

## Project Title
CONSOLE : cs

## Description
This is a command-line tool that leverages llm to interpret user input and suggest single-line commands or text. It provides an interactive interface for the user to review the AI's suggestion and confirm its execution, adding a safety layer before running potentially system-modifying commands.

## Features
- **AI-Powered Suggestions:** Utilizes Google's Gemini-2.5-flash model to generate commands or short text based on natural language input.
- **Interactive CLI:** Engages the user with prompts and choices using `InquirerPy`.
- **Safety Confirmation:** Requires user approval before executing any AI-generated command.
- **Environment Variable Support:** Manages the Google API key securely via a `.env` file.

## Installation
1.  **Prerequisites:** Ensure you have Python 3.8+ installed.
2.  **Install Dependencies:**
    ```bash
    pip install google-generativeai python-dotenv InquirerPy
    ```
3.  **API Key Setup:**
    Create a file named `.env` in the same directory as `index.py` and add your Google Generative AI API key:
    ```
    GOOGLE_API_KEY=YOUR_API_KEY_HERE
    ```
    Replace `YOUR_API_KEY_HERE` with your actual API key obtained from [Google AI Studio](https://aistudio.google.com/app/apikey).

## Usage
1.  Run the script from your terminal:
    ```bash
    python index.py
    ```
2.  You will be prompted to enter your query:
    ```
    > How do I list all files in the current directory?
    ```
3.  The AI will process your request and generate a command. You will then be asked to confirm its execution:
    ```
    ----------------------------------
    Using :  ls -F
    > verdict  (Use arrow keys)
    > continue
    cancel
    ```
4.  Select `> continue` to execute the command or `cancel` to abort.

## Dependencies
-   `google-generativeai`
-   `python-dotenv`
-   `InquirerPy`

## Important Notes
-   Always review the AI-generated command carefully before choosing to `continue` its execution. Running unknown or malicious commands can have unintended consequences on your system.
-   The AI is configured to provide single-line code or short words, but its output should still be treated with caution.
```
