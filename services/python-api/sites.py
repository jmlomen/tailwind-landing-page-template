from typing import Annotated, Any

from fastapi import Depends, FastAPI
from mangum import Mangum

from repositories.skinkandy_sales_repository import SkinkandySalesRepository

app = FastAPI()


def get_sales_repository() -> SkinkandySalesRepository:
    return SkinkandySalesRepository()


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/crops")
def get_crops():
    return [
        {"id": 1, "name": "Corn"},
        {"id": 2, "name": "Soybeans"}
    ]


@app.get("/api/sales")
def get_sales(
    repository: Annotated[
        SkinkandySalesRepository,
        Depends(get_sales_repository),
    ],
) -> list[dict[str, Any]]:
    return repository.get_all()


handler = Mangum(app)