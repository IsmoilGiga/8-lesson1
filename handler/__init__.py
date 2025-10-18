from aiogram import Router
from handler import start, user, jobkerak, hodim, ustoz, shogird

router = Router()


def setup_message_router():
    router.include_router(start.router)
    router.include_router(jobkerak.router)
    router.include_router(user.router)
    router.include_router(hodim.router)
    router.include_router(ustoz.router)
    router.include_router(shogird.router)

    return router