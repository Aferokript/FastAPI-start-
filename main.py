from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.responses import StreamingResponse
import asyncio
import time


app = FastAPI(title="Мой первый урок", version="1.0")


@app.get("/items")
async def read_items():
    return ["item1", "item2"]


@app.get("/info")
def get_info():
    return {"company_name": "Horns and Hooves", "company_address": "Pushkin street, 12"}


async def counter_number():
    for number in range(10):
        yield f"{number}\n"
        await asyncio.sleep(0.5)


@app.get("/counter_stream")
async def stream_count():
    return StreamingResponse(counter_number())


@app.get("/", response_class=HTMLResponse)
async def get_page():
    return "<h1>Привет!</h1>"
