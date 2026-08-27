import json
user_settings = {
    "username": "abdelali",
    "theme": "dark",
    "notifications": "true",
    "score": 1500
}

filename = "settings.json"

with open (filename, "w", encoding="utf-8") as file:
    json.dump(user_settings, file, indent=4)
    print(f"✅ settings saved successfully to '{filename}'! ")

print("\n-----------------------------------------------------------------\n")

with open(filename, "r", encoding="utf-8") as file:
    loaded_settings = json.load(file)

print("loaded settings from json file:")
print(f"username: {loaded_settings['username']}")
print(f"theme: {loaded_settings['theme']}")
print(f"notifications enabled: {loaded_settings['notifications']}")
print(f"current score: {loaded_settings['score']}")
