# 🏥 Insurance Premium Prediction API

A **Machine Learning REST API** built using **FastAPI** that predicts the **insurance premium category** based on user health and lifestyle information.

This project demonstrates how to deploy a trained ML model as a scalable API.

---

# 🚀 Project Overview

The API accepts user details such as:

* Age Group
* BMI
* Lifestyle Risk
* Other health attributes

and returns a **predicted insurance premium category** using a trained machine learning model.

---

# 🧠 Tech Stack

* Python
* FastAPI
* Scikit-learn
* Pandas
* NumPy
* Uvicorn
* Pydantic

---

# 📂 Project Structure

insurance_premium_prediction

│

├── config/

├── model/

│ ├── model.pkl

│ └── predict.py

│

├── schema/

│ ├── user_input.py

│ └── prediction_response.py

│

├── project.py

├── requirements.txt

└── README.md

---

# ▶️ Running the Project

### 1️⃣ Clone the repository

git clone https://github.com/ishanegi5/insurance_premium_prediction.git

cd insurance_premium_prediction

---

### 2️⃣ Create virtual environment

python -m venv myenv

activate environment

Windows:

myenv\Scripts\activate

---

### 3️⃣ Install dependencies

pip install -r requirements.txt

---

### 4️⃣ Run the API

uvicorn project:app --reload

---

# 📚 API Documentation

FastAPI automatically generates API documentation.

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc

---

# 📡 API Endpoints

### Home Endpoint

GET /

Response:

{
"message": "Insurance premium prediction API"
}

---

### Health Check

GET /health

---

### Predict Premium Category

PUT /predict

Example Request

{
"age_group": "young",
"bmi": 26.5,
"lifestyle_risk": "medium"
}

Example Response

{
"predicted_category": "high"
}

---

# 🎯 Key Features

✔ Machine Learning model integration
✔ FastAPI based REST API
✔ Pydantic request validation
✔ Production-style project structure

---

# 👨‍💻 Author

**Isha Negi**

GitHub:
https://github.com/ishanegi5
