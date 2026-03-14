import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

data = pd.read_csv("job_roles.csv")

X = data['resume_text']
y = data['role']

vectorizer = TfidfVectorizer(stop_words='english')

X_vec = vectorizer.fit_transform(X)

model = LogisticRegression()

model.fit(X_vec, y)


def predict_role(resume_text):

    text_vec = vectorizer.transform([resume_text])

    prediction = model.predict(text_vec)

    return prediction[0]