from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Customs Duty Calculator")


CATEGORY_DUTY_RATES: dict[str, float] = {
    "electronics": 0.10,   
    "clothing": 0.15,      
    "food": 0.05,          
    "auto_parts": 0.12,    
}


class DutyRequest(BaseModel):
    import_amount: float
    category: str


def calculate_duty(import_amount: float, category: str) -> float:
    if import_amount < 0:
        raise ValueError("Сумма импорта не может быть меньше 0")
    normalized_category = category.strip().lower()
    if normalized_category not in CATEGORY_DUTY_RATES:
        raise KeyError(f"Неизвестная группа товаров: {category}")
    rate = CATEGORY_DUTY_RATES[normalized_category]
    return round(import_amount * rate, 2)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/categories")
def get_categories() -> dict[str, float]:
    return CATEGORY_DUTY_RATES


@app.post("/calculate-duty")
def calc_duty_endpoint(payload: DutyRequest) -> dict[str, float | str]:
    try:
        duty = calculate_duty(payload.import_amount, payload.category)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    return {
        "category": payload.category.strip().lower(),
        "import_amount": payload.import_amount,
        "duty_amount": duty,
        "total_amount": round(payload.import_amount + duty, 2),
    }