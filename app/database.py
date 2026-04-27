from sqlalchemy import create_engine, Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base , sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./pokemon_hoenn.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args = {"check_same_thread": False})
SessionLocal = sessionmaker(autocommit = False, autoflush = False, bind = engine)
Base = declarative_base()

#tablas
class Hoenn(Base):
    __tablename__ = "hoenn"
    id = Column(Integer, primary_key= True, index= True)
    pokemon_name = Column(String, nullable= False)
    type_1 = Column(String, nullable=False)
    type_2 = Column(String, nullable= True)

class Captured(Base):
    __tablename__ = "captured"
    catch_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    pokemon_id = Column(Integer, ForeignKey("hoenn.id"))
    is_shiny = Column(Boolean, default=False)

class Wishlist(Base):
    __tablename__ = "wishlist"
    whish_id = Column(Integer, primary_key=True, index=True)
    pokemon_id = Column(Integer, ForeignKey("hoenn.id"))
    want_shiny = Column(Boolean, default=False)

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)


