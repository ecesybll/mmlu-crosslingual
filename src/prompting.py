import os
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

FEW_SHOT_EXAMPLES_EN = """
Q: What is the derivative of x²?
A: B

Q: What is the speed of light approximately?
A: C

Q: What does F = ma represent?
A: A
"""

FEW_SHOT_EXAMPLES_TR = """
S: x²'nin türevi nedir?
C: B

S: Işığın hızı yaklaşık nedir?
C: C

S: F = ma neyi temsil eder?
C: A
"""

def build_prompt(row, strategy, language="en"):
    question = row["question"]
    choices = row["choices"]
    choices_text = f"A) {choices[0]}\nB) {choices[1]}\nC) {choices[2]}\nD) {choices[3]}"

    if language == "en":
        task_desc = "Answer the following multiple choice question. Reply with only A, B, C, or D."
        question_block = f"Question: {question}\n{choices_text}\nAnswer:"
        if strategy == "zero_shot":
            return f"{task_desc}\n\n{question_block}"
        elif strategy == "few_shot":
            return f"{task_desc}\n\n{FEW_SHOT_EXAMPLES_EN}\n{question_block}"
        elif strategy == "cot":
            return f"{task_desc}\n\n{question_block} Let's think step by step."
    else:
        task_desc = "Aşağıdaki çoktan seçmeli soruyu cevaplayın. Sadece A, B, C veya D ile cevaplayın."
        question_block = f"Soru: {question}\n{choices_text}\nCevap:"
        if strategy == "zero_shot":
            return f"{task_desc}\n\n{question_block}"
        elif strategy == "few_shot":
            return f"{task_desc}\n\n{FEW_SHOT_EXAMPLES_TR}\n{question_block}"
        elif strategy == "cot":
            return f"{task_desc}\n\n{question_block} Adım adım düşünelim."

def query_model(prompt, max_retries=3):
    for attempt in range(max_retries):
        try:
            time.sleep(1)
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
                max_tokens=200
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"API hatası (deneme {attempt+1}): {e}")
            time.sleep(5)
    return None

def extract_answer(response_text):
    if response_text is None:
        return None
    for char in response_text.upper():
        if char in ["A", "B", "C", "D"]:
            return char
    return None