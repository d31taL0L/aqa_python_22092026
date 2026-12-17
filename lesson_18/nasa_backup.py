import requests

BASE_URL = "https://images-api.nasa.gov"

# Пошук зображень
search_url = f"{BASE_URL}/search"
search_params = {
    "q": "Curiosity rover Mars", # пошуковий запит
    "media_type": "image", # тільки зображення
    "page_size": 20 # щоб було з чого вибрати
}

asset_url_template = f"{BASE_URL}/asset/{{nasa_id}}"

search_response = requests.get(search_url, params=search_params)

search_data = search_response.json()
items = search_data['collection']['items']

nasa_ids = []

for item in items:
    nasa_id = item['data'][0]['nasa_id']
    nasa_ids.append(nasa_id)

for i in range(5):
    asset_url = asset_url_template.format(nasa_id=nasa_ids[i])
    asset_response = requests.get(asset_url)
    asset_data = asset_response.json()

    asset_items = asset_data['collection']['items']
    jpg_url = ''

    for item in asset_items:
        if item['href'].endswith(".jpg"):
            jpg_url = item['href']
            break

    photo_response = requests.get(jpg_url)

    with open(f'mars_photo{i + 1}.jpg', 'wb') as f:
        f.write(photo_response.content)