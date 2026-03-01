from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password = Column(String, primary_key=False )
    birth_data = Column(String, primary_key=False )
    wallet_balance = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Astrologers(Base):
    __tablename__ = 'astrologers'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    specialties = Column(String, primary_key=False )
    price_per_minute = Column(Float, primary_key=False )
    rating_avg = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Consultations(Base):
    __tablename__ = 'consultations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    astrologer_id = Column(Integer, primary_key=False )
    type = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Reviews(Base):
    __tablename__ = 'reviews'
    id = Column(Integer, primary_key=True, autoincrement=True )
    consultation_id = Column(Integer, primary_key=False )
    rating = Column(Integer, primary_key=False )
    comment = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Remedies(Base):
    __tablename__ = 'remedies'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    category = Column(String, primary_key=False )
    price = Column(Float, primary_key=False )
    description = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


