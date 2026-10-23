# Abalone Age Prediction using Machine Learning 🐚📊

A Machine Learning regression project to predict the age of abalones based on their physical measurements. The age of an abalone is determined by cutting the shell through the cone, staining it, and counting the number of rings through a microscope—a task that can be automated using predictive modeling.

---

## 🎯 Project Overview

Predicting the exact age of abalones is labor-intensive and time-consuming. This project applies Machine Learning regression algorithms to physical measurements (such as length, diameter, weight, and shell measurements) to accurately predict the number of rings (where **Age = Rings + 1.5**).

---

## 📊 Dataset Features

The dataset contains the following physical attributes:
* **Sex**: M, F, and I (infant)
* **Length**: Longest shell measurement (mm)
* **Diameter**: Perpendicular to length (mm)
* **Height**: With meat in shell (mm)
* **Whole weight**: Total weight of abalone (grams)
* **Shucked weight**: Weight of meat (grams)
* **Viscera weight**: Gut weight after bleeding (grams)
* **Shell weight**: After being dried (grams)
* **Rings**: Target variable (Integer value + 1.5 gives the age in years)

---

## 🛠️ Tech Stack & Tools

* **Language**: Python 3.x
* **Libraries**: Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn
* **Algorithms**: Linear Regression, Random Forest Regressor, XGBoost, Support Vector Regressor (SVR)

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/soianarshad1/Age-Prediction-ML.git](https://github.com/soianarshad1/Age-Prediction-ML.git)
