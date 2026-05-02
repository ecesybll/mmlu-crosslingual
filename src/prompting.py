from openai import OpenAI
import time

client = OpenAI(api_key="YOUR_API_KEY")  # .env ile sakla!

# ── Few-shot için örnek sorular (İngilizce) ──────────────────
FEW_SHOT_EXAMPLES_EN = """
Q: What is the derivative of x²?
A: 2x

Q: What is the speed of light?
A: Approximately 3×10⁸ m/s

Q: What is Newton's second law?
A: F = ma
"""

FEW_SHOT_EXAMPLES_TR = """
S: x²'nin türevi nedir?
C: 2x

S: Işığın hızı nedir?
C: Yaklaşık 3×10⁸ m/s

S: Newton'un ikinci yasası nedir?
C: F = ma
"""

def build_prompt(row, strategy, language="en"):
    """
    row: DataFrame satırı (question, choices, answer)
    strategy: 'zero_shot' | 'few_shot' | 'cot'
    language: 'en' | 'tr'
    """
    question = row["question"]
    choices = row["choices"]  # Liste: [A, B, C, D]
    
    # Şıkları formatla
    choices_text = "\n".join([
        f"A) {choices[0]}",
        f"B) {choices[1]}",
        f"C) {choices[2]}",
        f"D) {choices[3]}"
    ])
    
    if language == "en":
        task_desc = "Answer the following multiple choice question. Reply with only A, B, C, or D."
        question_block = f"Question: {question}\n{choices_text}\nAnswer:"
        
        if strategy == "zero_shot":
            return f"{task_desc}\n\n{question_block}"
        
        elif strategy == "few_shot":
            return f"{task_desc}\n\n{FEW_SHOT_EXAMPLES_EN}\n{question_block}"
        
        elif strategy == "cot":
            return f"{task_desc}\n\n{question_block} Let's think step by step."
    
    else:  # Turkish
        task_desc = "Aşağıdaki çoktan seçmeli soruyu cevaplayın. Sadece A, B, C veya D ile cevaplayın."
        question_block = f"Soru: {question}\n{choices_text}\nCevap:"
        
        if strategy == "zero_shot":
            return f"{task_desc}\n\n{question_block}"
        
        elif strategy == "few_shot":
            return f"{task_desc}\n\n{FEW_SHOT_EXAMPLES_TR}\n{question_block}"
        
        elif strategy == "cot":
            return f"{task_desc}\n\n{question_block} Adım adım düşünelim."

def query_model(prompt, model="gpt-4o-mini", max_retries=3):
    """OpenAI API'ye istek atar."""
    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
                max_tokens=200
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"API hatası (deneme {attempt+1}): {e}")
            time.sleep(2 ** attempt)  # Exponential backoff
    return None

def extract_answer(response_text):
    """Model cevabından A/B/C/D harfini çıkarır."""
    if response_text is None:
        return None
    for char in response_text.upper():
        if char in ["A", "B", "C", "D"]:
            return char
    return None