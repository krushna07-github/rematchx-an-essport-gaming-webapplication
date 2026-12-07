from fastapi import APIRouter, Request , Form
from fastapi.templating import Jinja2Templates
from config.db import conn
from fastapi.responses import RedirectResponse

templates = Jinja2Templates(directory="templates")

dash = APIRouter()

@dash.get("/dash")
def dash_bord(request: Request):
    if request.session.get("user_id"):
        return RedirectResponse(url="/", status_code=303)
    return templates.TemplateResponse("login.html", {"request": request})
