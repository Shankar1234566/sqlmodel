from fastapi import FastAPI
from sqlmodel import Field, SQLModel, create_engine, Session, select

class Hero(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    secret_name: str

engine = create_engine("sqlite:///demo.db")
SQLModel.metadata.create_all(engine)

app = FastAPI(title="SQLModel API")

@app.get("/")
def root():
    return {"service": "sqlmodel", "status": "live"}

@app.get("/heroes/")
def list_heroes():
    with Session(engine) as session:
        return session.exec(select(Hero)).all()

@app.post("/heroes/")
def create_hero(hero: Hero):
    with Session(engine) as session:
        session.add(hero)
        session.commit()
        session.refresh(hero)
        return hero
