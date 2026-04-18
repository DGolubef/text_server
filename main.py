from fastapi import FastAPI, Form
from fastapi.requests import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from select_pastebin import select_data
from random import *
import string
from insert_pastebin import insert_data

app = FastAPI()

templates = Jinja2Templates(directory="templates")

CODE_LENGTH = 20

@app.get("/", response_class=HTMLResponse)
def home_page(request: Request):

    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/", response_class=HTMLResponse)
async def link(request: Request, text: str = Form(...)):
    print(text)
    code = ""
    for i in range(CODE_LENGTH):
        code += choice(string.digits + string.ascii_letters)
    print(code)

    insert_data(text, code)

    link = f"http://127.0.0.1:8000/{code}"


    return templates.TemplateResponse("link.html", {"request": request, "link": link})

@app.get("/{code}", response_class=HTMLResponse)
def pastebin_page(request: Request, code):

    pastebin_text = select_data(code)

    return templates.TemplateResponse("pastebin.html", {"request": request, "pastebin_text": pastebin_text})

    #cat id_ed25519.pub

    #/c/Users/0

#1 страница, поле для ввода, кнопка для сохранения, после сохранения - ссылка, при переходе по ссылке получаем текст в странице н2