import sys
import os
import google.generativeai as genai
from dotenv import load_dotenv
import subprocess
import warnings
import shlex
from  InquirerPy import inquirer
########CONFIGS
warnings.filterwarnings("ignore")
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key,transport='rest')

#text=" ".join(sys.argv[1:])


def call_ai(txt):

    model=genai.GenerativeModel("gemini-2.5-flash")
    response=model.generate_content(txt)
    return response.text


prompt="""
You are a cli Chat Tool, That gives only and only code of single line or some words , the code u provide is directly run so dont give other codes ;

----------------
"""

def println():
    print("----------------------------------")


def safety_check(code):
    println()
    print("Using : ",code)
    options=inquirer.select(message="> verdict ",choices=["> continue","cancel"]).execute()
    return True if options=="> continue" else False
x=input("> ")
println()
prompt+=x
print("⏳🤖 Thinking...")
code=call_ai(prompt)
code=code.strip("`")


if safety_check(code):
    args=shlex.split(code)

    println()
    subprocess.run(args)
#results=subprocess.run....


