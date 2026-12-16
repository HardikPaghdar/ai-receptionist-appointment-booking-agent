from fastapi.testclient import TestClient
import app.main as m
from concurrent.futures import ThreadPoolExecutor
c=TestClient(m.app)
def test_booking(tmp_path,monkeypatch):
    monkeypatch.setattr(m,"DB",str(tmp_path/"test.db"))
    slot=m.SLOTS[0]
    def attempt(_): return c.post("/api/book",json={"slot":slot,"name":"Demo customer"})
    with ThreadPoolExecutor(max_workers=2) as pool: results=list(pool.map(attempt,range(2)))
    assert sorted(r.status_code for r in results)==[200,409]
    code=next(r.json()["code"] for r in results if r.status_code==200)
    assert slot not in c.get("/api/availability").json()["slots"]
    assert c.post("/api/cancel",json={"code":code}).status_code==200
    assert slot in c.get("/api/availability").json()["slots"]
def test_chat(tmp_path,monkeypatch):
    monkeypatch.setattr(m,"DB",str(tmp_path/"chat.db"))
    assert c.post("/api/chat",json={"message":"book appointment"}).json()["mode"]=="rules"

def test_dashboard():
    assert c.get('/').status_code==200
