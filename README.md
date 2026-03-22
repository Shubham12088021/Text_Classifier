# 📰 Text Classifier (Fake News Detection)

## 📌 Overview

This project is a **Machine Learning based web application** that detects whether a given news text is **Real or Fake**.

It uses Natural Language Processing (NLP) techniques and multiple ML algorithms to classify news articles with high accuracy.

---

## 🚀 Features

* 📝 Input news text and classify as Real or Fake
* 🤖 Multiple ML models (Logistic Regression, SVM, Naive Bayes, Random Forest)
* ⚡ Fast prediction using optimized Linear SVM
* 📊 Accuracy comparison between models
* 🌐 Interactive UI using Gradio
* 📈 TF-IDF based text vectorization

---

## 🛠️ Tech Stack

* Python 🐍
* Scikit-learn
* Pandas & NumPy
* Matplotlib
* TF-IDF Vectorizer (NLP)
* Gradio (Web Interface)

---

## 📂 Project Structure

```
text-classifier/
│
├── Fake.csv
├── True.csv
├── model.pkl
├── vectorizer.pkl
├── app.py / main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/text-classifier.git
cd text-classifier
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python app.py
```

Or if using Gradio:

```bash
python main.py
```

Then open the generated link in browser 🌐

---

## 📊 Model Details

* Text converted into numerical form using **TF-IDF Vectorizer**

* Dataset contains **Real and Fake news articles**

* Multiple models trained and compared:

  * Logistic Regression
  * Linear SVM (Best Performing 🚀)
  * Naive Bayes
  * Random Forest

* Best model selected based on accuracy

---

## 🧠 How It Works

1. Load dataset (Fake + Real news)
2. Preprocess and shuffle data
3. Convert text → TF-IDF vectors
4. Train multiple ML models
5. Select best model (Linear SVM)
6. Predict new input text

---

## 📦 Output Example

```
Input: "Breaking news about market crash..."
Output: 🚨 Fake News
```

---

## 💾 Saved Files

* `model.pkl` → Trained ML model
* `vectorizer.pkl` → TF-IDF transformer


---

## 👨‍💻 Author

**Shubham Maurya**

