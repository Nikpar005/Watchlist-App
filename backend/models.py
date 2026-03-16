from sqlalchemy import Column, Integer, String, Float
from.database import Base

class Movie (Base):
    __tablename__="movies"

    id = Column(Integer, primary_key=True, index= True)
    
    title = Column(String, nullable=False)
    genre = Column(String, default="")
    rating = Column(Float, default=0.0)
    status = Column(String, default="want_to_watch")
    poster_url = Column(String, default="")
    description = Column(String, default="")