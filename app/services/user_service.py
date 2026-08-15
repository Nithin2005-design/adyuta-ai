from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User as UserModel
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import hash_password


class UserService:
    @staticmethod
    def get_user_by_email(db: Session, email: str) -> UserModel | None:
        return db.query(UserModel).filter(UserModel.email == email).first()

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> UserModel | None:
        return db.query(UserModel).filter(UserModel.id == user_id).first()

    @staticmethod
    def create_user(db: Session, user: UserCreate) -> UserModel:
        existing_user = UserService.get_user_by_email(db, user.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )
        hashed_pwd = hash_password(user.password)
        db_user = UserModel(
            name=user.name, age=user.age, email=user.email, hashed_password=hashed_pwd
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def list_users(db: Session, skip: int = 0, limit: int = 100) -> list[UserModel]:
        return db.query(UserModel).offset(skip).limit(limit).all()

    @staticmethod
    def search_users(db: Session, age: int) -> list[UserModel]:
        return db.query(UserModel).filter(UserModel.age == age).all()

    @staticmethod
    def update_user(db: Session, user_id: int, user_update: UserUpdate) -> UserModel:
        db_user = UserService.get_user_by_id(db, user_id)
        if not db_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )
        
        update_data = user_update.model_dump(exclude_unset=True)
        if "password" in update_data:
            update_data["hashed_password"] = hash_password(update_data.pop("password"))
        if "email" in update_data and update_data["email"] != db_user.email:
            existing_user = UserService.get_user_by_email(db, update_data["email"])
            if existing_user:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered",
                )

        for key, value in update_data.items():
            setattr(db_user, key, value)
            
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def delete_user(db: Session, user_id: int) -> None:
        db_user = UserService.get_user_by_id(db, user_id)
        if not db_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )
        db.delete(db_user)
        db.commit()
