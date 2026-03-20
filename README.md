# 🚀 AI Customer Churn Prediction Dashboard

This project is a Machine Learning-based web application that predicts whether a customer is likely to churn or not. I built this project to understand how ML models can be applied to real-world business problems like customer retention.

---

## 📌 Why I Built This

Customer churn directly impacts company revenue. Instead of reacting after losing customers, businesses can predict churn early and take action.

I wanted to:

* Work on a real-world dataset
* Apply ML models beyond theory
* Build an interactive UI instead of just a notebook

---

## 🧠 What This Project Does

* Takes customer details as input
* Processes the data using trained ML models
* Predicts whether the customer will churn
* Displays the result in an interactive dashboard

---

## ⚙️ Models Used

I experimented with multiple models to understand their behavior:

* Logistic Regression → baseline model
* Decision Tree → easy to interpret
* Random Forest → better accuracy and stability

Random Forest gave the best performance, so I used it in the final app.

---

## 🛠️ Tech Stack

* Python
* Streamlit (for UI)
* Scikit-learn (ML models)
* Pandas, NumPy (data processing)
* Matplotlib, Seaborn (visualization)

---

## 💡 What I Learned

* Handling real-world data (missing values, encoding, etc.)
* Difference between simple and ensemble models
* How to convert an ML model into a usable app
* Importance of UI in presenting ML results

---

## 🚀 How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 🌐 Live Demo

https://customer-churn-ai-app-ujrj8rk34fchwacp7tp45x.streamlit.app/

## 📊 Dataset

Telecom Customer Churn dataset containing:

* Customer demographics
* Subscription details
* Usage behavior

---

## ⚠️ Limitations

* Basic feature engineering
* No deep learning models
* UI can be improved further

---

## 🔮 Future Improvements

* Add feature importance explanation (why churn happens)
* Improve UI to a more professional dashboard
* Deploy with database integration
* Add user authentication

---

## 👨‍💻 Author

TANISHQ RV

---

## ⭐ Final Note

This is one of my early ML projects.
I focused on understanding the complete pipeline from data → model → deployment rather than just accuracy.

