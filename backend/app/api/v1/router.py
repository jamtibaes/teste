from fastapi import APIRouter

from app.api.v1.endpoints import (
    auth, dashboard, fornecedores, clientes, produtos,
    acessorios, equipamentos, contratos, localizacoes,
    recebimentos, reservas, movimentacoes, inventarios, ia,
)

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(auth.router)
api_router.include_router(dashboard.router)
api_router.include_router(fornecedores.router)
api_router.include_router(clientes.router)
api_router.include_router(produtos.router)
api_router.include_router(acessorios.router)
api_router.include_router(equipamentos.router)
api_router.include_router(contratos.router)
api_router.include_router(localizacoes.router)
api_router.include_router(recebimentos.router)
api_router.include_router(reservas.router)
api_router.include_router(movimentacoes.router)
api_router.include_router(inventarios.router)
api_router.include_router(ia.router)
