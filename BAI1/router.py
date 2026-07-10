from fastapi import status, APIRouter,Depends
from sqlalchemy.orm import Session
from typing import List
from buildresponse import build_response
from service import create_menu_items,show_menu,show_menu_item,delete_menu_item,update_menu_item
from schema import APIResponse,DishSchemaResponse,DishSchemaRequest,DishSchemaUpdate
from database import get_db

router = APIRouter()
@router.post("/menu-items",status_code=status.HTTP_201_CREATED,response_model=APIResponse[DishSchemaResponse])
def create_new_item(dish:DishSchemaRequest, db:Session=Depends(get_db)):
    result = create_menu_items(dish,db)

    return build_response(status.HTTP_201_CREATED,"Create menu item succesful",result)


@router.get("/menu-items",status_code=status.HTTP_200_OK,response_model=APIResponse[List[DishSchemaResponse]])
def get_all_menu_items(db:Session=Depends(get_db)):
    result = show_menu(db)

    return build_response(status.HTTP_200_OK,"Get menu successful",result)


@router.get("/menu-items/{id}",status_code=status.HTTP_200_OK,response_model=APIResponse[DishSchemaResponse])
def get_menu_item(id:int, db:Session=Depends(get_db)):
    result = show_menu_item(id,db)
    
    return build_response(status.HTTP_200_OK,"Get menu item successful",result)


@router.delete("/menu-items/{id}",status_code=status.HTTP_200_OK,response_model=APIResponse[DishSchemaResponse])
def del_item(id:int, db:Session=Depends(get_db)):
    result = delete_menu_item(id,db)

    return build_response(status.HTTP_200_OK,"Delete menu item succesful",result)


@router.put("/menu-items/{id}",status_code=status.HTTP_200_OK,response_model=APIResponse[DishSchemaResponse])
def change_menu_item(id:int,dish:DishSchemaUpdate, db:Session=Depends(get_db)):
    result = update_menu_item(id,dish,db)
    
    return build_response(status.HTTP_200_OK,"Change menu item successful",result)