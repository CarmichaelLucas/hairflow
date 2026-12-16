from typing import List, Optional

from fastapi import (
    APIRouter,
    Depends,
    status,
    HTTPException
)

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.core.database import get_session
from hairflow.modules.operations.controllers.schemas.product_schema import ProductResponse
from hairflow.modules.operations.services.products.lister_all_service import ListerAllService

router = APIRouter()


@router.get(
    '/products',
    response_model=Optional[List[ProductResponse]],
    status_code=status.HTTP_200_OK,
    summary='Buscar todos os produtos',
    description=(
        'Retorna os produtos com id e descrição.'
    )
)
async def get_all_products(
    session: AsyncSession = Depends(get_session),
):
    try:
        product_service = ListerAllService(session=session)
        domain_list = await product_service()

        return [ProductResponse(
            id=domain.id,
            description=domain.description
        ) for domain in domain_list]
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
