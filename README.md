# Machine Learning Project

A Machine Learning course project covering three main tasks: Numerical Regression, Image
Classification, and Text Classification.

The project applies different Machine Learning algorithms to real-world-style datasets, performs
data preprocessing, trains and evaluates models, and compares their performance. Every part has a
preprocessing notebook and a models notebook; the split is done before any fitting, the test set is
used once at the end, and all models use `random_state = 42`.

## Project Parts

### Part A: Numerical Regression

**Dataset:** [Student Performance](https://www.kaggle.com/datasets/nikhil7280/student-performance-multiple-linear-regression)

**Target Variable:** Performance Index

**Models:**
- Linear Regression (also implemented from scratch, to check the library result)
- K-Nearest Neighbors (KNN) Regressor

**Notebooks:** `Part_A_Nummerical_preprocessing.ipynb`, then `Part_A_Numerical_Models.ipynb`

### Part B: Image Classification

**Dataset:** [Flowers Recognition](https://www.kaggle.com/datasets/alxmamaev/flowers-recognition)

**Classes:** Daisy, Dandelion, Rose, Sunflower, Tulip

**Models:**
- Logistic Regression
- K-Nearest Neighbors (KNN) Classifier
- K-Means Clustering

**Notebooks:** `Part_B_Image_Preprocessing.ipynb`, then `PartB_Image_models.ipynb`

### Part C: Text Classification

**Dataset:** [IMDb Movie Reviews](https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews)

**Classes:** Positive, Negative

**Models:**
- Logistic Regression
- Linear Support Vector Machine (SVM)

**Bonus:**
- Voting Classifier (Ensemble Learning)

**Notebooks:** `Part_C_Text_preprocessing.ipynb`, then `PartC_Text_Models.ipynb`

## Repository Structure

```text
Machine-Learning-Project-/
│
├── Datasets/
│   ├── Image/                 flower images, one folder per class
│   ├── Numerical/             Student_Performance.csv
│   └── Text/                  IMDB Dataset.csv
│
├── Models/                    saved by the notebooks: scalers, class names, trained models
│   ├── Image/
│   ├── Numerical/
│   └── Text/
│
├── GUI/                       Streamlit application
│   ├── app.py
│   ├── image/                 prediction.py, preprocessing.py
│   ├── numerical/
prediction.py, preprocessing.py
│   └── text/
prediction.py, preprocessing.py
│
├── Part_A_Nummerical_preprocessing.ipynb
├── Part_A_Numerical_Models.ipynb
├── Part_B_Image_Preprocessing.ipynb
├── PartB_Image_models.ipynb
├── Part_C_Text_preprocessing.ipynb
├── PartC_Text_Models.ipynb
│
├── test_models.py             checks that every saved model loads
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

Python 3.10 or newer.

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Datasets

The datasets are included in the repository, so nothing needs to be downloaded to run the notebooks:

| Part | Dataset | Path in the repository |
|---|---|---|
| A | Student Performance | `Datasets/Numerical/Student_Performance.csv` |
| B | Flowers Recognition | `Datasets/Image/flowers/<class>/` |
| C | IMDb Movie Reviews | `Datasets/Text/IMDB Dataset.csv` |

Their original sources:

- Part A: [Student Performance](https://www.kaggle.com/datasets/nikhil7280/student-performance-multiple-linear-regression)
- Part B: [Flowers Recognition](https://www.kaggle.com/datasets/alxmamaev/flowers-recognition)
- Part C: [IMDb Movie Reviews](https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews)

Part B expects five class folders inside `Datasets/Image/flowers/`:
`daisy`, `dandelion`, `rose`, `sunflower`, `tulip`.


## How to Run

Run every notebook from the repository root, so the relative paths (`Datasets/`, `Models/`) resolve
correctly. Run them in this order, because each models notebook loads the files saved by its
preprocessing notebook:

1. **Part A** - `Part_A_Nummerical_preprocessing.ipynb`, then `Part_A_Numerical_Models.ipynb`.
   Creates `Datasets/Numerical/Processed/` and saves the scaler, the feature columns and the trained
   models in `Models/Numerical/`.
2. **Part B** - `Part_B_Image_Preprocessing.ipynb`, then `PartB_Image_models.ipynb`.
   Reads the flower images, extracts the colour and HOG features and saves them as `.npz` files in
   `Datasets/Image/Processed/`. The models notebook saves the scaler, the class names and the
   trained models in `Models/Image/`.
3. **Part C** - `Part_C_Text_preprocessing.ipynb`, then `PartC_Text_Models.ipynb`.
   The preprocessing notebook downloads the NLTK stopwords on its first run, so it needs an internet
   connection once. It saves the TF-IDF matrices and the fitted vectorizer in
   `Datasets/Text/Preprocessed Data/`, and the models notebook saves the trained models in
   `Models/Text/`.

To check that everything was saved correctly, run this from the repository root:

```bash
python test_models.py
```

It loads each saved model and prints `SUCCESS` with the model type, or `ERROR` with the reason.

## GUI

The GUI reads the saved models from `Models/` and does not retrain anything. Its preprocessing is
the same as the one used in training.

```bash
cd GUI
streamlit run app.py
```

Streamlit prints a local address (usually http://localhost:8501); open it in a browser. The app has
one page per part: enter the numerical features for Part A, upload a flower image for Part B, or
type a review for Part C.

Part B's GUI uses the colour features. The HOG models are reported in the models notebook but are
not saved, so the app does not use them.

## Tools & Technologies

- Python
- NumPy, Pandas
- Matplotlib, Seaborn
- Scikit-learn, SciPy, scikit-image
- NLTK
- Streamlit

## Team Collaboration

- Each team member is responsible for their assigned task.
- Members document their work and make regular Git commits.
- All contributions are uploaded to the project repository.
- The test set is only used for final evaluation.

## Academic Project

This repository is developed as part of a Machine Learning course project.
