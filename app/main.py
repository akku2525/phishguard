from fastapi import Form
from fastapi.templating import Jinja2Templates
from fastapi import Request
from fastapi import FastAPI, Request, Depends
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Home
@app.get("/")
def home():
    return {"message": "Phishing Simulation Platform Running 🚀"}

# Add user
@app.post("/add_user/")
async def add_user(email: str, db: Session = Depends(get_db)):
    
    # 🔍 Check if user already exists
    existing_user = db.query(models.User).filter(models.User.email == email).first()

    if existing_user:
        return {"status": "User already exists ❗"}

    # ✅ Create new user
    user = models.User(email=email)
    db.add(user)
    db.commit()
    db.refresh(user)

    await send_email(email, user.id)

    from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="app/templates")

@app.get("/track/{user_id}", response_class=HTMLResponse)
def track_click(user_id: int, request: Request, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()

    if user:
        user.clicked = True
        db.commit()

    return templates.TemplateResponse("login.html", {"request": request, "user_id": user_id})

# Tracking link
@app.get("/track/{user_id}")
def track_click(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user:
        user.clicked = True
        db.commit()
    return HTMLResponse("<h1>Login Session Expired. Please login again.</h1>")

@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    users = db.query(models.User).all()

    data = []
    for user in users:
        data.append({
            "id": user.id,        # 👈 ADD THIS LINE
            "email": user.email,
            "clicked": user.clicked
        })

    return data

from app.email_utils import send_email
import asyncio

@app.post("/add_user/")
async def add_user(email: str, db: Session = Depends(get_db)):
    user = models.User(email=email)
    db.add(user)
    db.commit()
    db.refresh(user)

    await send_email(email, user.id)

    return {"status": "User added & email sent"}
    
    from fastapi import Form

@app.get("/credentials")
def get_credentials(db: Session = Depends(get_db)):
    creds = db.query(models.Credentials).all()

    return [
        {
            "user_id": c.user_id,
            "email": c.email,
            "password": c.password
        }
        for c in creds
    ]

@app.get("/admin", response_class=HTMLResponse)
def admin_dashboard(request: Request, db: Session = Depends(get_db)):

    users = db.query(models.User).all()
    creds = db.query(models.Credentials).all()

    return templates.TemplateResponse("admin.html", {
        "request": request,
        "users": users,
        "creds": creds
    })

from fastapi import Form

@app.post("/login_submit")
def login_submit(
    user_id: int = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    cred = models.Credentials(
        user_id=user_id,
        email=email,
        password=password
    )

    db.add(cred)
    db.commit()

    return {"status": "Login failed ❌"}
