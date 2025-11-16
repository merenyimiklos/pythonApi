from uuid import uuid4

# Egyszerű adatszerkezet, mintha adatbázisból jönne
COUNTRIES_DB = [
    {
        "countryId": str(uuid4()),
        "countryName": "Magyarország"
    },
    {
        "countryId": str(uuid4()),
        "countryName": "Ausztria"
    },
    {
        "countryId": str(uuid4()),
        "countryName": "Szlovákia"
    }
]
