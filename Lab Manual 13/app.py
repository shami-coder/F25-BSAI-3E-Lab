
from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("model_LGR.pkl")

FEATURES = [
    "Pclass",
    "Sex",
    "Age",
    "SibSp",
    "Parch",
    "Fare",
    "Embarked"
]

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None

    if request.method == "POST":

        pclass = int(request.form["Pclass"])
        sex = int(request.form["Sex"])
        age = float(request.form["Age"])
        sibsp = int(request.form["SibSp"])
        parch = int(request.form["Parch"])
        fare = float(request.form["Fare"])
        embarked = int(request.form["Embarked"])

        input_data = pd.DataFrame(
            [[pclass, sex, age, sibsp, parch, fare, embarked]],
            columns=FEATURES
        )

        result = model.predict(input_data)[0]

        probability = model.predict_proba(input_data)[0]

        survival_probability = probability[
            list(model.classes_).index(1)
        ] * 100

        prediction = {
            "result": "Survived" if result == 1 else "Did Not Survive",
            "probability": round(survival_probability, 2)
        }

    return render_template(
        "index.html",
        prediction=prediction
    )


if __name__ == "__main__":
    app.run()
