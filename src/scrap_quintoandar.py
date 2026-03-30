import requests
import json
import time

def scraping_quintoAndar():
    URL = "https://apigw.prod.quintoandar.com.br/house-listing-search/v2/search/list"

    HEADERS = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0"
    }

    page_size = 100
    offset = 0

    todas_houses = []

    while True:

        payload = {
            "context": {
                "mapShowing": True,
                "listShowing": True,
                "userId": "cZspEBKrVhZ8Var6ADWlWOluPBxU5DD115DdBbxSWSgL00guyWyG5g",
                "deviceId": "cZspEBKrVhZ8Var6ADWlWOluPBxU5DD115DdBbxSWSgL00guyWyG5g",
                "searchId": "7c5ca729-3e6b-4681-a55f-b60379a133a3",
                "numPhotos": 12,
                "isSSR": False
            },
            "filters": {
                "businessContext": "RENT",
                "location": {
                    "countryCode": "BR"
                }
            },
            "sorting": {
                "criteria": "RELEVANCE",
                "order": "DESC"
            },
            "pagination": {
                "pageSize": page_size,
                "offset": offset
            },
            "slug": "belo-horizonte-mg-brasil",
            "fields": [
                "id","coverImage","rent","totalCost","salePrice",
                "iptuPlusCondominium","area","imageList","imageCaptionList",
                "address","regionName","city","visitStatus",
                "activeSpecialConditions","type","forRent","forSale",
                "isPrimaryMarket","bedrooms","parkingSpaces","suites",
                "listingTags","yield","yieldStrategy","neighbourhood",
                "categories","bathrooms","isFurnished","installations",
                "amenities","shortRentDescription","shortSaleDescription"
            ],
            "locationDescriptions": [
                {"description": "belo-horizonte-mg-brasil"}
            ],
            "topics": []
        }

        print(f"Buscando offset {offset}...")

        response = requests.post(URL, headers=HEADERS, json=payload)

        if response.status_code != 200:
            print("Erro:", response.status_code)
            break

        data = response.json()

        houses = data.get("hits", {}).get("hits", [])

        if not houses:
            print("Fim da paginação.")
            break

        for item in houses:
            todas_houses.append(item["_source"])

        print(f"Coletados até agora: {len(todas_houses)}")

        offset += page_size

        time.sleep(0.4)

    with open("../data/raw/houses_full.json", "w", encoding="utf-8") as f:
        json.dump(todas_houses, f, ensure_ascii=False, indent=2)

    print("Finalizado!")
    print("Total coletado:", len(todas_houses))