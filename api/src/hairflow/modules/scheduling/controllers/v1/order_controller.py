from typing import List

from fastapi import (
    APIRouter,
    Depends,
    status,
    HTTPException
)

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.core.database import get_session

from hairflow.modules.scheduling.controllers.schemas.order_schema import OrderRequest, OrderProductResponse, ProductOrderResponse
from hairflow.modules.scheduling.services.schedules.updater_reservation_service import UpdaterReservationService
from hairflow.modules.scheduling.services.orders.creator_service import CreatorService
from hairflow.modules.scheduling.services.products.get_total_price_service import GetTotalPriceService
from hairflow.modules.scheduling.services.orders.creator_relationship_products_service import CreatorService as CreatorRelationshipService
from hairflow.modules.scheduling.services.orders.get_order_by_schedule_id_service import GetOrderByScheduleIdService
from hairflow.modules.scheduling.services.products.get_by_order_id_service import GetByOrderIdService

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

@router.get(
    '/schedule/{schedule_id}/orders',
    response_model=OrderProductResponse,
    status_code=status.HTTP_200_OK,
    summary='Lista o agendamento com valores de ordem e produtos.',
    description=(
        'Retornar os dados do agendamento, ordem e produtos'
    )
)
async def get_order_products_by_schedule(
    schedule_id: int,
    session: AsyncSession = Depends(get_session),
):
    try:
        service = GetOrderByScheduleIdService(session=session)
        data = await service(schedule_id=schedule_id)

        return OrderProductResponse(
            order_id=data.order_id,
            order_total_price=data.order_total_price,
            hairdresser_name=data.hairdresser_name,
            user_name=data.user_name,
            user_email=data.user_email,
            user_phone=data.user_phone,
            schedule_date=data.schedule_date,
            schedule_id=data.schedule_id
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.get(
    '/order/{order_id}/products',
    response_model=List[ProductOrderResponse],
    status_code=status.HTTP_200_OK,
    summary='Lista o agendamento com valores de ordem e produtos.',
    description=(
        'Retornar os dados do agendamento, ordem e produtos'
    )
)
async def get_products_by_order(
    order_id: int,
    session: AsyncSession = Depends(get_session),
):
    try:
        service = GetByOrderIdService(session=session)
        data = await service(order_id=order_id)

        return [ProductOrderResponse(
            id=product.id,
            description=product.description,
            price=product.price,
            process_time=product.process_time
        ) for product in data]
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
