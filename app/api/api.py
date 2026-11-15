from fastapi import APIRouter, Depends, status, HTTPException, Body

from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import get_db

from app.schemas.client import ClientCreate, ClientsResponse
from app.schemas.subscription import SubscriptionCreate, SubscriptionResponse
from app.schemas.visit import VisitResponse

from app.services.clients import add_client, get_clients, get_clients_full_info
from app.services.subscriptions import get_subscriptions, add_subscription
from app.services.visits import add_visit, get_visits

from app.core.exeption import NotFound, ConstraintViolationError

router = APIRouter()





@router.get("/clients", response_model=list[ClientsResponse])
async def clients_get(session: AsyncSession = Depends(get_db)):
    try:
        clients = await get_clients(session)
        return clients

    except Exception as error:
        print("Error GET-[api/clients]:", str(error))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)



@router.post("/clients", status_code=status.HTTP_201_CREATED)
async def create_client(
        client_data: ClientCreate,
        session: AsyncSession = Depends(get_db)
):
    try:
        await add_client(session, client_data)

    except ConstraintViolationError:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)
    except Exception as error:
        print("Error POST-[api/clients]:", str(error))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)





@router.get("/subscriptions", response_model=list[SubscriptionResponse])
async def subscriptions_get(session: AsyncSession = Depends(get_db)):
    try:
        subscriptions = await get_subscriptions(session)
        return subscriptions

    except Exception as error:
        print("Error GET-[api/subscriptions]:", str(error))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)





@router.post("/subscriptions", status_code=status.HTTP_201_CREATED)
async def get_client(
        subscription_data: SubscriptionCreate,
        session: AsyncSession = Depends(get_db)
):
    try:
        await add_subscription(session, subscription_data)

    except NotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    except ConstraintViolationError:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)

    except Exception as error:
        print("Error POST-[api/subscriptions]:", str(error))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)




@router.post("/visits", status_code=status.HTTP_201_CREATED)
async def get_client(
        subscription_id: int = Body(..., embed=True),
        session: AsyncSession = Depends(get_db)
):
    try:
        await add_visit(session, subscription_id)

    except NotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    except ConstraintViolationError:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)
    except Exception as error:
        print("Error POST-[api/visits]:", str(error))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)



@router.get("/visits", response_model=list[VisitResponse])
async def visits_get(session: AsyncSession = Depends(get_db)):
    try:
        visits = await get_visits(session)
        return visits

    except Exception as error:
        print("Error GET-[api/visits]:", str(error))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)





@router.get("/clients-summary")
async def visits_get(session: AsyncSession = Depends(get_db)):
    try:

        rows = await get_clients_full_info(session)
        return [
            {
                "client": {
                    "id": client.id,
                    "name": client.name,
                    "surname": client.surname,
                    "phone": client.phone,
                    "email": client.email,
                    "date_of_birth": client.date_of_birth,
                    "created_at": client.created_at,
                },
                "subscription": {
                    "id": subscription.id,
                    "start_date": subscription.start_date,
                    "end_date": subscription.end_date,
                    "purchase_price": subscription.purchase_price,
                },
            }
            for client, subscription in rows
        ]

    except Exception as error:
        print("Error GET-[api/clients-summary]:", str(error))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)


