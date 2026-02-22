from fastapi import FastAPI
from mrs import recommend
from askAI import assistant


app = FastAPI()


@app.get("/")
def welcome():
    print("Welcome!")


@app.get("/recommender")
def recommender(movie_name):
    result = recommend(movie_name)

    if not result:
        return "No movies found"
    else:
        return result


@app.get("/askai")
def askAI(prompt):
    AIresponse = assistant(prompt)

    if not AIresponse:
        return {"No results found"}

    else:
        return AIresponse
