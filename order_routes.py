from fastapi import APIRouter, Depends, status
from fastapi_jwt_auth import AuthJWT
from models import Order, User, Product
from schemas import OrderModel, OrderStatusModel
from database import session, engine
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import HTTPException



order_router=APIRouter(
    prefix='/order'
)

@order_router.get('/')
async def welcome_order(Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Enter valid access token')
    
    return {'message':'Bu buyurtmalar sahifasi'}


@order_router.post('/make', status_code=status.HTTP_201_CREATED)
async def make_order(order: OrderModel, Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Enter valid access token')
    
    currunt_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == currunt_user).first()
    new_order=Order(
        quantity=order.quantity,
        product_id=order.product_id
    )

    new_order.user=user
    session.add(new_order)
    session.commit()
    response={
        'success':True,
        'code':201,
        'message':"Order is created successfully",
        'data':{
            'id':new_order.id,
            'product':{
                    'id':new_order.product.id,
                    'name':new_order.product.name,
                    'price':new_order.product.price,
                },
            'quantity':new_order.quantity,
            'order_statuses':new_order.order_statuses.value,
            'total_price': new_order.quantity * new_order.product.price
        }
    }
    return jsonable_encoder(response)


@order_router.get('/list', status_code=status.HTTP_200_OK)
async def all_order_list(Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Enter valid access token')
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()

    if user.is_staff:
        orders=session.query(Order).all()
        custom_data=[
            {
                'id':order.id,
                'user':{
                    'id':order.user.id,
                    'username':order.user.username,
                    'email':order.user.email,
                },
                'product':{
                    'id':order.product.id,
                    'name':order.product.name,
                    'price':order.product.price,
                },
                'quantity':order.quantity,
                'order_statuses':order.order_statuses.value,
                'total_price': order.quantity * order.product.price

            }
            for order in orders
        ]
        return jsonable_encoder(custom_data)
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only SuperAdmin can see all orders")


@order_router.get('/{id}', status_code=status.HTTP_200_OK)
async def get_order_by_id(id: int, Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Enter valid access token')
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()

    if user.is_staff:
        order=session.query(Order).filter(Order.id == id).first()
        if order:
            custom_data={
                    'id':order.id,
                    'user':{
                        'id':order.user.id,
                        'username':order.user.username,
                        'email':order.user.email,
                    },
                    'product':{
                        'id':order.product.id,
                        'name':order.product.name,
                        'price':order.product.price,
                    },
                    'quantity':order.quantity,
                    'order_statuses':order.order_statuses.value,
                    'total_price': order.quantity * order.product.price
                }
            return jsonable_encoder(custom_data)
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                                detail=f"Order with {id} ID is not found")
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only SuperAdmin is allowed to this request")


@order_router.get('/user/orders', status_code=status.HTTP_200_OK)
async def get_user_orders(Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Enter valid access token')
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()
    orders=user.orders
    if orders:
        custom_data=[
            {
                'id':order.id,
                'user':{
                    'id':order.user.id,
                    'username':order.user.username,
                    'email':order.user.email,
                },
                'product':{
                    'id':order.product.id,
                    'name':order.product.name,
                    'price':order.product.price,
                },
                'quantity':order.quantity,
                'order_statuses':order.order_statuses.value,
                'total_price': order.quantity * order.product.price

            }
            for order in orders
        ]
        return jsonable_encoder(custom_data)
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Not found order")


@order_router.get('/user/order/{id}', status_code=status.HTTP_200_OK)
async def get_user_order_by_id(id: int, Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Enter valid access token')
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()
    order=session.query(Order).filter(Order.id == id, Order.user == user).first()
    # if user.is_staff:
    if order:
        custom_data={
                'id':order.id,
                'user':{
                    'id':order.user.id,
                    'username':order.user.username,
                    'email':order.user.email,
                },
                'product':{
                    'id':order.product.id,
                    'name':order.product.name,
                    'price':order.product.price,
                },
                'quantity':order.quantity,
                'order_statuses':order.order_statuses.value,
                'total_price': order.quantity * order.product.price
            }
        return jsonable_encoder(custom_data)
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"Order with {id} ID is not found")


@order_router.put('/{id}/update', status_code=status.HTTP_200_OK)
async def update_order_by_id(id: int, update_order_data: OrderModel, Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Enter valid access token')
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()
    
    order=session.query(Order).filter(Order.id == id).first()
    if order.user != user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail="Siz boshqa foydalanuvchilarning buyurtmalarini ozgartira olmaysiz")
    order.quantity= update_order_data.quantity
    order.product_id= update_order_data.product_id
    session.commit()
    custom_data={
        'success':True,
        'code':200,
        'message':"Malumotlar muvafaqqiyatli ozgartirildi",
        'data':{
            'id':order.id,
            'user':{
                'id':order.user.id,
                'username':order.user.username,
                'email':order.user.email,
            },
            'product':{
                'id':order.product.id,
                'name':order.product.name,
                'price':order.product.price,
            },
            'quantity':order.quantity,
            'order_statuses':order.order_statuses.value,
            'total_price': order.quantity * order.product.price
        }
    }
    return jsonable_encoder(custom_data)


@order_router.patch('/{id}/update-status', status_code=status.HTTP_200_OK)
async def update_order_status_by_id(id: int, update_order_data: OrderStatusModel, Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Enter valid access token')
    
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()
    
    order=session.query(Order).filter(Order.id == id).first()
    if order.user != user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail="Siz boshqa foydalanuvchilarning buyurtmalarini ozgartira olmaysiz")
    order.order_statuses= update_order_data.order_statuses
    session.commit()
    custom_data={
        'success':True,
        'code':200,
        'message':"buyurtma statusi muvafaqqiyatli ozgartirildi",
        'data':{
            'id':order.id,
            'user':{
                'id':order.user.id,
                'username':order.user.username,
                'email':order.user.email,
            },
            'product':{
                'id':order.product.id,
                'name':order.product.name,
                'price':order.product.price,
            },
            'quantity':order.quantity,
            'order_statuses':order.order_statuses.value,
            'total_price': order.quantity * order.product.price
        }
    }
    return jsonable_encoder(custom_data)


@order_router.delete('/{id}/delete', status_code=status.HTTP_204_NO_CONTENT)
async def delete_order_by_id(id: int, Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Enter valid access token')
    
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()
    
    order=session.query(Order).filter(Order.id == id).first()
    if order.user != user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail="Siz boshqa foydalanuvchilarning buyurtmalarini o'chira olmaysiz")
    if order.order_statuses != "PENDING":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail="Siz yo'lga chiqqan va yetkazilgan buyurtmalarini o'chira olmaysiz")
    session.delete(order)
    session.commit()
    custom_data={
        'success':True,
        'code':204,
        'message':"User order is successfully deleted",
        'data':None
    }
    return jsonable_encoder(custom_data)
