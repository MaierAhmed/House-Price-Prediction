# House Price Prediction Web App

A **machine learning-powered web application** for predicting house prices in Pakistan using property details.

## Project Description

This project allows users to predict the price of a house based on its **total area, number of bedrooms, number of bathrooms, latitude, and longitude**. The model is trained using **Linear Regression** and scaled with `StandardScaler`. The app is built using **Python and Flask**, providing a simple and interactive web interface.

### Features
- Predict house prices using real property features.
- Clean and user-friendly web interface.
- Easy to run locally or deploy on cloud servers.
- Modular structure for easy future improvements.

## Dataset
The dataset used includes:
- `Total_Area` (in square feet)
- `bedrooms`
- `baths` (number of bathrooms)
- `latitude` & `longitude`
- `price` (target variable)

Dataset source: `/kaggle/input/pakistan-house-price-prediction/Entities.csv`

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/house-price-prediction-flask.git
cd house-price-prediction-flask
