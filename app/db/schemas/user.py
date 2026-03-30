from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    first_name: str = Field(min_length=3, max_length=50)
    last_name: str = Field(min_length=3, max_length=100)
    email: EmailStr = Field(max_length=100)
    password: str = Field(min_length=6, max_length=50)

class UserOutput(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr

class UserUpdate(BaseModel):
    id: int
    first_name: str | None = Field(min_length=3, max_length=50, default=None)
    last_name: str | None = Field(min_length=3, max_length=100, default=None)
    email: EmailStr | None = Field(max_length=100, default=None)
    password: str | None = Field(min_length=6, max_length=50, default=None)


class UserLogin(BaseModel):
    email:EmailStr
    password: str


class Tokens(BaseModel):
    access_token: str
    refresh_token: str
