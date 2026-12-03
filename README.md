# HR Analytics & Employee Salary Prediction Using Machine Learning
A machine learning project that predicts employee salaries using HR-related attributes and compares Linear Regression with Random Forest Regression.

## Project Overview

This project uses a synthetically generated HR dataset containing employee attributes such as age, gender, education level, years of experience, department, job role, and city.

The objective is to build and evaluate regression models for employee salary prediction.

## Technologies

- Python
- Pandas
- Scikit-learn
- Machine Learning
- Regression Analysis

## Methodology

1. Generated a synthetic HR dataset.
2. Preprocessed categorical variables using Label Encoding.
3. Selected employee attributes as model features.
4. Split the dataset into 80% training and 20% testing data.
5. Trained Linear Regression and Random Forest Regressor models.
6. Evaluated performance using Mean Squared Error and R² score.

## Model Performance

| Model | MSE | R² Score |
|---|---:|---:|
| Random Forest Regressor | 801,802.53 | 0.94 |
| Linear Regression | 8,962,368.41 | 0.93 |

**Best-performing model:** Random Forest Regressor, based on the reported test results.

## Key Findings

- Random Forest achieved a lower Mean Squared Error.
- Both models achieved R² scores above 0.90.
- Employee attributes were used to model salary patterns.

## Dataset

The project uses synthetic HR data and does not contain real employee records.

## Dataset Availability

The original dataset (`hr_salary_data.csv`) used in this project is currently unavailable. The dataset was described in the project report as synthetically generated HR data.

The source code is included for reference, but the model cannot be executed without the original dataset.

## Reproducibility

To run this project, provide the original CSV dataset with the required columns:

- EmployeeID
- Name
- Gender
- Department
- EducationLevel
- YearsExperience
- JobRole
- City
- Salary

## Project Report

The original project report is included in this repository.

## Future Improvements

- Develop a reproducible Python notebook.
- Explore additional regression algorithms.
- Perform hyperparameter tuning.
- Add feature importance visualizations.
- Build an interactive salary prediction dashboard.

## Disclaimer

This project is for educational purposes. Results from synthetic data should not be treated as real-world salary benchmarks or evidence of compensation fairness.
