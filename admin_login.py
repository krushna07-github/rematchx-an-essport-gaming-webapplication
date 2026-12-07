from fastapi import APIRouter, Request , Form
from fastapi.templating import Jinja2Templates
from config.db import conn
from fastapi.responses import RedirectResponse
from config.db import conn
from bson.objectid import ObjectId

templates = Jinja2Templates(directory="templates")

login = APIRouter()

@login.get("/")
def host_login(request: Request):
    if request.session.get("user_id"):
        return templates.TemplateResponse(
            "home.html",
            {"request": request}
        )
    return templates.TemplateResponse("login.html", {"request": request})

@login.post("/")
def login_player(request : Request ,name: str = Form(...), passw: str = Form(...)):
    user = conn.rematchx.admin.find_one({"user": name})
    if user :
        if user["pass"] == passw:
                 request.session["user_id"] = str(user["_id"])
                 request.session["name"] = user["user"]
                 total_players = conn.rematchx.player.count_documents({})
                 verfied_players = conn.rematchx.player.count_documents({"status": "verified"})
                 unverfied_players = conn.rematchx.player.count_documents({"status": "unverified"})
                 total_hosts = conn.rematchx.host.count_documents({})
                 verfied_hosts = conn.rematchx.host.count_documents({"status": "verified"})
                 unverfied_hosts = conn.rematchx.host.count_documents({"status": "unverified"})
                 challenge_count = conn.chatapp.challenges.count_documents({"status": "paid"})
                 done_challenges = conn.chatapp.challenges.count_documents({"status": "done"})
                 
                 request.session["done_challenges"] = done_challenges
                 request.session["challenge_count"] = challenge_count
                 request.session["total_players"] = total_players
                 request.session["verfied_players"] = verfied_players
                 request.session["unverfied_players"] = unverfied_players
                 request.session["total_hosts"] = total_hosts
                 request.session["verfied_hosts"] = verfied_hosts
                 request.session["unverfied_hosts"] = unverfied_hosts
                 return templates.TemplateResponse(
            "/home.html",
            {"request": request ,"total_players": total_players, "verfied_players": verfied_players, "unverfied_players": unverfied_players ,"total_hosts": total_hosts, "verfied_hosts": verfied_hosts, "unverfied_hosts": unverfied_hosts }
        )
           
        else:
            return templates.TemplateResponse(
            "/login.html",
            {"request": request, "error": "Incorrect password. Try again!"}
        )
    else:
        return templates.TemplateResponse(
            "/login.html",
            {"request": request, "error": "Email not registered!"}
        )
@login.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/", status_code=303)