from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class MaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time


class ReadMaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[datetime.time]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: Optional[str]=None
    mobile: Optional[str]=None
    password: Optional[str]=None
    int_desc: Optional[Union[int, float]]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    mobile: Optional[str]=None
    password: Optional[str]=None
    int_desc: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailLogin(BaseModel):
    mobile: str = Field(..., max_length=100)
    int_desc: Union[int, float] = Field(...)
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailVerify(BaseModel):
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
