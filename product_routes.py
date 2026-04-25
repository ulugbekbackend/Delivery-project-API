from fastapi import APIRouter, Depends, status
from fastapi_jwt_auth import AuthJWT
from models import User, Product
from schemas import ProductModel, ProductModelPatch
from database import session, engine
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import HTTPException



product_router=APIRouter(
    prefix='/product'
)


@product_router.post('/create', status_code=status.HTTP_201_CREATED)
async def create_product(product: ProductModel, Authorize: AuthJWT=Depends()):
    """Add new product"""
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                            detail='Enter valid access token')
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()

    if user.is_staff:
        new_product=Product(
            name=product.name,
            price=product.price
        )
        session.add(new_product)
        session.commit()

        response={
            'success':True,
            'code':201,
            'message':"Product is created successfully",
            'data':{
                'id':new_product.id,
                'name':new_product.name,
                'price':new_product.price
            }
        }
        return jsonable_encoder(response)
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail="Only SuperAdmin can add new product")


@product_router.get('/list', status_code=status.HTTP_200_OK)
async def all_product_list(Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Enter valid access token')
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()

    if user.is_staff:
        products=session.query(Product).all()
        custom_data=[
            {
                'id':product.id,
                'name':product.name,
                'price':product.price,
            }
            for product in products
        ]
        return jsonable_encoder(custom_data)
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only SuperAdmin can see all products")


@product_router.get('/{id}', status_code=status.HTTP_200_OK)
async def get_product_by_id(id: int, Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                            detail='Enter valid access token')
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()

    if user.is_staff:
        product=session.query(Product).filter(Product.id == id).first()
        if product:
            custom_data={
                    'id':product.id,
                    'name':product.name,
                    'price':product.price,
                }
            return jsonable_encoder(custom_data)
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                                detail=f"Product with {id} ID is not found")
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail="Only SuperAdmin is allowed to this request")


@product_router.delete('/{id}/delete', status_code=status.HTTP_204_NO_CONTENT)
async def delete_product_by_id(id: int, Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                            detail='Enter valid access token')
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()

    if user.is_staff:
        product=session.query(Product).filter(Product.id == id).first()
        if product:
            session.delete(product)
            session.commit()
            response={
                'success':True,
                'code':204,
                'message':"Product is deleted successfully",
                'data':None
            }
            return jsonable_encoder(response)
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                                detail=f"Product with {id} ID is not found")
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail="Only SuperAdmin is allowed to delete product")


@product_router.put('/{id}/update', status_code=status.HTTP_200_OK)
async def update_product_by_id(id: int, update_data:ProductModel, Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                            detail='Enter valid access token')
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()

    if user.is_staff:
        product=session.query(Product).filter(Product.id == id).first()
        if product:
            # update product 
            for key, value in update_data.dict(exclude_unset=True).items():
                setattr(product, key, value)
            session.commit()
            response={
                'success':True,
                'code':204,
                'message':"Product is updated successfully",
                'data':{
                    'id':product.id,
                    'name':product.name,
                    'price':product.price,
                }
            }
            return jsonable_encoder(response)
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                                detail=f"Product with {id} ID is not found")
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail="Only SuperAdmin is allowed to update product")

@product_router.patch('/{id}/update', status_code=status.HTTP_200_OK)
async def update_product_by_id(id: int, update_data:ProductModelPatch, Authorize: AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                            detail='Enter valid access token')
    current_user=Authorize.get_jwt_subject()
    user=session.query(User).filter(User.username == current_user).first()

    if user.is_staff:
        product=session.query(Product).filter(Product.id == id).first()
        if product:
            # update product 
            for key, value in update_data.dict(exclude_unset=True).items():
                setattr(product, key, value)
            session.commit()
            response={
                'success':True,
                'code':204,
                'message':"Product is updated successfully",
                'data':{
                    'id':product.id,
                    'name':product.name,
                    'price':product.price,
                }
            }
            return jsonable_encoder(response)
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                                detail=f"Product with {id} ID is not found")
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail="Only SuperAdmin is allowed to update product")
