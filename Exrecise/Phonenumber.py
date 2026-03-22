def get_phone(country,area,first,last):
    return f"{country}-{area}-{first}-{last}"


phone_num = get_phone(country=385, area=97,first=321,last=7777)

print(phone_num)