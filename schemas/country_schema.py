from pydantic import BaseModel

class Country(BaseModel):
    countryId: str
    countryName: str


class CountryList(BaseModel):
    items: list[Country]
