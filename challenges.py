from fastapi import APIRouter, Request , Form
from fastapi.templating import Jinja2Templates
from config.db import conn
from fastapi.responses import RedirectResponse
from bson.objectid import ObjectId

templates = Jinja2Templates(directory="templates")

challenges = APIRouter()

@challenges.get("/challenges")
def user_ver(request: Request):
    if request.session.get("user_id"):

        challenges = list(conn.chatapp.challenges.find())
        hosts = list(conn.rematchx.host.find())
        return templates.TemplateResponse(
            "challenges.html",
            {
                "request": request,
                "challenges": challenges,
                "host": hosts   # 👈 yahan bhej rahe
            }
        )

    return templates.TemplateResponse("login.html", {"request": request})

 #.   return RedirectResponse(url="/", status_code=303) for redirects
@challenges.post("/assign_challenge")
def update_status(request: Request, status: str = Form(...), user_id: str = Form(...)):
    if request.session.get("user_id"): 
        print(user_id)  
        conn.chatapp.challenges.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {"host": status}}
        )
        return RedirectResponse(url="/challenges", status_code=303)

    return templates.TemplateResponse("login.html", {"request": request})