from pydantic import BaseModel
from typing import Optional

class SignUpModel(BaseModel):
    id: Optional[int]
    username: str
    email: str
    password: str
    is_active: Optional[bool]
    is_staff: Optional[bool]

    class Config:
        orm_mode=True
        schema_extra={
            'example':{
                'username':'ulugbek',
                'email':'ulugbek@gmail.com',
                'password':'password1234',
                'is_staff':False,
                'is_active':True
            }
        }

    # id: Optional[int] = None
    # username: str
    # email: str
    # password: str
    # is_active: Optional[bool] = False
    # is_staff: Optional[bool] = False
    # model_config = {
    #     "from_attributes": True,   # eski orm_mode = True
    #     "json_schema_extra": {     # eski schema_extra
    #         "example": {
    #             "username": "ulugbek",
    #             "email": "ulugbek@gmail.com",
    #             "password": "password1234",
    #             "is_active": True,
    #             "is_staff": False
    #         }
    #     }
    # }



class LoginModel(BaseModel):
    username_or_email: str
    password: str


class OrderModel(BaseModel):
    id: Optional[int]
    quantity: int
    order_statuses: Optional[str] = 'PENDING'
    user_id: Optional[int]
    product_id: Optional[int]

    class Config:
        orm_mode=True
        schema_extra={
            'example':{
                'quantity':2,
            }
        }

class OrderStatusModel(BaseModel):
    order_statuses: Optional[str] = 'PENDING'
    
    class Config:
        orm_mode=True
        schema_extra={
            'example':{
                'order_statuses':'PENDING'
            }
        }

class ProductModel(BaseModel):
    id: Optional[int]
    name: str
    price: int
    
    class Config:
        orm_mode=True
        schema_extra={
            'example':{
                'name':'Uzbek plov',
                'price':30000
            }
        }

class ProductModelPatch(BaseModel):
    id: Optional[int]
    name: Optional[str]
    price: Optional[int]
    
    class Config:
        orm_mode=True
        schema_extra={
            'example':{
                'name':'Uzbek plov',
                'price':30000
            }
        }