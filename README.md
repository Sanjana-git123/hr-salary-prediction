# hr-salary-prediction
Employee salary prediction using Linear Regression and Random Forest.
Project Overview

This project uses machine learning to predict employee salaries based on HR-related attributes. A synthetic HR dataset was generated containing employee information such as age, gender, education level, years of experience, department, job role, and city.

Two regression algorithms — Linear Regression and Random Forest Regressor — were implemented and evaluated to compare their salary prediction performance.

Objectives

Generate a synthetic HR dataset containing demographic and professional attributes.

Build machine learning models to predict employee salaries.

Compare Linear Regression and Random Forest Regression.

Evaluate model performance using Mean Squared Error (MSE) and R² score.

Technologies Used

Python

Pandas

Scikit-learn

Machine Learning

Regression Analysis

Project Workflow

Data Generation: Created a synthetic HR dataset with employee-related features.

Data Preprocessing: Encoded categorical variables using Label Encoding.

Feature Selection: Selected employee attributes as input features and Salary as the target variable.

Model Training: Split the dataset into 80% training and 20% testing data.

Model Evaluation: Evaluated Linear Regression and Random Forest using MSE and R².

Machine Learning Models

Linear Regression

Random Forest Regressor (n_estimators=100, random_state=42)

Results

Model

Mean Squared Error

R² Score

Random Forest Regressor

801,802.53

0.94

Linear Regression

8,962,368.41

0.93

Random Forest achieved a lower MSE and a slightly higher R² score than Linear Regression on the reported test split.

Key Findings

Random Forest performed better than Linear Regression on the evaluation metrics.

Employee attributes can be used to model salary patterns in the synthetic dataset.

The project demonstrates a basic machine learning workflow for HR analytics.

Dataset

The project uses a synthetically generated HR dataset. It does not contain real employee records.

Future Improvements

Use a larger and more diverse dataset.

Explore additional regression algorithms.

Improve model validation and hyperparameter tuning.

Investigate feature importance and model interpretability.

Develop an interactive dashboard for salary prediction.

Disclaimer

This project is for educational purposes. The dataset is synthetic, and its results should not be interpreted as evidence of real-world salary fairness or used directly for compensation decisions.
