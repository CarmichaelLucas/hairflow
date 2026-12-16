from fastapi import (
    APIRouter,
    Depends,
    status,
    HTTPException,
    Query
)

from sqlalchemy.ext.asyncio import AsyncSession

from hairflow.core.database import get_session
from hairflow.modules.accounts.controllers.schemas.user_schema import CreateUserRequest, UserResponse
from hairflow.modules.accounts.services.users.creator_service import CreatorService
from hairflow.modules.accounts.services.users.lister_service import ListerService

router = APIRouter()


@router.post(
    '/users',
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary='Criar cliente',
    description=(
        'Retorna o cliente com nome, e-mail, telefone e nome de usuário.'
        'E-mail e username existente, retorna **422** '
    )
)
async def create(
    params: CreateUserRequest,
    session: AsyncSession = Depends(get_session),
):
    try:
        user_service = CreatorService(session=session)
        domain = await user_service(params=params.dict())
        await session.commit()

        return UserResponse(
            id=domain.id,
            name=domain.name,
            username=domain.username,
            email=domain.email,
            phone=domain.phone
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )

@router.get(
    '/users',
    response_model=UserResponse,
    status_code=status.HTTP_200_OK,
    summary='Buscar cliente via e-mail',
    description=(
        'Retorna o cliente com nome, e-mail, telefone e nome de usuário.'
        'E-mail e username existente, retorna **404** '
    )
)
async def get_by_email(
    email: str = Query(None, description='Informe o e-mail (ex.: john.doe@hairflow.com)'),
    session: AsyncSession = Depends(get_session),
):
    try:
        user_service = ListerService(session=session)
        domain = await user_service(email=email)

        return UserResponse(
            id=domain.id,
            name=domain.name,
            username=domain.username,
            email=domain.email,
            phone=domain.phone
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
