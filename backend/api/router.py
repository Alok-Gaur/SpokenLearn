from fastapi import APIRouter
from api.v1.auth import router as auth_router
from api.v1.users import router as user_router
router = APIRouter(prefix='/api/v1')

router.include_router(
    auth_router,
    tags=['Authentication'],
    prefix='/auth'
)

router.include_router(
    user_router,
    tags=['Users'],
    prefix='/me'
)


# router.include_router(
# router_name,
# tags=[],
# prefix='/something')