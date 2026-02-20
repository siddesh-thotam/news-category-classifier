# 📰 News Category Classifier

A Machine Learning project that classifies news articles into categories using NLP techniques.

---

## 📌 Categories

- 🌍 World
- ⚽ Sports
- 💼 Business
- 💻 Sci/Tech

---

## 🚀 Model Details

- Text Cleaning & Preprocessing
- TF-IDF Vectorization (Unigrams + Bigrams)
- Logistic Regression Classifier
- Accuracy: **91%**

---

## 📊 Confusion Matrix

The model performs strongly across all categories with minor confusion between Business and Sci/Tech.

---

## 📂 Project Structure

```
news-category-classifier/
│
├── src/
│   ├── preprocess.py
│   ├── train.py
│   └── predict.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```
git clone https://github.com/siddesh-thotam/news-category-classifier.git
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## ▶️ How to Run

Train the model:

```
python src/train.py
```

Test the model:

```
python src/predict.py
```

---

## 🧠 Example Prediction

Input:
```
Apple launches new AI-powered iPhone
```

Output:
```
Sci/Tech
```

---


