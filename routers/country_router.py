from fastapi import APIRouter, Depends
from models.country_model import COUNTRIES_DB
from schemas.country_schema import Country, CountryList
from utils.trace_required import require_traceparent

router = APIRouter(prefix="/address/addresspart", tags=["country"])


@router.get("/country", response_model=CountryList)
async def get_countries(traceparent: str = Depends(require_traceparent)):
    """
    Országlista lekérése.
    traceparent szükséges.
    Válasz formátuma: {"items": [ ... ]}
    """
    countries = [Country(**c) for c in COUNTRIES_DB]
    return CountryList(items=countries)
