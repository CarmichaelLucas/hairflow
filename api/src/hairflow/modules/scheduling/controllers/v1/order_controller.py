from fastapi import (
    APIRouter,
    Depends,
    status,
    HTTPException
)

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.core.database import get_session

from hairflow.modules.scheduling.controllers.schemas.order_schema import OrderRequest
from hairflow.modules.scheduling.services.schedules.updater_reservation_service import UpdaterReservationService
from hairflow.modules.scheduling.services.orders.creator_service import CreatorService
from hairflow.modules.scheduling.services.products.get_total_price_service import GetTotalPriceService
from hairflow.modules.scheduling.services.orders.creator_relationship_products_service import CreatorService as CreatorRelationshipService

router = APIRouter()


@router.post(
    '/orders',
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary='Efetiva o agendamento com vinculo de uma Ordem com os produtos',
    description=(
        'Retornar apenas uma mensagem de sucesso.'
    )
)
async def create_order(
    params: OrderRequest,
    session: AsyncSession = Depends(get_session),
):
    try:
        service_products = GetTotalPriceService(session=session)
        total_price = await service_products(product_ids=params.product_ids)

        service_order = CreatorService(session=session)
        order = await service_order(schedule_id=params.schedule_id, total_price=total_price)

        service_relationship = CreatorRelationshipService(session=session)
        await service_relationship(order_id=order.id, product_ids=params.product_ids)

        service_schedule = UpdaterReservationService(session=session)
        await service_schedule(schedule_id=params.schedule_id)
        await session.commit()
        
        return {'message': 'Ordem criada com sucesso!'}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )
