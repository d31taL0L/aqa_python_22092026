import requests
from urllib.parse import quote

BASE_URL = 'http://127.0.0.1:8080'
photo = 'mars_photo1.jpg'

# POST
with open(f"media/{photo}", "rb") as file:
    upload_response = requests.post(f"{BASE_URL}/upload", files={'image': file})

if upload_response.status_code == 201:
    upload_data = upload_response.json()
    print(f"Photo added successfully. {upload_response.status_code}")
    print(upload_data)
else:
    print(f"ERROR. Status code: {upload_response.status_code}")

url_to_photo = upload_data['image_url']
url_parts = url_to_photo.split('/')
filename = url_parts[-1]
safe_filename = quote(filename)

# GET
headers = {'Content-type': 'text'}
get_response = requests.get(f"{BASE_URL}/image/{safe_filename}", headers=headers)

if get_response.status_code == 200:
    get_data = get_response.json()
    print(get_response.status_code)
    print(get_data)
else:
    print(f"ERROR. Status code: {get_response.status_code}")

# DELETE
delete_response = requests.delete(f"{BASE_URL}/delete/{safe_filename}")

if delete_response.status_code == 200:
    delete_data = delete_response.json()
    print(delete_data)
else:
    print(f"ERROR. Status code: {delete_response.status_code}")