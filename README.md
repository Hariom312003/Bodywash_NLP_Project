# Bodywash NLP Multi-Label Classification with an LLM

> **Note:** Groq retired `llama-3.1-8b-instant` on 16 August 2026. The script now uses `openai/gpt-oss-20b`, Groq's recommended replacement. The predictions committed in `output/` come from the original LLaMA 3.1 run.

## 📌 Project Overview

This project implements a **Large Language Model (LLM)-based multi-label Natural Language Processing (NLP) classification system** for mapping bodywash product descriptions and reviews to predefined **Level-1 factors**.

The project uses the **`openai/gpt-oss-20b`** model (originally `llama-3.1-8b-instant`) via **Groq Cloud API** and applies **prompt engineering** to perform semantic multi-label classification without traditional model training.

The main goal is to automatically classify product-related textual data into relevant business factors such as:

- Fragrance
- Skin Care
- Product Safety
- Packaging
- Brand Value
- Price
- Cleansing
- Feel / Finish
- Accessibility
- and more.

This project demonstrates a modern **LLM-powered NLP pipeline** including:

- Prompt Engineering
- Multi-Label Classification
- API Integration
- Batch Inference
- Output Cleaning & Validation
- Rate Limit Handling
- Production-Style Pipeline Design

---

# 🧠 Problem Statement

The objective of this project is to classify bodywash product items into one or more predefined **Level-1 factors** using Natural Language Processing.

Each product description/review may belong to multiple categories simultaneously.

Example:

| Core Item | Predicted Factors |
|---|---|
| "Absolutely love the fragrance and texture" | Fragrance, Product Texture |
| "Affordable and easy to find" | Price, Accessibility |
| "Leaves my skin smooth and soft" | Skin Care, Feel / Finish |

This makes the problem a:

> **Multi-Label Text Classification Problem**

---

# 📂 Dataset Description

The project uses two Excel datasets.

---

## 1️⃣ Training Dataset (`bodywash-train.xlsx`)

Contains:

- `Core Item` → Product text/review
- `Level 1 Factors` → Associated labels

Example:

| Core Item | Level 1 Factors |
|---|---|
| "I love the fragrance" | Fragrance |
| "Very affordable and easy to find" | Price, Accessibility |

Purpose:
- Understand label patterns
- Extract classification categories
- Design prompt constraints

---

## 2️⃣ Test Dataset (`bodywash-test.xlsx`)

Contains:

- `Core Item` only

Goal:
- Predict all associated Level-1 factors.

Final output is generated as:

```text
output/bodywash-test-predicted.xlsx
```

---

# 🏷️ Level-1 Factors

The classification system uses the following predefined labels:

```text
Accessibility
Brand Accountability
Brand For Me
Brand Value
Cleansing
Companion Approval
Convenience
Efficacy
Feel / Finish
Fragrance
Packaging
Price
Product Safety
Product Texture
Skin Care
Skin Texture Improvement
```

The LLM is strictly restricted to predict only from these labels.

---

# 🚀 Model Used

## `openai/gpt-oss-20b`

Platform:
- Groq Cloud API

Why this model was selected:

- Fast inference speed
- Strong NLP understanding
- Excellent instruction-following capability
- Supports zero-shot and few-shot learning
- Suitable for classification and tagging tasks
- No model training required
- Production-ready API integration

---

# ❌ Why BERT Was Not Used

BERT was intentionally avoided because:

- The assignment explicitly restricted its usage
- BERT requires preprocessing and training
- LLMs provide stronger semantic understanding
- Prompt-based learning is more flexible and scalable
- Faster implementation and deployment

---

# 🏗️ System Architecture

```text
Training Dataset
        ↓
Extract Level-1 Factors
        ↓
Prompt Engineering
        ↓
Groq API (gpt-oss-20b)
        ↓
Multi-Label Prediction
        ↓
Output Cleaning & Validation
        ↓
Excel Output Generation
```

---

# 🧾 Prompt Engineering

Prompt engineering is the core component of this project.

The prompt:
- Defines allowed labels
- Provides strict formatting rules
- Includes few-shot examples
- Restricts hallucinated outputs
- Enables multi-label predictions

Example Prompt:

```text
You are an NLP expert performing multi-label classification.

Allowed Level 1 Factors:
...

Rules:
- Choose only from allowed labels
- Multiple labels may apply
- Return comma-separated labels
- Do not explain
```

---

# ⚙️ Project Workflow

## Step 1: Load Datasets

