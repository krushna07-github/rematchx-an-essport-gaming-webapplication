from fastapi import APIRouter, Request , Form
from fastapi.templating import Jinja2Templates
from config.db import conn
from fastapi.responses import RedirectResponse
from schemas.user import collection
from bson.objectid import ObjectId

templates = Jinja2Templates(directory="templates")

host = APIRouter()

@host.get("/host")
def user_ver(request: Request):
    if request.session.get("user_id"):
        docs = conn.rematchx.host.find({})
        newdoc = collection(docs)
        return templates.TemplateResponse(
            "host.html",
            {"request": request, "newdoc": newdoc}
        )
    return templates.TemplateResponse("login.html", {"request": request})

@host.post("/update_status_host")
def update_status(request: Request, status: str = Form(...), user_id: str = Form(...)):
    if request.session.get("user_id"): 
        print(user_id)  
        conn.rematchx.host.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {"status": status}}
        )
        return RedirectResponse(url="/host", status_code=303)

    return templates.TemplateResponse("login.html", {"request": request})

@host.post("/delete-host")
def delete_user(request: Request, user_id: str = Form(...)):
    if request.session.get("user_id"): 
        conn.rematchx.host.delete_one(
            {"_id": ObjectId(user_id)}
        )
        return RedirectResponse(url="/host", status_code=303)

    return templates.TemplateResponse("login.html", {"request": request})
