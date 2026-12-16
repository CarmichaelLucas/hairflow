from fastapi import APIRouter

from hairflow.modules.operations.controllers.v1.hairdresser_controller import router as router_hairdresser_v1
from hairflow.modules.operations.controllers.v1.product_controller import router as router_product_v1

PREFIX = '/api/v1'

router = APIRouter()

router.include_router(router_hairdresser_v1, prefix=PREFIX, tags=['Operations'])
router.include_router(router_product_v1, prefix=PREFIX, tags=['Operations'])
