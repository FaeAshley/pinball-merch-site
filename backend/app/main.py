from fastapi import FastAPI
from app.db.session import engine
from app.db.base import Base
from app.routers import home_router, product_router, about_router, contact_router, cart_router, faq_router
from app.core.config import settings

# -------------------------------------------
# Create DB tables on startup (for dev)
# In production, use Alembic instead.
# -------------------------------------------
def create_tables():
    Base.metadata.create_all(bind=engine)


def create_app() -> FastAPI:
    app = FastAPI(title=settings.PROJECT_NAME)

    # Routers
    app.include_router(home_router)
    app.include_router(product_router)
    app.include_router(about_router)
    app.include_router(contact_router)
    app.include_router(cart_router)
    app.include_router(faq_router)
    

    # DB init (dev only)
    create_tables()

    return app


app = create_app()
