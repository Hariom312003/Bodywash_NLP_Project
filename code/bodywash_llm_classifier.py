import pandas as pd
import requests
import time
import os

# =====================================
# 1. PATH CONFIGURATION
# =====================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TRAIN_FILE = os.path.join(BASE_DIR, "data", "bodywash-train.xlsx")
TEST_FILE = os.path.join(BASE_DIR, "data", "bodywash-test.xlsx")
OUTPUT_FILE = os.path.join(BASE_DIR, "output", "bodywash-test-predicted.xlsx")

# =====================================
# 2. LOAD DATA
# =====================================
print("Loading datasets...")
train_df = pd.read_excel(TRAIN_FILE)
test_df = pd.read_excel(TEST_FILE)

# =====================================
# 3. EXTRACT LABELS
# =====================================
labels = sorted(train_df["Level 1 Factors"].dropna().unique())
label_text = ", ".join(labels)

print("\nDetected Level-1 Factors:")
for l in labels:
    print("-", l)

# =====================================
# 4. GROQ API CONFIG
# =====================================
GROQ_API_KEY="YOUR_GROQ_API_KEY"
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama-3.1-8b-instant"


HEADERS = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}
# =====================================
# 5. PROMPT TEMPLATE
# =====================================
def build_prompt(item):
    return f"""
You are an NLP expert performing multi-label classification.

Allowed Level 1 Factors:
{label_text}

Rules:
- Choose only from the allowed factors.
- Multiple factors may apply.
- Output must be a comma-separated list.
- Do not explain.

Examples:
Item: "I love the fragrance and smooth texture"
Output: Fragrance, Product Texture, Feel / Finish

Item: "Very affordable and easy to find"
Output: Price, Accessibility

Now classify this item:
Item: "{item}"
Output:
"""

# =====================================
# 6. CALL LLM
# =====================================
def classify_item(item, retries=3):
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "user", "content": build_prompt(item)}
        ],
        "temperature": 0
    }

    for attempt in range(retries):
        response = requests.post(GROQ_URL, headers=HEADERS, json=payload)

        # If success
        if response.status_code == 200:
            result = response.json()
            return result["choices"][0]["message"]["content"].strip()

        # If rate limit error
        elif response.status_code == 429:
            print("⚠️ Rate limit hit. Waiting 5 seconds before retry...")
            time.sleep(5)

        # Any other error
        else:
            print("API Error:", response.text)
            return "Error"

    return "Error"


# =====================================
# 7. RUN CLASSIFICATION
# =====================================
print("\nStarting classification...\n")
predictions = []

for i, row in test_df.iterrows():
    item = row["Core Item"]
    print(f"Processing {i+1}/{len(test_df)}")

    try:
        prediction = classify_item(item)
    except Exception as e:
        print("Error:", e)
        prediction = "Error"

    predictions.append(prediction)
    time.sleep(2)  # avoid API overload

test_df["Level 1 Factors"] = predictions

# =====================================
# 8. SAVE OUTPUT
# =====================================
test_df.to_excel(OUTPUT_FILE, index=False)

print("\nClassification finished!")
print(f"Predicted file saved at:\n{OUTPUT_FILE}")
