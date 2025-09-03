from fastapi import APIRouter

api_router = APIRouter()

# Ici, nous inclurons les routeurs pour les différentes entités
# Par exemple :
# from app.api.api_v1.endpoints import users, watches, job_offers, feedbacks
# api_router.include_router(users.router, prefix="/users", tags=["users"])
# api_router.include_router(watches.router, prefix="/watches", tags=["watches"])
# api_router.include_router(job_offers.router, prefix="/job-offers", tags=["job-offers"])
# api_router.include_router(feedbacks.router, prefix="/feedbacks", tags=["feedbacks"])