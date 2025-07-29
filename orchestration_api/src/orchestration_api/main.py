from fastapi import FastAPI
from orchestration_api.infrastructure.api.routes import router
from orchestration_api.config import settings 
from orchestration_api.di import Container


# Configurar el container con los valores cargados


def create_app() -> FastAPI:
    container = Container()
    container.config.from_dict({
        "api_host": settings.API_HOST,
        "api_port": settings.API_PORT,
        "redis": {
            "host": settings.REDIS_HOST,
            "port": settings.REDIS_PORT,
            "db": settings.REDIS_DB
        },
        "numerator_api_url": settings.NUMERATOR_API_URL,
        "json_server": {
            "base_url": settings.JSON_SERVER_URL
        }
    })
    app = FastAPI()
    app.container = container
    container.wire(modules=["orchestration_api.infrastructure.api.routes"])
    app.include_router(router)
    return app

app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.HOST, port=settings.PORT)