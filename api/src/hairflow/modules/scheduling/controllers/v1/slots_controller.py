from typing import List, Optional
from datetime import datetime

from fastapi import (
    APIRouter,
    Depends,
    status,
    HTTPException
)

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.core.database import get_session
from hairflow.modules.scheduling.controllers.schemas.slot_schema import ListItemSlotsResponse, SlotRequest
from hairflow.modules.scheduling.services.products.get_process_time_service import GetProcessTimeService
from hairflow.modules.scheduling.services.slots.calculator_service import Calculator as SlotCalculator
from hairflow.modules.scheduling.services.slots.verify_occupied_slots_service import VerifyOccupiedSlotsService
from hairflow.modules.scheduling.services.hairdressers.lister_by_id_service import ListerByIdService

router = APIRouter()


@router.post(
    '/slots',
    response_model=ListItemSlotsResponse,
    status_code=status.HTTP_201_CREATED,
    summary='Buscar todas os slots por dia selecionado',
    description=(
        'Retorna slots disponivel para a cabelereira com possiveis horários no dia selecionado com o tempo de duração.'
    )
)
async def create_active_slots_by_schedule_date(
    params: SlotRequest,
    session: AsyncSession = Depends(get_session),
):
    try:
        service_product = GetProcessTimeService(session=session)
        service_verify_occupied_slots_service = VerifyOccupiedSlotsService(session=session)
        service_slot_calculator = SlotCalculator()
        service_hairdresser = ListerByIdService(session=session)

        hairdresser = await service_hairdresser(hairdresser_id=params.hairdresser_id)
        total_process_time = await service_product(product_ids=params.product_ids)
        busy_intervals = await service_verify_occupied_slots_service(
            hairdresser_id=params.hairdresser_id,
            schedule_date=params.schedule_date,
            start_time_rest_at=hairdresser.start_time_rest_at,
            end_time_rest_at=hairdresser.end_time_rest_at
        )

        slots_available = service_slot_calculator(
            schedule_date=params.schedule_date,
            start_work_time=hairdresser.start_time_work_at,
            end_work_time=hairdresser.end_time_work_at,
            busy_intervals=busy_intervals,
            process_time_in_seconds=total_process_time
        )

        return ListItemSlotsResponse(
            total_duration_time=total_process_time,
            slots=slots_available
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )
