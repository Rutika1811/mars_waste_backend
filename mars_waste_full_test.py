import requests

API_BASE = "http://127.0.0.1:8000/api"

# Sample data
items_to_register = [
    {"id": 1, "name": "Plastic (solid Forms)", "weight": 1500.0, "category": "Plastic"},
    {"id": 2, "name": "Aluminum Waste", "weight": 800.0, "category": "Metal"},
    {"id": 3, "name": "Electronic Scrap", "weight": 250.0, "category": "E-Waste"}
]

print("\n--- Registering Items ---")
for item in items_to_register:
    response = requests.post(f"{API_BASE}/items", json=item)
    print(f"Registered: {item['name']} -> Status: {response.status_code} -> {response.json()}")

print("\n--- Viewing All Items ---")
all_items = requests.get(f"{API_BASE}/items").json()
print(all_items)

print("\n--- Scanning Item 1 ---")
scan_response = requests.post(f"{API_BASE}/sorting/scan", params={"item_id": 1})
print(scan_response.json())

print("\n--- Updating Status of Item 1 ---")
update_response = requests.put(f"{API_BASE}/items/1/status", params={"new_status": "processed"})
print(update_response.json())

print("\n--- Viewing Updated Item 1 ---")
item_details = requests.get(f"{API_BASE}/items/1").json()
print(item_details)

print("\n✅ Test Complete!")
