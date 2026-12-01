from sqlalchemy.orm import Session
from src.repositories.category import CategoryRepository
from src.schemas.category import CategoriesSchema, CategoriesCreateSchema, CategoriesUpdateSchema

class CategoryNotFound(Exception):
    """Категория не найдена в БД"""

class CategoryService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.category_repository = CategoryRepository(db)

    def list_categories(self) -> list[CategoriesSchema]:
        categories_orm = self.category_repository.get_all()
        return [CategoriesSchema.model_validate(category) for category in categories_orm]

    def create_category(self, category_create: CategoriesCreateSchema) -> CategoriesSchema:
        category_orm = self.category_repository.create(name=category_create.name)
        self.db.commit()
        return CategoriesSchema.model_validate(category_orm)

    def update_category(self, category_id: str, category_update: CategoriesUpdateSchema) -> CategoriesSchema:
        category_for_update = self.category_repository.get_by_id(category_id=category_id)
        if not category_for_update:
                    raise CategoryNotFound("Категория не найдена")
        
        if category_update.name:
            category_for_update.name = category_update.name
        self.db.commit()
        return CategoriesSchema.model_validate(category_for_update)

    def delete_category(self, category_id: str) -> None:
        category_for_delete = self.category_repository.get_by_id(category_id=category_id)
        if not category_for_delete:
                            raise CategoryNotFound("Категория не найдена")
        
        self.category_repository.delete(category_for_delete)
        self.db.commit()