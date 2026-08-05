# SmartPriceAI – Mobile Phone Price Range Prediction

##  Project Overview

SmartPriceAI is a Machine Learning project that predicts the price range of a mobile phone based on its technical specifications. The model helps classify smartphones into different price categories using features such as RAM, battery power, camera quality, internal memory, screen dimensions, and more.

This project demonstrates the application of supervised machine learning techniques for classification problems and provides insights into the factors influencing smartphone pricing.

---

##  Objectives

- Predict the price range of a mobile phone.
- Analyze the impact of hardware specifications on pricing.
- Compare multiple machine learning classification algorithms.
- Deploy a user-friendly prediction interface.

---

##  Dataset Features

The dataset contains smartphone specifications such as:

- Battery Power
- RAM
- Internal Memory
- Mobile Weight
- Screen Height
- Screen Width
- Front Camera Resolution
- Primary Camera Resolution
- Number of Cores
- Clock Speed
- Talk Time
- 4G Support
- 3G Support
- Touch Screen Availability
- Wi-Fi Support

### Target Variable

Price Range Categories:

- 0 → Low Cost
- 1 → Medium Cost
- 2 → High Cost
- 3 → Premium Cost

---

##  Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn
- Streamlit
- Jupyter Notebook

---

##  Project Structure
``` Text
PhoneValuePredictor/
│
|- data/
│- mobile_price.csv
├── notebooks/
│ └── Cell_phone.ipynb
│ └── model.pkl
├── requirements.txt
├── README.md

```
---



## 🔍 Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Model Training
6. Model Evaluation
7. Prediction
8. Deployment

---

## 🤖 Models Evaluated

- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost
- Support Vector Machine (SVM)

---

## 📈 Evaluation Metrics

- Accuracy Score
- Precision
- Recall
- F1 Score
- Confusion Matrix

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/khanhuzaif348/PhoneValuePredictor.git
cd SmartPriceAI
