import json
import csv


def process_json_to_csv():
    
    with open("../data/raw/houses_full.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    linhas = []

    for imovel in data:
        linha = {
            "id": imovel.get("id"),
            "tipo": imovel.get("type"),
            "area": imovel.get("area"),
            "quartos": imovel.get("bedrooms"),
            "banheiros": imovel.get("bathrooms"),
            "suites": imovel.get("suites"),
            "vagas": imovel.get("parkingSpaces"),
            "aluguel": imovel.get("rent"),
            "custo_total": imovel.get("totalCost"),
            "condo_iptu": imovel.get("iptuPlusCondominium"),
            "cidade": imovel.get("city"),
            "bairro": imovel.get("neighbourhood"),
            "regiao": imovel.get("regionName"),
            "rua": imovel.get("address"),
            "mobilhado": imovel.get("isFurnished"),
            "aceita_visita": imovel.get("visitStatus"),
            "amenities": ", ".join(imovel.get("amenities", [])),
            "installations": ", ".join(imovel.get("installations", [])),
            "condicoes_especiais": ", ".join(imovel.get("activeSpecialConditions", []))
        }

        linhas.append(linha)

    with open("houses.csv", "w", newline="", encoding="utf-8") as csvfile:
        campos = linhas[0].keys()
        writer = csv.DictWriter(csvfile, fieldnames=campos)
        writer.writeheader()
        writer.writerows(linhas)

    print("CSV gerado com sucesso: houses.csv")