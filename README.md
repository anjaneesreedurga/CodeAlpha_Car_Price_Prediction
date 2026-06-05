# Car Price Prediction

## Introduction

This project was developed as part of my Data Science Internship at CodeAlpha.

The goal of this project is to predict the selling price of a used vehicle based on different factors such as manufacturing year, present price, kilometers driven, fuel type, transmission type, and ownership details.

Through this project, I learned how machine learning can be used to solve real-world business problems and make accurate price predictions.

---

## Dataset Information

The dataset contains information about different vehicles, including:

- Car Name
- Manufacturing Year
- Present Price
- Selling Price
- Driven Kilometers
- Fuel Type
- Seller Type
- Transmission Type
- Number of Owners

The target variable is:

**Selling_Price**

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Streamlit

---

## Project Workflow

### 1. Data Preprocessing

- Loaded the dataset
- Checked missing values
- Converted categorical data into numerical format using One-Hot Encoding
- Created a new feature called **Age** from the manufacturing year

### 2. Exploratory Data Analysis

To better understand the dataset, I created:

- Correlation Heatmap
- Pair Plot
- Data Distribution Analysis

These visualizations helped identify relationships between features and selling price.

### 3. Model Building

I trained and compared multiple machine learning models:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

### 4. Model Evaluation

The models were evaluated using:

- R² Score
- Prediction Accuracy Comparison

After comparison, the best-performing model was selected and saved using Pickle.

### 5. Web Application

A Streamlit application was created where users can:

- Enter vehicle details
- Click the Predict button
- Get the estimated selling price instantly

---

## Features of the Project

✅ Data Cleaning and Preprocessing

✅ Feature Engineering (Age Calculation)

✅ Multiple Model Comparison

✅ Data Visualization

✅ Machine Learning Prediction

✅ Interactive Streamlit Web App

---

## Project Screenshots

The repository contains screenshots of:

- Heatmap
- Pair Plot
- Model Comparison
- Streamlit Prediction Interface

---

## What I Learned

Through this project, I gained hands-on experience in:

- Data preprocessing
- Feature engineering
- Regression algorithms
- Model comparison
- Machine learning deployment using Streamlit
- GitHub project management

This project helped me understand how machine learning models can be applied to real-world pricing problems.

---

## Author

**Anjanee Sree Durga Y.V.R.**

CodeAlpha Data Science Intern