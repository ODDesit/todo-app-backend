from fastapi import APIRouter, status, Depends, HTTPException
from src.schemas.category import CategoriesSchema, CategoriesCreateSchema, CategoriesUpdateSchema
from src.services.category import CategoryService, CategoryNotFound
from src.api.dependencies import get_category_service

router = APIRouter(prefix='/categories')

@router.get('')
def read_categories(category_service: CategoryService = Depends(get_category_service)) -> list[CategoriesSchema]:
    return category_service.list_categories()

@router.post('', status_code=status.HTTP_201_CREATED)
def create_categories(
    payload: CategoriesCreateSchema,
    category_service: CategoryService = Depends(get_category_service)
) -> CategoriesSchema:
    return category_service.create_category(category_create=payload)

@router.patch('/{category_id}')
def update_category(
    category_id,
    payload: CategoriesUpdateSchema,
    category_service: CategoryService = Depends(get_category_service)
) -> CategoriesSchema:
    try:
        return category_service.update_category(category_id=category_id, category_update=payload)
    except CategoryNotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

@router.delete('/{category_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_category(
    category_id,
    category_service: CategoryService = Depends(get_category_service)
) -> None:
    try:
        return category_service.delete_category(category_id=category_id)
    except CategoryNotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)