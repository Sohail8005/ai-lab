# from dotenv import load_dotenv
# from fastapi import FastAPI
# from google import genai

# load_dotenv()
# client = genai.Client()
# app = FastAPI()


# @app.get("/hello")
# def hello(name: str = "Dreamer", age: int = 25):
#     return {"message": f"Hello {name}", "age": age}


# @app.get("/ask")
# def ask(question: str):
#     response = client.models.generate_content(
#         model="gemini-3.8-flash",
#         contents=question,
#     )
#     return {"question": question, "answer": response.text}


from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from google import genai
from google.genai import errors

load_dotenv()
client = genai.Client()
app = FastAPI()


@app.get("/hello")
def hello(name: str = "Dreamer", age: int = 25):
    return {"message": f"Hello {name}", "age": age}


@app.get("/ask")
def ask(question: str):
    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=question,
        )
    except errors.APIError:
        raise HTTPException(
            status_code=503,
            detail="The AI model is busy or unavailable. Try again in a minute.",
        )
    return {"question": question, "answer": response.text}