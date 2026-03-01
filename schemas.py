from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    birth_data: Optional[str]=None
    wallet_balance: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    birth_data: Optional[str]=None
    wallet_balance: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Astrologers(BaseModel):
    name: Optional[str]=None
    specialties: Optional[str]=None
    price_per_minute: Optional[float]=None
    rating_avg: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadAstrologers(BaseModel):
    name: Optional[str]=None
    specialties: Optional[str]=None
    price_per_minute: Optional[float]=None
    rating_avg: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Consultations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    astrologer_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadConsultations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    astrologer_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    consultation_id: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    comment: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    consultation_id: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    comment: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Remedies(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[float]=None
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRemedies(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[float]=None
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAstrologers(BaseModel):
    name: Optional[str]=None
    specialties: Optional[str]=None
    price_per_minute: Optional[Any]=None
    rating_avg: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAstrologersId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    specialties: Optional[str]=None
    price_per_minute: Optional[Any]=None
    rating_avg: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRemedies(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[Any]=None
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemediesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[Any]=None
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: Union[int, float] = Field(...)
    consultation_id: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    comment: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    birth_data: Optional[str]=None
    wallet_balance: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutConsultationsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    astrologer_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    birth_data: Optional[str]=None
    wallet_balance: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    consultation_id: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    comment: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostConsultations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    astrologer_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRemediesIdQueryParams(BaseModel):
    """Query parameter validation for get_remedies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAstrologersIdQueryParams(BaseModel):
    """Query parameter validation for delete_astrologers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetConsultationsIdQueryParams(BaseModel):
    """Query parameter validation for get_consultations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRemediesIdQueryParams(BaseModel):
    """Query parameter validation for delete_remedies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAstrologersIdQueryParams(BaseModel):
    """Query parameter validation for get_astrologers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteConsultationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_consultations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