Using Pandas:
- Training dataset is loaded
- Test dataset is loaded

---

## Step 2: Extract Labels

Unique Level-1 factors are dynamically extracted from the training dataset.

This creates the valid label vocabulary.

---

## Step 3: Build Prompt

A structured prompt is generated for each test item.

---

## Step 4: API Inference

Each item is sent to:
- Groq Cloud API
- Using `openai/gpt-oss-20b`

Predictions are returned in text format.

---

## Step 5: Multi-Label Prediction

The LLM predicts one or more labels.

Example:

```text
Fragrance, Product Texture, Feel / Finish
```

---

## Step 6: Output Cleaning

Post-processing removes:
- Invalid labels
- Formatting issues
- Hallucinated categories

---

## Step 7: Save Results

Final predictions are saved as:

```text
output/bodywash-test-predicted.xlsx
```

---

# 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data handling |
| Requests | API communication |
| Groq API | LLM inference |
| Excel | Input/output handling |
| Git & GitHub | Version control |

---

# 📁 Project Structure

```text
Bodywash_NLP_Project/
│
├── code/
│   └── bodywash_llm_classifier.py
│
├── data/
│   ├── bodywash-train.xlsx
│   └── bodywash-test.xlsx
│
├── output/
│   └── bodywash-test-predicted.xlsx
│
├── docs/
│   ├── QnA_Document.pdf
│   └── Explanation_Document.pdf
│
├── resume/
│   └── Hariom_Resume.pdf
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🔐 API Security

The project uses environment variables for API key management.

Example:

```python
import os
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
```

This prevents accidental exposure of API keys on GitHub.

---

# ⏱️ Rate Limit Handling

Groq imposes request-per-minute limits.

The pipeline includes:
- Retry logic
- Request throttling
- Delay handling
- Graceful error management

This ensures stable batch inference.

---

# 📊 Output Validation

The output pipeline validates:
- Label correctness
- Multi-label formatting
- Semantic consistency
- Allowed label compliance

Invalid predictions are automatically removed.

---

# 📈 Sample Output

| Core Item | Predicted Factors |
|---|---|
| "Cremo is by far the best!" | Brand Value, Brand For Me |
| "Great fragrance and texture" | Fragrance, Product Texture |
| "Affordable and easy to find" | Price, Accessibility |

---

# 🎯 Key Features

✅ Multi-label NLP classification  
✅ LLM-powered inference  
✅ Prompt engineering  
✅ Zero-shot / Few-shot learning  
✅ Groq API integration  
✅ Batch prediction pipeline  
✅ Output normalization  
✅ Rate-limit handling  
✅ Production-ready implementation  

---

# ⚡ How to Run

## 1️⃣ Clone Repository

```bash
git clone https://github.com/Hariom312003/Bodywash_NLP_Project.git
cd Bodywash_NLP_Project
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Set Groq API Key

### Linux / Mac

```bash
export GROQ_API_KEY="your_api_key"
```

### Windows

```bash
set GROQ_API_KEY=your_api_key
```

---

## 4️⃣ Run Project

```bash
python code/bodywash_llm_classifier.py
```

---

# 📤 Output

Final predictions are saved as:

```text
output/bodywash-test-predicted.xlsx
```

---

# 🔥 Challenges Faced

## 1. Model Deprecation

Several Groq models became deprecated during development.

### Solution
Migrated to `llama-3.1-8b-instant`, and after its retirement to:
```text
openai/gpt-oss-20b
```

---

## 2. API Rate Limits

### Solution
- Retry mechanism
- Delayed requests
- Graceful error handling

---

## 3. Hallucinated Labels

### Solution
- Strict prompt constraints
- Output cleaning logic

---

# 🧪 Future Improvements

- Fine-tuning open-source LLMs
- Building Streamlit dashboard
- Real-time inference API
- Confidence score estimation
- Vector database integration
- Retrieval-Augmented Generation (RAG)

---

# 📚 Learning Outcomes

This project helped develop practical skills in:

- NLP
- LLM Integration
- Prompt Engineering
- API Handling
- Multi-Label Classification
- GitHub Project Management
- Production Pipeline Design

---

# 👨‍💻 Author

**Hariom Gupta**  
M.Tech IT  

GitHub:
https://github.com/Hariom312003

---

# ⭐ Final Note

This project demonstrates a modern industry-style approach to NLP classification using Large Language Models. It combines prompt engineering, scalable API inference, and robust output validation into a production-ready multi-label classification system.
