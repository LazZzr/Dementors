import requests

USGS_URL = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"

# India + surrounding earthquake-prone region
LAT_MIN = 5
LAT_MAX = 40
LON_MIN = 60
LON_MAX = 105


def get_earthquakes():
    response = requests.get(USGS_URL, timeout=10)
    response.raise_for_status()

    data = response.json()

    earthquakes = []

    for feature in data["features"]:
        properties = feature["properties"]
        coordinates = feature["geometry"]["coordinates"]

        longitude = coordinates[0]
        latitude = coordinates[1]
        depth = coordinates[2]

        if (
            LAT_MIN <= latitude <= LAT_MAX
            and LON_MIN <= longitude <= LON_MAX
        ):
            earthquakes.append({
                "id": feature["id"],
                "magnitude": properties["mag"],
                "place": properties["place"],
                "time": properties["time"],
                "latitude": latitude,
                "longitude": longitude,
                "depth": depth
            })

    return earthquakes