from sqlalchemy import Column, Integer, String, Boolean, DateTime, func, Enum as SAEnum
from app.database import Base
import enum


class ThemeEnum(str, enum.Enum):
    light = "light"
    dark = "dark"


class Member(Base):
    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), default="")
    phone = Column(String(20), default="")
    is_active = Column(Boolean, default=True)
    theme_preference = Column(SAEnum(ThemeEnum), default=ThemeEnum.light, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
