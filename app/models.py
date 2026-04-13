from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True)
    clicked = Column(Boolean, default=False)

from sqlalchemy import Column, Integer, String

class Credentials(Base):
    __tablename__ = "credentials"
    __table_args__ = {'extend_existing': True}   # ✅ ADD THIS LINE

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    email = Column(String)
    password = Column(String)
