from fastapi import APIRouter

from hairflow.modules.scheduling.controllers.v1.slots_controller import router as router_slots_v1
from hairflow.modules.scheduling.controllers.v1.schedule_controller import router as router_schedule_v1
from hairflow.modules.scheduling.controllers.v1.order_controller import router as router_order_v1

PREFIX = '/api/v1'

router = APIRouter()

router.include_router(router_slots_v1, prefix=PREFIX, tags=['Scheduling'])
router.include_router(router_schedule_v1, prefix=PREFIX, tags=['Scheduling'])
router.include_router(router_order_v1, prefix=PREFIX, tags=['Scheduling'])
