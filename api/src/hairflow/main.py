from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi_pagination import add_pagination
from fastapi_pagination.utils import disable_installed_extensions_check

from hairflow.modules.accounts import router as router_accounts
from hairflow.modules.operations import router as router_operations
from hairflow.modules.scheduling import router as router_scheduling

@asynccontextmanager
async def lifespan(app):
    yield

app = FastAPI(
    title='HairFlow API',
    version='1.0.0',
    description='Agendamentos para um salão de cabelereiro',
    lifespan=lifespan,
)

app.include_router(router_accounts)
app.include_router(router_operations)
app.include_router(router_scheduling)

disable_installed_extensions_check()
add_pagination(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
