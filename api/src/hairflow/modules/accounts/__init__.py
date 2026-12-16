from fastapi import APIRouter

from hairflow.modules.accounts.controllers.v1.user_controller import router as router_user_v1

PREFIX = '/api/v1'

router = APIRouter()

router.include_router(router_user_v1, prefix=PREFIX, tags=['Accounts'])
