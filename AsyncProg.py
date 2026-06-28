# Multiple request handling without any blocking state of code 
'''
We use asyncio in FastAPI to achieve high-performance, non-blocking I/O concurrency,
allowing the server to handle thousands of simultaneous requests efficiently without blocking the main execution thread
'''

import time
import asyncio
from fastapi import FastAPI

app = FastAPI()

# def task():
#     time.sleep(3)
#     return "Done"

# async def task():
#     await asyncio.sleep(3)
#     return "Done"

@app.get("/")
async def home():
    await asyncio.sleep(3)
    return {
        "message":"Async API"
    }