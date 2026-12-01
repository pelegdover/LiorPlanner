import json

with open("sample_schedule.json", "r", encoding="utf-8") as f:
    items = json.load(f)

fixed = [item for item in items if item.get("fixed_time")]
flexible = [item for item in items if not item.get("fixed_time")]

print("=== FIXED MEETINGS (LOCKED) ===")
for item in fixed:
    print(f"- {item['time']} | {item['title']} @ {item['location']}")

print("\n=== FLEXIBLE STOPS (TO SEQUENCE BY ROUTE) ===")
for idx, item in enumerate(flexible, start=1):
    print(f"{idx}. {item['title']} @ {item['location']}")
