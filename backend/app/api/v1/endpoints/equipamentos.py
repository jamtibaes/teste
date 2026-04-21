from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timezone
import io
import csv

from app.database import get_db
from app.models.equipamento import Equipamento, StatusEquipamentoEnum
from app.schemas.equipamento import EquipamentoCreate, EquipamentoUpdate, EquipamentoOut

router = APIRouter(prefix="/equipamentos", tags=["equipamentos"])


@router.get("/", response_model=List[EquipamentoOut])
def listar(
    status: Optional[StatusEquipamentoEnum] = None,
    produto_id: Optional[int] = None,
    apenas_demonstracao: Optional[bool] = None,
    db: Session = Depends(get_db),
):
    q = db.query(Equipamento).filter(Equipamento.deleted_at == None)
    if status:
        q = q.filter(Equipamento.status == status)
    if produto_id:
        q = q.filter(Equipamento.produto_id == produto_id)
    if apenas_demonstracao is not None:
        q = q.filter(Equipamento.apenas_demonstracao == apenas_demonstracao)
    return q.all()


@router.post("/", response_model=EquipamentoOut, status_code=201)
def criar(payload: EquipamentoCreate, db: Session = Depends(get_db)):
    obj = Equipamento(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/template-csv")
def download_template():
    from fastapi.responses import StreamingResponse
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["produto_id", "serial_number", "patrimonio", "rfid_tag", "proprietario_tipo", "status", "nf", "data_entrada", "observacao"])
    writer.writerow([1, "SN123456", "PAT001", "", "quebeck", "estoque", "NF-001", "2024-01-15", "Exemplo"])
    output.seek(0)
    return StreamingResponse(
        io.BytesIO(output.getvalue().encode("utf-8-sig")),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=template_equipamentos.csv"},
    )


@router.post("/importar-csv")
async def importar_csv(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()
    reader = csv.DictReader(io.StringIO(content.decode("utf-8-sig")))
    criados = []
    erros = []
    for i, row in enumerate(reader, start=2):
        try:
            data = {k: v or None for k, v in row.items() if v != ""}
            if "produto_id" in data:
                data["produto_id"] = int(data["produto_id"])
            obj = Equipamento(**data)
            db.add(obj)
            db.flush()
            criados.append(obj.id)
        except Exception as e:
            erros.append({"linha": i, "erro": str(e)})
    db.commit()
    return {"criados": len(criados), "erros": erros}


@router.get("/{id}", response_model=EquipamentoOut)
def obter(id: int, db: Session = Depends(get_db)):
    obj = db.query(Equipamento).filter(Equipamento.id == id, Equipamento.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Equipamento não encontrado")
    return obj


@router.patch("/{id}", response_model=EquipamentoOut)
def atualizar(id: int, payload: EquipamentoUpdate, db: Session = Depends(get_db)):
    obj = db.query(Equipamento).filter(Equipamento.id == id, Equipamento.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Equipamento não encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{id}", status_code=204)
def deletar(id: int, db: Session = Depends(get_db)):
    obj = db.query(Equipamento).filter(Equipamento.id == id, Equipamento.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Equipamento não encontrado")
    obj.deleted_at = datetime.now(timezone.utc)
    db.commit()


@router.get("/{id}/historico")
def historico(id: int, db: Session = Depends(get_db)):
    from app.models.movimentacao import Movimentacao
    return db.query(Movimentacao).filter(Movimentacao.equipamento_id == id).order_by(Movimentacao.data.desc()).all()
