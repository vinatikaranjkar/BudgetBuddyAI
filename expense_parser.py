import os
import re
import json
import google.generativeai as genai
from dotenv import load_dotenv


load_dotenv()


genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)


model = genai.GenerativeModel(
    "gemini-1.5-flash"
)



def extract_expense(text):


    # -------- Amount Extraction --------

    numbers = re.findall(
        r'\d+',
        text
    )


    if numbers:
        amount = float(numbers[0])
    else:
        amount = 0



    # -------- Gemini Category Detection --------


    prompt = f"""

Classify this expense.

Categories:
Food
Travel
Shopping
Bills
Entertainment
Health
Others


Return only JSON:

{{
"category":"Food"
}}

Expense:
{text}

"""


    try:

        response = model.generate_content(
            prompt
        )


        result=response.text

        result=result.replace(
            "```json",
            ""
        )

        result=result.replace(
            "```",
            ""
        )


        data=json.loads(
            result.strip()
        )


        category=data["category"]



    except:


        text=text.lower()


        if "pizza" in text or "food" in text:
            category="Food"

        elif "shopping" in text:
            category="Shopping"

        elif "movie" in text:
            category="Entertainment"

        elif "bill" in text:
            category="Bills"

        elif "uber" in text or "travel" in text:
            category="Travel"

        else:
            category="Others"



    return amount,category