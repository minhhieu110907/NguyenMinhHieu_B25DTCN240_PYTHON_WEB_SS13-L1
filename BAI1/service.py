from sqlalchemy.orm import Session
from schema import DishSchemaRequest,DishSchemaResponse,DishSchemaUpdate
from model import MenuItem
from exceptions import ErrorFactory

def create_menu_items(dish:DishSchemaRequest, db:Session):
    dishItem = db.query(MenuItem).filter(dish.dish_code == MenuItem.dish_code).first()


    if dishItem: 
        raise ErrorFactory.duplicate("Dish")
    
    new_dish = MenuItem(**dish.model_dump())

    try:
        db.add(new_dish)
        db.commit()
        db.refresh(new_dish)

        return DishSchemaResponse.model_validate(new_dish)
    
    except:
        db.rollback()
        raise 


def show_menu(db:Session):
    items = db.query(MenuItem).all()

    return [
        DishSchemaResponse.model_validate(item)
        for item in items
    ]

def show_menu_item(id: int, db: Session):
    item = db.query(MenuItem).filter(MenuItem.id == id).first()


    if not item:
        raise ErrorFactory.not_found("Item")
    
    return DishSchemaResponse.model_validate(item)


def delete_menu_item(id: int, db: Session):
    item = db.query(MenuItem).filter(MenuItem.id == id).first()


    if not item:
        raise ErrorFactory.not_found("Item")
    
    deleted_item = DishSchemaResponse.model_validate(item)

    try:
        db.delete(item)
        db.commit()

        return deleted_item
    except:
        db.rollback()
        raise


def update_menu_item(id: int, dish:DishSchemaUpdate,db: Session):
    item = db.query(MenuItem).filter(MenuItem.id == id).first()

    if not item:
        raise ErrorFactory.not_found("Item")
    
    update_data = dish.model_dump(exclude_unset=True)

    if "dish_code" in update_data:

        existed = db.query(MenuItem).filter(
            MenuItem.dish_code == update_data["dish_code"],
            MenuItem.id != id
        ).first()


        if existed:
            raise ErrorFactory.duplicate("Dish code")
        
    try:
        for key,value in update_data.items():
            setattr(item,key,value)

        db.commit()
        db.refresh(item)

        return DishSchemaResponse.model_validate(item)
    
    except: 
        db.rollback()
        raise