from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.menu import (
    Category, CategoryCreate, CategoryUpdate,
    MenuItem, MenuItemCreate, MenuItemUpdate
)
from app.crud.menu import (
    get_categories, get_category, create_category, update_category, delete_category,
    get_menu_items, get_menu_item, create_menu_item, update_menu_item, delete_menu_item
)
from app.api.dependencies import get_current_active_user, get_current_admin_user

router = APIRouter(prefix="/menu", tags=["menu"])

# Categories endpoints
@router.get("/categories/", response_model=List[Category])
def read_categories(
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    db: Session = Depends(get_db)
):
    categories = get_categories(db, skip=skip, limit=limit, active_only=active_only)
    return categories

@router.get("/categories/{category_id}", response_model=Category)
def read_category(category_id: int, db: Session = Depends(get_db)):
    db_category = get_category(db, category_id)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return db_category

@router.post("/categories/", response_model=Category, status_code=status.HTTP_201_CREATED)
def create_new_category(
    category: CategoryCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_admin_user)
):
    return create_category(db=db, category=category)

@router.put("/categories/{category_id}", response_model=Category)
def update_existing_category(
    category_id: int,
    category_update: CategoryUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_admin_user)
):
    db_category = update_category(db, category_id, category_update)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return db_category

@router.delete("/categories/{category_id}")
def delete_existing_category(
    category_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_admin_user)
):
    db_category = delete_category(db, category_id)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"message": "Category deleted successfully"}

# Menu items endpoints
@router.get("/items/", response_model=List[MenuItem])
def read_menu_items(
    skip: int = 0,
    limit: int = 100,
    category_id: int = Query(None, description="Filter by category"),
    available_only: bool = True,
    vegetarian_only: bool = False,
    db: Session = Depends(get_db)
):
    items = get_menu_items(
        db, 
        skip=skip, 
        limit=limit,
        category_id=category_id,
        available_only=available_only,
        vegetarian_only=vegetarian_only
    )
    return items

@router.get("/items/{item_id}", response_model=MenuItem)
def read_menu_item(item_id: int, db: Session = Depends(get_db)):
    db_item = get_menu_item(db, item_id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return db_item

@router.post("/items/", response_model=MenuItem, status_code=status.HTTP_201_CREATED)
def create_new_menu_item(
    menu_item: MenuItemCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_admin_user)
):
    return create_menu_item(db=db, menu_item=menu_item)

@router.put("/items/{item_id}", response_model=MenuItem)
def update_existing_menu_item(
    item_id: int,
    item_update: MenuItemUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_admin_user)
):
    db_item = update_menu_item(db, item_id, item_update)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return db_item

@router.delete("/items/{item_id}")
def delete_existing_menu_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_admin_user)
):
    db_item = delete_menu_item(db, item_id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return {"message": "Menu item deleted successfully"}