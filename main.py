from fastapi import FastAPI, Request
from fastapi import FastAPI, Body
from fastapi.responses import JSONResponse, PlainTextResponse
import random
import psutil

app = FastAPI()

@app.get("/api/status")
def get_status():
    return JSONResponse(content={"status": "API работает"})

@app.get("/api/pc")
def get_pc():
    return JSONResponse(content={
        "cpu": psutil.cpu_percent(interval=1),
        "ram": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/')
    })

@app.get("/api/random-number")
def get_random_number():
    return JSONResponse(content={"number": random.randint(1, 10000)})

@app.get("/api/sayhello")
def get_sayhello(name: str = Body(embed=True)):
    return JSONResponse(content={"message": f"Привет, {name}"})