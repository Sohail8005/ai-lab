# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/hello")
# def hello(name: str = "Dreamer"):
#     return {"message": f"Hello {name}"} 

from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def hello(name: str = "Dreamer", age: int = 25):
    return {"message": f"Hello {name}", "age": age}