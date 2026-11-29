__all__ = ('router1',)

from .mission_router import router as mission_router
from .admin import router as admin_router
from .supergroup_router import router as supergroup_router
from .callbacks import router as callbacks_router
from aiogram import Router

router1 = Router()
router1.include_routers(mission_router, supergroup_router, admin_router, callbacks_router)