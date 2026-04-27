from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .database import SessionLocal, engine, Base, Hoenn, Captured

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hoenn Pokedex API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"status": "Pokedex Online", "region": "Hoenn"}

@app.get("/pokemon")
def get_pokemon(db: Session = Depends(get_db)):
    pokemon = db.query(Hoenn).all()
    return pokemon

@app.get("/pokemon/{pokemon_id}")
def get_single_pokemon(pokemon_id: int, db: Session = Depends(get_db)):
    db_pokemon = db.query(Hoenn).filter(Hoenn.id == pokemon_id).first()
    if db_pokemon is None:
        raise HTTPException(status_code= 404, detail= "That pokemon isn't from Hoenn")
    return db_pokemon
    