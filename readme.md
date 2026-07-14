# 🍔 Swiggy Restaurant Recommendation System

## Project Overview

The Swiggy Restaurant Recommendation System is a data-driven web application developed using Python and Streamlit. The system recommends restaurants based on user preferences such as city, cuisine type, minimum rating, and budget.

The project helps users discover suitable restaurants quickly and improves decision-making through personalized recommendations.

---

## Domain

Recommendation Systems and Data Analytics

---

## Problem Statement

The objective of this project is to build a restaurant recommendation system using the Swiggy restaurant dataset. The application provides restaurant suggestions based on user-selected criteria including:

* City
* Cuisine
* Rating
* Cost

The recommendation system is deployed using Streamlit to provide an interactive and user-friendly interface.

---

## Skills Applied

* Python Programming
* Data Cleaning
* Data Preprocessing
* Exploratory Data Analysis (EDA)
* Recommendation Systems
* Pandas
* Streamlit
* Data Visualization

---

## Dataset Information

The dataset contains restaurant information such as:

* Restaurant Name
* City
* Rating
* Rating Count
* Cost
* Cuisine
* Address
* Menu Information

---

## Project Workflow

### Step 1: Data Collection

The Swiggy restaurant dataset is loaded into Python using Pandas.

### Step 2: Data Cleaning

The following preprocessing steps are performed:

* Removed duplicate records
* Handled missing values
* Converted rating and cost columns into numeric format
* Reset dataset indices

### Step 3: Recommendation Logic

Restaurants are filtered based on:

* Selected City
* Selected Cuisine
* Minimum Rating
* Maximum Cost

Results are sorted according to:

1. Rating
2. Rating Count

The highest-rated restaurants are displayed to the user.

### Step 4: Streamlit Application

The recommendation engine is integrated into a Streamlit web application where users can:

* Select a city
* Choose a cuisine
* Set minimum rating
* Set maximum budget
* Get restaurant recommendations instantly

---

## Project Structure

```text
swiggy-restaurant-recommendation/
│
├── Data/
│   ├── swiggy.csv
│   └── cleaned_data.csv
│
├── app.py
├── preprocessing.py
├── requirements.txt
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/swiggy-restaurant-recommendation.git
```

### Move to Project Folder

```bash
cd swiggy-restaurant-recommendation
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Data Preprocessing

```bash
python preprocessing.py
```

---

## Run Streamlit Application

```bash
streamlit run app.py
```

---
## Screenshot
<img width="1868" height="840" alt="Screenshot 2026-07-14 134632" src="https://github.com/user-attachments/assets/28f1c4c9-a20d-4fd5-a218-6476f1f9f1b4" />
<img width="1858" height="798" alt="Screenshot 2026-07-14 134731" src="https://github.com/user-attachments/assets/67a4cef4-eefc-46e7-b01a-6beaaf0521ae" />


## Output Features

* Restaurant Recommendations
* Budget-Based Filtering
* Rating-Based Filtering
* Cuisine-Based Search
* City-Wise Recommendations
* Interactive Dashboard

---

## Business Use Cases

1. Personalized Restaurant Recommendations
2. Improved Customer Experience
3. Restaurant Discovery
4. Data-Driven Decision Making
5. Food Delivery Platform Analytics

---

## Results

* Successfully cleaned and processed restaurant data.
* Built an efficient recommendation engine.
* Developed a responsive Streamlit web application.
* Generated restaurant recommendations based on user preferences.

---

## Future Enhancements

* Machine Learning Recommendation Models
* Cosine Similarity Based Recommendations
* K-Means Clustering
* User Login System
* Restaurant Review Analysis
* Location-Based Recommendations

---

## Technologies Used

* Python
* Pandas
* NumPy
* Streamlit
* Scikit-Learn

---

## Author

**Vamsee Krishna M**

B.Com Corporate Secretaryship

Data Science Enthusiast

---

## Conclusion

This project demonstrates the implementation of a restaurant recommendation system using real-world restaurant data. The solution provides personalized recommendations through an interactive Streamlit application and showcases practical applications of data analytics and recommendation systems.
