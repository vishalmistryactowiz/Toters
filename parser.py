import json
import gzip
from parsel import Selector

def read_data(file_path):
    with gzip.open(file_path, 'rt', encoding='utf-8') as file:
        data = json.load(file)
    return data
    

def parser(data):
    rows = []

    selector = Selector(text=json.dumps(data))

    for base in selector.jmespath('data'):
        result = {
            "product_id": base.jmespath("id").get(),
            "product_name": base.jmespath("title").get(),
            "category_id": base.jmespath("category_id").get(),
            "product_img": base.jmespath("imgs").get(),
            "measurement_value": base.jmespath("measurement_value").get(),
            "price": base.jmespath("original_price").get(),
            "price_usd": base.jmespath("original_price_usd").get(),
            "store_itemid": base.jmespath("store_item_id").get(),
            "store_id": base.jmespath("store_id").get(),
            "stock_level": base.jmespath("stock_level").get(),
            "is_avaiable": base.jmespath("is_available").get(),
            "currency": base.jmespath("local_currency").get(),
        }

        rows.append(result)
    return rows

# def writes(data):
#     with open("toter.json", "w", encoding="utf-8") as f:
#         json.dump(data, f, indent=4)
