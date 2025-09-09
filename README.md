# Early Classification of Diabetes using KNN Algorithm

**Author:** Supriya N R

---

## 📌 Project Overview

This project implements an **Early Classification of Diabetes** system using the **K-Nearest Neighbors (KNN) algorithm**. It is built with **Django** for a web interface and integrates a trained ML model to predict diabetes risk based on user inputs.

Users provide health-related parameters such as Age, BMI, Blood Pressure, FBS, HbA1c, family history, lifestyle habits, smoking, diet, and exercise. The system processes these inputs, runs them through the KNN model, and predicts the likelihood of diabetes for early detection and awareness.

---

## ⚙️ Technology Justification

* **Django:** Provides a simple web interface to input data and display results dynamically.
* **Scikit-learn (sklearn):** Used for implementing the KNN classifier and model prediction.
* **NumPy:** Used for handling numerical computations and array operations.
* **Pickle:** Used to save and load the trained KNN model for inference.

These libraries were chosen for their simplicity, efficiency, and suitability for building a small-scale ML web application.

---

## ✋ Gesture Logic / Prediction Logic

The system predicts diabetes based on the trained KNN model using the following inputs:

* Age
* Gender
* BMI
* Blood Pressure
* Fasting Blood Sugar (FBS)
* HbA1c
* Family History of Diabetes
* Smoking Habits
* Diet
* Exercise

The model classifies the user as **at risk** or **not at risk** of diabetes. Rule-based preprocessing ensures categorical variables are converted to numeric values for the model.

---

## ⚙️ Setup and Execution Instructions

1. Clone the repository:

```bash
git clone https://github.com/<your-username>/early-diabetes-classification-knn.git
cd early-diabetes-classification-knn
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Django application:

```bash
python manage.py runserver
```

5. Open a web browser and navigate to `http://127.0.0.1:8000/` to use the application.

---

## 🛠 Repository Structure

```
early-diabetes-classification-knn/
├── README.md
├── requirements.txt
├── ml_model.sav      # Trained KNN model
├── manage.py
├── db.sqlite3
├── diabetes_app/
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       ├── index.html
│       └── result.html
└── static/           # optional static files
```

---

## 📜 License

This project is licensed under the MIT License.
