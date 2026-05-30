# Email/SMS Spam Classifier

## Overview
Email/SMS Spam Classifier is a Machine Learning web application that classifies messages as Spam or Not Spam. The project uses Natural Language Processing (NLP) techniques for text preprocessing and a Multinomial Naive Bayes model for prediction. The application is built using Streamlit for a simple and interactive user experience.

## Features
- Detects Spam and Non-Spam (Ham) messages
- Real-time prediction through a Streamlit web interface
- Text preprocessing using NLP techniques
- TF-IDF Vectorization for feature extraction
- Multinomial Naive Bayes classifier for accurate prediction

## Technologies Used
- Python
- Streamlit
- Scikit-learn
- NLTK
- Pandas
- NumPy

## Project Structure

```
spamdetector/
│
├── app.py
├── model2.o.pkl
├── vectorizer.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository

```bash
git clone https://github.com/RITHS2005/spam-detector.git
cd spam-detector
```

2. Create a virtual environment

```bash
python -m venv venv
```

3. Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

4. Install dependencies

```bash
pip install -r requirements.txt
```

5. Download NLTK resources

```python
import nltk

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
```

## Running the Application

```bash
streamlit run app.py
```

## How It Works

1. User enters an Email or SMS message.
2. Text is preprocessed using:
   - Tokenization
   - Stopword Removal
   - Stemming
3. TF-IDF converts text into numerical features.
4. The trained Multinomial Naive Bayes model predicts whether the message is Spam or Not Spam.
5. The result is displayed instantly on the web interface.

## Future Improvements

- Support for multiple languages
- Deep Learning-based classification
- Email integration
- Improved UI/UX

## Author

Rithesh
