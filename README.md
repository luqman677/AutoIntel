# AutoIntel V1.0

An intelligent vehicle diagnostic system powered by machine learning.

## Overview

AutoIntel is a web-based application that analyses vehicle symptoms using a Random Forest classifier to predict possible mechanical faults.

## Features

- Eight vehicle diagnostic symptoms
- Six mechanical fault categories
- Random Forest classification
- Responsive web interface
- Local diagnostic processing

## Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- Joblib
- HTML and CSS

## Installation and Usage

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Train the machine learning model:

```bash
python train_model.py
```

Run the application:

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Limitations

This version is an experimental prototype trained on 17 manually created records. Its real-world diagnostic accuracy has not been independently validated.

## Future Scope

- Expanded automotive dataset
- Multiple fault predictions
- Vehicle-specific diagnostics
- Diagnostic history
- OBD-II hardware integration

## Developer

**Luqman Samir**

B.Tech Computer Science and Engineering  
Specialization in Artificial Intelligence and Machine Learning  
Sharda University
