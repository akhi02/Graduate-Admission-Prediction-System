# Graduate Admission Prediction System

A machine learning web application that predicts a student's chances of admission (**accept** / **reject**) to 29 US universities based on their academic profile. Built with **scikit-learn** for modeling and **Streamlit** for an interactive, multi-page web interface.

> Final-year major project (Bachelor of Technology, Computer Science & Engineering).

---

## Overview

Applying to graduate programs is uncertain — students rarely know how their scores stack up against admitted applicants. This app takes a student's GRE, TOEFL, CGPA, work experience, and research record, and predicts whether they are likely to be admitted to a selected university. It also visualizes how the student compares against the average profile of previously accepted students.

## Features

- **Admission prediction** — enter your scores and a target university to get an accept/reject prediction.
- **University-specific modeling** — predictions account for university ranking across 29 US universities.
- **Input validation** — each field is range-checked (e.g., GRE 0–340, TOEFL 0–120, CGPA 0–10) to prevent invalid entries.
- **Visualization page** — interactive Plotly charts comparing your scores against the average of accepted students.
- **Multi-page interface** — Home, Prediction Model, and Visualization pages combined into a single Streamlit app.

## Machine Learning

Three classification algorithms were trained and evaluated on the dataset:

| Model | Library | Notes |
|-------|---------|-------|
| Support Vector Machine (SVC) | scikit-learn | Saved as `pred_model.pkl` |
| Decision Tree | scikit-learn | Evaluated for comparison |
| Random Forest | scikit-learn | Best performer — used in production (`pred2_model.pkl`) |

The workflow includes resampling to balance accept/reject classes per university, an 80/25 stratified train/test split, `StandardScaler` feature scaling, and evaluation with accuracy and F1-score. The best-performing model (Random Forest) is serialized with `pickle` and loaded at prediction time.

**Input features:** GRE score, GRE Quant, GRE Verbal, TOEFL score, undergraduate CGPA, work experience, research papers published, and university ranking.

## Tech Stack

- **Language:** Python 3.8
- **ML:** scikit-learn (SVM, Decision Tree, Random Forest), NumPy, pandas
- **Web App:** Streamlit
- **Visualization:** Plotly
- **Image handling:** Pillow
- **Serialization:** pickle

## Project Structure

```
Source Code/
├── app.py              # Main Streamlit entry point (registers pages)
├── MultiApp.py         # Framework to combine multiple Streamlit pages
├── Dataset1.csv        # Training dataset
├── home.jpeg           # Home page image
├── pred_model.pkl      # Trained SVM model
├── pred2_model.pkl     # Trained Random Forest model (used for prediction)
├── svc_model.pickel    # Saved SVC model
└── apps/
    ├── ML_Model.py     # Prediction page (input form + model inference)
    ├── project.py      # Data prep, model training & evaluation
    ├── app3.py         # Visualization page (Plotly charts)
    ├── app5.py         # Home page
    ├── app2.py, app4.py
    ├── pred_model.pkl
    └── pred2_model.pkl
```

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/Graduate-Admission-Prediction-System.git
   cd Graduate-Admission-Prediction-System/"Source Code"
   ```
2. (Recommended) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows: venv\Scripts\activate   |   macOS/Linux: source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   streamlit run app.py
   ```
5. Open the URL shown in the terminal (usually `http://localhost:8501`).

> **Note:** The pre-trained `.pkl` models were created with the scikit-learn version listed in `requirements.txt`. If you use a newer version, you may see a pickle-compatibility warning — retrain via `project.py` if needed.

## Possible Enhancements

- Display a prediction **probability/confidence score** rather than just accept/reject.
- Add more universities and refresh the dataset with recent admission cycles.
- Deploy publicly (e.g., Streamlit Community Cloud) for a live demo link.
- Replace `pickle` with `joblib` and version the models.

## License

This project is licensed under the terms in the [LICENSE](LICENSE) file.
