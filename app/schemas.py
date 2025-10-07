from pydantic import BaseModel, EmailStr

# User Schemas
class UserBase(BaseModel):
    name: str
    email: EmailStr

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class User(UserBase):
    id: int
    class Config:
        from_attributes = True

# Post Schemas
class PostBase(BaseModel):
    title: str
    content: str

class PostCreate(PostBase):
    pass

class Post(PostBase):
    id: int
    owner_id: int


    class Config:
        from_attributes = True
