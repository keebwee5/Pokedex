from .database import SessionLocal, Hoenn

db = SessionLocal()

try:
    p1 = Hoenn(id = 252, pokemon_name = "Treecko", type_1 = "Grass")
    p2 = Hoenn(id = 255, pokemon_name = "Torchic", type_1 = "Fire")
    p3 = Hoenn(id = 258, pokemon_name = "Mudkip", type_1 = "Water")

    #agregar a lista de espera
    db.add_all([p1, p2, p3])

    db.commit()
    print("Pokemon iniciales agregados")

except Exception as e:
    print(f"Error: {e}")
    db.rollback()

finally:
    db.close()