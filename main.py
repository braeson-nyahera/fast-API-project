from fastapi import FastAPI
import pandas

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "2nd messsage"
    }


@app.get("/students")
def get_students():
    data = pandas.read_csv("data/data.csv")

    return data.to_dict(orient="records")