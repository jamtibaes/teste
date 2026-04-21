from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timezone
import io
import csv

from app.database import get_db
from app.models.produto import Produto, ProdutoAtributo, Categoria
from app.schemas.produto import (
    ProdutoCreate, ProdutoUpdate, ProdutoOut,
    CategoriaCreate, CategoriaOut, ProdutoAtributoCreate,
)
from app.schemas.acessorio import ProdutoAcessorioCreate, ProdutoAcessorioOut

router = APIRouter(prefix="/produtos", tags=["produtos"])


@router.get("/categorias", response_model=List[CategoriaOut])
def listar_categorias(db: Session = Depends(get_db)):
    return db.query(Categoria).filter(Categoria.deleted_at == None).all()


@router.post("/categorias", response_model=CategoriaOut, status_code=201)
def criar_categoria(payload: CategoriaCreate, db: Session = Depends(get_db)):
    obj = Categoria(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/", response_model=List[ProdutoOut])
def listar(db: Session = Depends(get_db)):
    return db.query(Produto).filter(Produto.deleted_at == None).all()


@router.post("/", response_model=ProdutoOut, status_code=201)
def criar(payload: ProdutoCreate, db: Session = Depends(get_db)):
    atributos = payload.atributos or []
    data = payload.model_dump(exclude={"atributos"})
    obj = Produto(**data)
    db.add(obj)
    db.flush()
    for a in atributos:
        db.add(ProdutoAtributo(produto_id=obj.id, **a.model_dump()))
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{id}", response_model=ProdutoOut)
def obter(id: int, db: Session = Depends(get_db)):
    obj = db.query(Produto).filter(Produto.id == id, Produto.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Produto não encontrado")
    return obj


@router.patch("/{id}", response_model=ProdutoOut)
def atualizar(id: int, payload: ProdutoUpdate, db: Session = Depends(get_db)):
    obj = db.query(Produto).filter(Produto.id == id, Produto.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Produto não encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{id}", status_code=204)
def deletar(id: int, db: Session = Depends(get_db)):
    obj = db.query(Produto).filter(Produto.id == id, Produto.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Produto não encontrado")
    obj.deleted_at = datetime.now(timezone.utc)
    db.commit()


@router.get("/{id}/acessorios", response_model=List[ProdutoAcessorioOut])
def listar_acessorios(id: int, db: Session = Depends(get_db)):
    from app.models.acessorio import ProdutoAcessorio
    return db.query(ProdutoAcessorio).filter(ProdutoAcessorio.produto_id == id).all()


@router.post("/{id}/acessorios", response_model=ProdutoAcessorioOut, status_code=201)
def adicionar_acessorio(id: int, payload: ProdutoAcessorioCreate, db: Session = Depends(get_db)):
    from app.models.acessorio import ProdutoAcessorio
    obj = ProdutoAcessorio(produto_id=id, **payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.post("/{id}/atributos", status_code=201)
def adicionar_atributo(id: int, payload: ProdutoAtributoCreate, db: Session = Depends(get_db)):
    obj = ProdutoAtributo(produto_id=id, **payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return {"id": obj.id, "chave": obj.chave, "valor": obj.valor}
