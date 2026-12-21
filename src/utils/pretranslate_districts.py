import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.utils.location_translator import translate_location_list
from src.utils.weather_api import LOCATIONS

for lang in ["te", "hi", "kn", "ta"]:
  print(f"Translating all districts into '{lang}'...")
  for state, districts in LOCATIONS.items():
    translate_location_list(districts, lang)
  print(f"Finished '{lang}'!")

print("Done! Created src/i18n/districts_cache.json")