from fastapi import FastAPI, HTTPException, Header, Depends
import uvicorn

app=FastAPI(title="Incontrol", description="Bussiness management system", debug=True)

@app.get("/")
def home():
    return "Hello sam"