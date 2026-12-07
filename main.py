from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
from routes.startup import startup
from routes.player_auth import player
from routes.host_auth import host
from routes.player_signup import player_signup
from routes.host_signup import host_signup
from routes.thank import thank
from routes.home import home
from routes.hhome import hhome
from routes import chat
from routes.websocket import router as websocket_router
from routes.chub import chub
from routes.addmoney import money
from routes.deadly_room import room



app = FastAPI()
app.add_middleware(SessionMiddleware, secret_key="your-secret-key")

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(startup)
app.include_router(player)
app.include_router(host)
app.include_router(player_signup)
app.include_router(host_signup)
app.include_router(thank)
app.include_router(home)
app.include_router(hhome)
app.include_router(chat.router)
app.include_router(websocket_router)
app.include_router(chub)
app.include_router(money)
app.include_router(room)