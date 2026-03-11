# 🏠 House Price Prediction using Machine Learning

A machine learning project that predicts the price of a house based on various features such as area, number of bedrooms, bathrooms, and location-related attributes. The model is trained using historical housing data and can estimate the expected price of a house accurately.

---

# 📌 Project Overview

House prices depend on many factors such as property size, number of rooms, and other characteristics. Predicting house prices manually is difficult due to complex relationships between these features.

This project uses **Machine Learning Regression algorithms** to analyze housing data and predict the price of a house automatically.

The goal of this project is to demonstrate the complete **Machine Learning workflow**, including data preprocessing, model training, evaluation, and prediction.

---

# ❗ Problem Statement

Real estate pricing is influenced by multiple variables such as:

* Area of the house
* Number of bedrooms
* Number of bathrooms
* Location
* Property characteristics

Buyers and sellers often struggle to estimate a fair price. A predictive system that can analyze housing features and estimate the price can help in making better real estate decisions.

---

# 💡 Proposed Solution

This project builds a **Machine Learning regression model** that learns patterns from historical housing data.

The system:

1. Takes housing features as input
2. Processes and analyzes the dataset
3. Trains a regression model
4. Predicts house prices for new inputs

The trained model is saved and used for predictions through a Python application.

---

# ⚙️ Technologies Used

* **Python**
* **Pandas** – Data manipulation
* **NumPy** – Numerical computations
* **Scikit-learn** – Machine learning algorithms
* **Matplotlib / Seaborn** – Data visualization
* **Jupyter Notebook** – Model development
* **Pickle** – Model serialization

---

# 📊 Dataset

The dataset contains information about housing features and corresponding prices.

Example features include:

* Area
* Number of Bedrooms
* Number of Bathrooms
* Stories
* Parking availability

Dataset Source:

https://www.kaggle.com/datasets/amitabhajoy/bengaluru-house-price-data


---

# 🧠 Working Algorithm

The project uses **Linear Regression**, a supervised machine learning algorithm used for predicting continuous values.

### Steps of the Algorithm

1. Load and preprocess the dataset
2. Handle missing values and clean data
3. Perform exploratory data analysis (EDA)
4. Select important features
5. Split data into training and testing sets
6. Train the Linear Regression model
7. Evaluate model performance
8. Save the trained model using Pickle

The trained model then predicts house prices based on input features.

---

# 📁 Project Structure

```
House_Price_Prediction/
│
├── app.py
├── Cleaned_data.csv
├── House_prediction_model.pkl
├── House_price_prediction.ipynb
├── README.md
└── .ipynb_checkpoints
```

---

# 🚀 How to Run the Project

### 1️⃣ Clone the Repository

```
git clone https://github.com/g-sravani1512/house-price-prediction.git
```

### 2️⃣ Navigate to the Project Folder

```
cd house-price-prediction
```

### 3️⃣ Install Required Libraries

```
pip install pandas numpy scikit-learn matplotlib seaborn
```

### 4️⃣ Run the Application

```
python -m streamlit run app.py
```

The system will load the trained model and predict house prices based on input features.

---

# 📈 Model Performance

The trained regression model was evaluated using standard regression metrics such as:

* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* R² Score

These metrics help measure the accuracy of the predicted house prices.

---

# 🎯 Key Features

✔ End-to-end Machine Learning workflow
✔ Data preprocessing and cleaning
✔ Regression-based prediction model
✔ Model serialization using Pickle
✔ Simple and understandable implementation

---

# 🔮 Future Improvements

* Add **interactive UI for predictions**
* Use advanced algorithms such as **Random Forest or Gradient Boosting**
* Improve accuracy with **feature engineering**

---

# 👩‍💻 Author

**Sravani Gopu**


---

## 🎥 Project Demo

<p align="center">
  <img src="images/interface.png" alt="Application Interface" width="45%">
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="images/prediction_result.png" alt="Prediction Result" width="45%">
</p>

<p align="center">
  <b>Left:</b> Application Interface &nbsp;&nbsp; | &nbsp;&nbsp; <b>Right:</b> Prediction Output
</p>

---

# ⭐ If you found this project helpful, consider giving it a star on GitHub!
