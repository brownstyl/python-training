# /// script
# requires-python = ">=3.12.3"
# dependencies = [
#       "fastapi",
#       "uvicorn"
#   ]
# ///

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI(
    title= "brownstyl",
    description="my first fastapi impementation",
    version="0.0.1"
)

app.get("/", response_class=HTMLResponse)
def hello_world():
    return "<h1> hello this is me learning how this pipline works</h1>"


