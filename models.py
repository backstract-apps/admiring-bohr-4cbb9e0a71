from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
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




class Factories(Base):
    __tablename__ = "factories"

    id = Column(Integer, primary_key=True, autoincrement=True)
    factory_name = Column(String)
    contact_person = Column(String, nullable=True)
    contact_phone = Column(String, nullable=True)
    address = Column(String, nullable=True)
    is_active = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class LotReceives(Base):
    __tablename__ = "lot_receives"

    id = Column(Integer, primary_key=True, autoincrement=True)
    lot_id = Column(Integer)
    receive_date = Column(String)
    mk_pcs = Column(Integer)
    mk_weight = Column(Float)
    kp_pcs = Column(Integer)
    kp_weight = Column(Float)
    rej_pcs = Column(Integer)
    rej_weight = Column(Float)
    pol_pcs = Column(Integer)
    pol_weight = Column(Float)
    yield_pct = Column(Float)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Lots(Base):
    __tablename__ = "lots"

    id = Column(Integer, primary_key=True, autoincrement=True)
    lot_code = Column(String)
    factory_id = Column(Integer)
    dispatch_date = Column(String)
    rough_pcs = Column(Integer)
    rough_weight = Column(Float)
    status = Column(String)
    notes = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class MmBracketEntries(Base):
    __tablename__ = "mm_bracket_entries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    lot_id = Column(Integer)
    bracket_label = Column(String)
    bracket_min_mm = Column(Float)
    bracket_max_mm = Column(Float)
    bracket_weight = Column(Float)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


