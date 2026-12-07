from fastapi import APIRouter, Request , Form
from fastapi.templating import Jinja2Templates
from config.db import conn
from fastapi.responses import RedirectResponse

templates = Jinja2Templates(directory="templates")

settings = APIRouter()

@settings.get("/user")
def user_ver(request: Request):
    if request.session.get("user_id"):
        return templates.TemplateResponse(
            "user.html",
            {"request": request}
        )
    return templates.TemplateResponse("login.html", {"request": request})



 #.   return RedirectResponse(url="/", status_code=303) for redirects
 