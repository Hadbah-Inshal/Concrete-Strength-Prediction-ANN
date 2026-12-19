---
title: Concrete Strength Prediction
emoji: 🏗️
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
---

# Concrete Compressive Strength Prediction

## Project Description
This project predicts the compressive strength of concrete using an Artificial Neural Network (ANN).

The model uses eight input features:
- Cement
- Blast Furnace Slag
- Fly Ash
- Water
- Superplasticizer
- Coarse Aggregate
- Fine Aggregate
- Age

## Dataset
UCI Concrete Compressive Strength Dataset

https://archive.ics.uci.edu/dataset/165/concrete

## Technologies Used
- Python
- TensorFlow and Keras
- Scikit-learn
- Flask
- HTML and CSS
- Docker

## How It Works
Users enter the eight concrete mixture features into the web form. The saved scaler preprocesses the inputs, and the trained ANN predicts the concrete compressive strength in MPa.
