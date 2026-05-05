from fastapi import FastAPI
from chatbot import get_response

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Cafe Booking Bot Running"}

@app.post("/chat")
def chat(user_input: str):
    response = get_response(user_input)
    return {"response": response}