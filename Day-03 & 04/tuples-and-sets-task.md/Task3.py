# 3. Unpacking (latitude, longitude) tuples inside a loop
locations = [(12.9, 77.5), (19.0, 72.8), (22.5, 72.9)]
print("3. Visited Locations:")
for lat, lon in locations:
    print(f"   Latitude: {lat}, Longitude: {lon}")