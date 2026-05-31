from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Factories(BaseModel):
    factory_name: str
    contact_person: Optional[str]=None
    contact_phone: Optional[str]=None
    address: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadFactories(BaseModel):
    factory_name: str
    contact_person: Optional[str]=None
    contact_phone: Optional[str]=None
    address: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LotReceives(BaseModel):
    lot_id: int
    receive_date: str
    mk_pcs: int
    mk_weight: float
    kp_pcs: int
    kp_weight: float
    rej_pcs: int
    rej_weight: float
    pol_pcs: int
    pol_weight: float
    yield_pct: float
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLotReceives(BaseModel):
    lot_id: int
    receive_date: str
    mk_pcs: int
    mk_weight: float
    kp_pcs: int
    kp_weight: float
    rej_pcs: int
    rej_weight: float
    pol_pcs: int
    pol_weight: float
    yield_pct: float
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Lots(BaseModel):
    lot_code: str
    factory_id: int
    dispatch_date: str
    rough_pcs: int
    rough_weight: float
    status: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLots(BaseModel):
    lot_code: str
    factory_id: int
    dispatch_date: str
    rough_pcs: int
    rough_weight: float
    status: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MmBracketEntries(BaseModel):
    lot_id: int
    bracket_label: str
    bracket_min_mm: float
    bracket_max_mm: float
    bracket_weight: float
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadMmBracketEntries(BaseModel):
    lot_id: int
    bracket_label: str
    bracket_min_mm: float
    bracket_max_mm: float
    bracket_weight: float
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostMmBracketEntries(BaseModel):
    lot_id: int = Field(...)
    bracket_label: str = Field(..., max_length=20)
    bracket_min_mm: Any = Field(...)
    bracket_max_mm: Any = Field(...)
    bracket_weight: Any = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFactories(BaseModel):
    factory_name: str = Field(..., max_length=150)
    contact_person: Optional[str]=None
    contact_phone: Optional[str]=None
    address: Optional[str]=None
    is_active: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFactoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    factory_name: str = Field(..., max_length=150)
    contact_person: Optional[str]=None
    contact_phone: Optional[str]=None
    address: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMmBracketEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    lot_id: Union[int, float] = Field(...)
    bracket_label: str = Field(..., max_length=20)
    bracket_min_mm: Any = Field(...)
    bracket_max_mm: Any = Field(...)
    bracket_weight: Any = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLotReceives(BaseModel):
    lot_id: Union[int, float] = Field(...)
    receive_date: str = Field(..., max_length=100)
    mk_pcs: Union[int, float] = Field(...)
    mk_weight: Any = Field(...)
    kp_pcs: Union[int, float] = Field(...)
    kp_weight: Any = Field(...)
    rej_pcs: Union[int, float] = Field(...)
    rej_weight: Any = Field(...)
    pol_pcs: Union[int, float] = Field(...)
    pol_weight: Any = Field(...)
    yield_pct: Any = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLotReceivesId(BaseModel):
    id: str = Field(..., max_length=100)
    lot_id: Union[int, float] = Field(...)
    receive_date: str = Field(..., max_length=100)
    mk_pcs: Union[int, float] = Field(...)
    mk_weight: Any = Field(...)
    kp_pcs: Union[int, float] = Field(...)
    kp_weight: Any = Field(...)
    rej_pcs: Union[int, float] = Field(...)
    rej_weight: Any = Field(...)
    pol_pcs: Union[int, float] = Field(...)
    pol_weight: Any = Field(...)
    yield_pct: Any = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLots(BaseModel):
    lot_code: str = Field(..., max_length=50)
    factory_id: Union[int, float] = Field(...)
    dispatch_date: str = Field(..., max_length=100)
    rough_pcs: Union[int, float] = Field(...)
    rough_weight: Any = Field(...)
    status: str = Field(..., max_length=20)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLotsId(BaseModel):
    id: str = Field(..., max_length=100)
    lot_code: str = Field(..., max_length=50)
    factory_id: Union[int, float] = Field(...)
    dispatch_date: str = Field(..., max_length=100)
    rough_pcs: Union[int, float] = Field(...)
    rough_weight: Any = Field(...)
    status: str = Field(..., max_length=20)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMmBracketEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_mm_bracket_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFactoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_factories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFactoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_factories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMmBracketEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_mm_bracket_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLotReceivesIdQueryParams(BaseModel):
    """Query parameter validation for get_lot_receives_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLotReceivesIdQueryParams(BaseModel):
    """Query parameter validation for delete_lot_receives_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
