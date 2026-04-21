import httpx
import json
from typing import List, Dict, Any
from sqlalchemy.orm import Session

from app.config import settings
from app.models.acessorio import Acessorio, ProdutoAcessorio
from app.models.produto import Produto
from app.models.equipamento import Equipamento, StatusEquipamentoEnum


async def sugerir_kit(
    db: Session,
    produto_id: int,
    quantidade: int = 1,
    contexto_adicional: str = "",
) -> Dict[str, Any]:
    produto = db.query(Produto).filter(Produto.id == produto_id).first()
    if not produto:
        return {"sugestao": "Produto não encontrado.", "itens": []}

    acessorios_compativeis = (
        db.query(ProdutoAcessorio)
        .filter(ProdutoAcessorio.produto_id == produto_id)
        .all()
    )

    disponiveis = []
    for pa in acessorios_compativeis:
        acessorio = db.query(Acessorio).filter(Acessorio.id == pa.acessorio_id).first()
        if acessorio:
            disponiveis.append({
                "id": acessorio.id,
                "part_number": acessorio.part_number,
                "descricao": acessorio.descricao,
                "obrigatorio": pa.obrigatorio,
                "quantidade_padrao": pa.quantidade,
            })

    atributos = {a.chave: a.valor for a in produto.atributos}

    prompt = f"""Você é um especialista em montagem de KITs para equipamentos de coleta de dados.

Equipamento solicitado: {produto.descricao} (PN: {produto.part_number})
Quantidade: {quantidade}
Tipo: {produto.tipo_produto}
Atributos: {json.dumps(atributos, ensure_ascii=False)}
{f"Contexto adicional: {contexto_adicional}" if contexto_adicional else ""}

Acessórios compatíveis disponíveis:
{json.dumps(disponiveis, ensure_ascii=False, indent=2)}

Monte o KIT ideal para este equipamento. Inclua todos os acessórios obrigatórios e sugira os opcionais relevantes.
Responda em JSON com o seguinte formato:
{{
  "descricao_kit": "...",
  "itens": [
    {{"acessorio_id": N, "part_number": "...", "descricao": "...", "quantidade": N, "motivo": "..."}}
  ],
  "observacoes": "..."
}}"""

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"{settings.ollama_url}/api/generate",
                json={
                    "model": settings.ollama_model,
                    "prompt": prompt,
                    "stream": False,
                    "format": "json",
                },
            )
            response.raise_for_status()
            result = response.json()
            return json.loads(result.get("response", "{}"))
    except Exception as e:
        return {
            "descricao_kit": f"KIT para {produto.descricao}",
            "itens": [
                {
                    "acessorio_id": pa["id"],
                    "part_number": pa["part_number"],
                    "descricao": pa["descricao"],
                    "quantidade": pa["quantidade_padrao"],
                    "motivo": "Acessório obrigatório" if pa["obrigatorio"] else "Acessório recomendado",
                }
                for pa in disponiveis
            ],
            "observacoes": f"Sugestão automática (IA indisponível: {str(e)})",
        }


async def buscar_por_atributos(db: Session, query: str) -> List[Dict[str, Any]]:
    from app.models.produto import ProdutoAtributo

    prompt = f"""Extraia palavras-chave técnicas da seguinte busca de equipamento:
"{query}"
Responda em JSON: {{"palavras_chave": ["...", "..."]}}"""

    palavras = []
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                f"{settings.ollama_url}/api/generate",
                json={"model": settings.ollama_model, "prompt": prompt, "stream": False, "format": "json"},
            )
            result = response.json()
            palavras = json.loads(result.get("response", "{}")).get("palavras_chave", [])
    except Exception:
        palavras = query.lower().split()

    resultados = []
    for palavra in palavras:
        atributos = (
            db.query(ProdutoAtributo)
            .filter(ProdutoAtributo.valor.ilike(f"%{palavra}%"))
            .all()
        )
        for attr in atributos:
            produto = db.query(Produto).filter(Produto.id == attr.produto_id).first()
            if produto:
                entry = {
                    "produto_id": produto.id,
                    "part_number": produto.part_number,
                    "descricao": produto.descricao,
                    "atributo_encontrado": f"{attr.chave}: {attr.valor}",
                }
                if entry not in resultados:
                    resultados.append(entry)

    return resultados
