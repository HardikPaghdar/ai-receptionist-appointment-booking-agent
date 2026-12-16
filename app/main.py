import sqlite3, os, secrets
from contextlib import closing
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app=FastAPI(title="AI Receptionist")
DB=os.getenv("BOOKING_DB","bookings.sqlite3")
SLOTS=["2027-01-12T10:00","2027-01-12T14:30","2027-01-12T16:00"]
def connect():
    c=sqlite3.connect(DB,timeout=10)
    c.execute("CREATE TABLE IF NOT EXISTS bookings (slot TEXT PRIMARY KEY, code TEXT UNIQUE NOT NULL, name TEXT NOT NULL)")
    return c
class Booking(BaseModel):
    slot:str
    name:str=Field(min_length=1,max_length=100)
class Cancel(BaseModel):
    code:str
class Chat(BaseModel):
    message:str=Field(min_length=1,max_length=500)
@app.get("/api/availability")
def availability():
    with closing(connect()) as c:
        booked={r[0] for r in c.execute("SELECT slot FROM bookings")}
    return {"timezone":"Asia/Kolkata","slots":[s for s in SLOTS if s not in booked]}
@app.post("/api/book")
def book(body:Booking):
    if body.slot not in SLOTS: raise HTTPException(400,"Unknown slot")
    code=secrets.token_urlsafe(24)
    try:
        with closing(connect()) as c, c:
            c.execute("INSERT INTO bookings VALUES (?,?,?)",(body.slot,code,body.name))
    except sqlite3.IntegrityError: raise HTTPException(409,"Slot already booked")
    return {"slot":body.slot,"code":code,"status":"confirmed"}
@app.post("/api/cancel")
def cancel(body:Cancel):
    with closing(connect()) as c,c:
        if not c.execute("DELETE FROM bookings WHERE code=?",(body.code,)).rowcount: raise HTTPException(404,"Booking not found")
    return {"status":"cancelled"}
@app.post("/api/chat")
def chat(body:Chat):
    t=body.message.lower()
    if any(w in t for w in ["book","appointment","available","slot"]): return {"answer":"Choose an available appointment and confirm using the booking form.","availability":availability(),"mode":"rules"}
    if "price" in t: return {"answer":"Synthetic demo: consultation costs INR 500.","mode":"rules"}
    return {"answer":"Ask about appointment availability or consultation pricing.","mode":"rules"}

from pathlib import Path
from fastapi.responses import HTMLResponse
@app.get("/")
def dashboard(): return HTMLResponse(Path(__file__).with_name("dashboard.html").read_text())
@app.get("/health")
def health(): return {"status":"ok"}
