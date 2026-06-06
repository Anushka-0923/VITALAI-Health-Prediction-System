# VITALAI – AI Powered Health Prediction System

## Project Overview

VITALAI is a Flask-based web application developed to manage patient records and generate AI-assisted health risk remarks using blood test values.

The system allows users to add, edit, delete, and view patient information while predicting possible health risks based on glucose, haemoglobin, and cholesterol levels.

## Features

* Patient record management
* Add new patient details
* Edit existing records
* Delete patient records
* View patient history
* AI-generated health remarks
* SQLite database integration
* Responsive Bootstrap user interface
* Health risk indicators with colored badges

## Technologies Used

### Frontend

* HTML
* CSS
* Bootstrap
* JavaScript

### Backend

* Python
* Flask

### Database

* SQLite

### AI Integration

* Google Gemini API

## Project Structure

Health-Prediction-App/

│── app.py
│── patients.db
│── view_data.py
│── templates/
│   ├── home.html
│   ├── index.html
│   ├── patients.html
│   ├── edit.html
│── static/
│   ├── css/style.css
│   ├── js/script.js

## Installation Steps

1. Install Python.
2. Install Flask:

pip install flask

3. Install Google Generative AI package:

pip install google-generativeai

4. Run the application:

python app.py

5. Open browser and visit:

http://127.0.0.1:5000

## Working Process

1. User enters patient details.
2. Data is stored in SQLite database.
3. Blood values are processed.
4. Gemini AI generates health remarks.
5. Patient records are displayed with remarks and risk indication.

## Input Parameters

* Glucose (mg/dL)
* Haemoglobin (g/dL)
* Cholesterol (mg/dL)

## Output

The system generates:

* Patient record
* Health prediction remark
* Risk indication

## Future Scope

* Machine Learning prediction model
* PDF report generation
* User authentication
* Email notifications
* Advanced disease prediction

## Conclusion

VITALAI demonstrates the use of Python, Flask, database management, and AI integration to build an intelligent patient health prediction system. The project provides a simple and effective way to manage patient data and generate health-related insights.
