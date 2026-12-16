from typing import List, Optional

from fastapi import (
    APIRouter,
    Depends,
    status,
    HTTPException
)

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.core.database import get_session
from hairflow.modules.operations.controllers.schemas.hairdresser_schema import HairdresserResponse
from hairflow.modules.operations.services.hairdressers.lister_all_service import ListerAllService

router = APIRouter()


@router.get(
    '/hairdressers',
    response_model=Optional[List[HairdresserResponse]],
    status_code=status.HTTP_200_OK,
    summary='Buscar todas as cabelereiras',
    description=(
        'Retorna as cabelereiras com id e nome.'
    )
)
async def get_all_hairdressers(
    session: AsyncSession = Depends(get_session),
):
    try:
        hairdresser_service = ListerAllService(session=session)
        domain_list = await hairdresser_service()

        return [HairdresserResponse(
            id=domain.id,
            name=domain.name
        ) for domain in domain_list]
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
