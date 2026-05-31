from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="telegram_shop_bot")

def get_address(latitude, longitude):
    try:
        location = geolocator.reverse((latitude, longitude), language="uz")

        if location:
            return location.address
        else:
            return "Manzil topilmadi"

    except Exception:
        return "Manzilni aniqlashda xatolik"