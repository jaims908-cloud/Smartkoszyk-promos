"""
Скрипт для автоматического обновления promos.json.
Запускается автоматически по расписанию через GitHub Actions
(или вручную: python update_promos.py).
"""
import json
from datetime import datetime, timedelta, timezone

OUTPUT_FILE = "promos.json"


def fetch_promos():
    """
    Здесь настраивается сбор акций из вашего источника (сайта/API/RSS/JSON-фида).
    Сейчас возвращается шаблонный список, чтобы проверить, что автообновление работает.
    """
    now = datetime.now(timezone.utc)
    valid_until = (now + timedelta(days=6)).strftime("%Y-%m-%d")

    return {
        "updatedAt": now.strftime("%Y-%m-%d"),
        "source": "blix.pl",
        "currency": "PLN",
        "promos": [
            {
                "ingredientKey": "butter",
                "name": "Masło Ekstra 200 g",
                "store": "Biedronka",
                "price": 5.99,
                "oldPrice": 8.49,
                "unit": "szt",
                "validUntil": valid_until,
                "url": "https://blix.pl/"
            },
            {
                "ingredientKey": "milk",
                "name": "Mleko UHT 3,2% 1 L",
                "store": "Lidl",
                "price": 2.99,
                "oldPrice": 4.19,
                "unit": "l",
                "validUntil": valid_until,
                "url": "https://blix.pl/"
            },
            {
                "ingredientKey": "eggs",
                "name": "Jaja ściółkowe M 10 szt.",
                "store": "Biedronka",
                "price": 7.49,
                "oldPrice": 9.99,
                "unit": "pack",
                "validUntil": valid_until,
                "url": "https://blix.pl/"
            },
            {
                "ingredientKey": "chicken_breast",
                "name": "Pierś z kurczaka",
                "store": "Kaufland",
                "price": 17.99,
                "oldPrice": 24.99,
                "unit": "kg",
                "validUntil": valid_until,
                "url": "https://blix.pl/"
            },
            {
                "ingredientKey": "tomatoes",
                "name": "Pomidory malinowe",
                "store": "Lidl",
                "price": 9.99,
                "oldPrice": 14.99,
                "unit": "kg",
                "validUntil": valid_until,
                "url": "https://blix.pl/"
            },
            {
                "ingredientKey": "cheese",
                "name": "Ser Gouda plastry 250 g",
                "store": "Dino",
                "price": 6.49,
                "oldPrice": 8.99,
                "unit": "pack",
                "validUntil": valid_until,
                "url": "https://blix.pl/"
            }
        ]
    }


def main():
    data = fetch_promos()
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"OK: {OUTPUT_FILE} обновлён ({data['updatedAt']}, позиций: {len(data['promos'])})")


if __name__ == "__main__":
    main()
