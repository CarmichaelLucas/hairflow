from datetime import date
from typing import List, Optional

from fastapi import (
    APIRouter,
    Depends,
    status,
    HTTPException
)

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.core.database import get_session
from hairflow.modules.scheduling.controllers.schemas.schedule_schema import (
    ScheduleInWeekRequest,
    ScheduleInWeekResponse,
    ScheduleRequest,
    ScheduleResponse,
    ScheduleUpdateRequest,
)
from hairflow.modules.scheduling.services.schedules.lister_in_week_service import ListerInWeekService
from hairflow.modules.scheduling.services.schedules.creator_reservation_service import CreatorReservationService
from hairflow.modules.scheduling.services.schedules.updater_reservation_schedule_at_service import UpdaterReservationScheduleAtService
from hairflow.modules.scheduling.services.schedules.get_all_schedule_by_filters_service import GetAllScheduleByFilstersService
from hairflow.modules.scheduling.services.schedules.updater_status_schedule_service import UpdaterStatusScheduleService

router = APIRouter()


@router.get(
    '/schedules/in_week',
    response_model=List[ScheduleInWeekResponse],
    status_code=status.HTTP_200_OK,
    summary='Buscar todos os Agedamentos da semana',
    description=(
        'Retornar todos os agendamentos da semana.'
    )
)
async def get_schedule_in_week(
    params: ScheduleInWeekRequest = Depends(),
    session: AsyncSession = Depends(get_session),
):
    try:
        service = ListerInWeekService(session=session)
        schedule_list = await service(schedule_date=params.schedule_date, user_id=params.user_id)

        return [ScheduleInWeekResponse(
            id=domain.id,
            schedule_date=domain.schedule_date,
            status=domain.status,
            start_schedule_at=domain.start_schedule_at,
            end_schedule_at=domain.end_schedule_at
        ) for domain in schedule_list]
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )

@router.post(
    '/schedule/reservations',
    response_model=ScheduleResponse,
    status_code=status.HTTP_201_CREATED,
    summary='Cria um agendamento de reserva com tempo de expiração',
    description=(
        'Retornar os dados do agendamento de reserva.'
    )
)
async def create_reservation_schedule(
    params: ScheduleRequest,
    session: AsyncSession = Depends(get_session),
):
    try:
        service = CreatorReservationService(session=session)
        schedule = await service(params=params)
        await session.commit()

        return ScheduleResponse(
            id=schedule.id,
            hairdresser_id=schedule.hairdresser_id,
            user_id=schedule.user_id,
            schedule_date=schedule.schedule_date,
            status=schedule.status,
            start_schedule_at=schedule.start_schedule_at,
            end_schedule_at=schedule.end_schedule_at
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )

@router.put(
    '/schedule/reservations',
    response_model=ScheduleResponse,
    status_code=status.HTTP_200_OK,
    summary='Atualiza um agendamento de reserva sem tempo de expiração',
    description=(
        'Retornar os dados do agendamento de reserva.'
    )
)
async def update_reservation_schedule(
    params: ScheduleUpdateRequest,
    session: AsyncSession = Depends(get_session),
):
    try:
        service = UpdaterReservationScheduleAtService(session=session)
        schedule = await service(params=params)
        await session.commit()

        return ScheduleResponse(
            id=schedule.id,
            hairdresser_id=schedule.hairdresser_id,
            user_id=schedule.user_id,
            schedule_date=schedule.schedule_date,
            status=schedule.status,
            start_schedule_at=schedule.start_schedule_at,
            end_schedule_at=schedule.end_schedule_at
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )

@router.get(
    '/schedules',
    response_model=Optional[List[ScheduleResponse]],
    status_code=status.HTTP_200_OK,
    summary='Lista os agendamentos por status e data de agendamento',
    description=(
        'Retornar os dados do agendamento'
    )
)
async def get_by_all(
    schedule_date: date,
    status: str | None = None,
    session: AsyncSession = Depends(get_session),
):
    try:
        service = GetAllScheduleByFilstersService(session=session)
        schedules = await service(schedule_date=schedule_date, status=status)

        return [ScheduleResponse(
            id=schedule.id,
            hairdresser_id=schedule.hairdresser_id,
            user_id=schedule.user_id,
            schedule_date=schedule.schedule_date,
            status=schedule.status,
            start_schedule_at=schedule.start_schedule_at,
            end_schedule_at=schedule.end_schedule_at
        ) for schedule in schedules]
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.put(
    '/schedules',
    response_model=dict,
    status_code=status.HTTP_200_OK,
    summary='Atualiza o status do agendamento.',
    description=(
        'Retornar os mensagem de sucesso.'
    )
)
async def update_status_schedule(
    schedule_id: int,
    schedule_status: str,
    session: AsyncSession = Depends(get_session),
):
    try:
        service = UpdaterStatusScheduleService(session=session)
        await service(schedule_id=schedule_id, schedule_status=schedule_status)
        await session.commit()

        return {'message': 'Agendamento atualizado com sucesso.'}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )