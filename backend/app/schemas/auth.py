from pydantic import BaseModel, EmailStr
from typing import Optional
from app.models.usuario import RoleEnum


class LoginRequest(BaseModel):
    email: str
    senha: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UsuarioCreate(BaseModel):
    nome: str
    email: str
    senha: str
    role: RoleEnum = RoleEnum.vendedor


class UsuarioOut(BaseModel):
    id: int
    nome: str
    email: str
    role: RoleEnum
    ativo: bool

    class Config:
        from_attributes = True
