#  GET CRYPTO TOKEN PRICE
# Author: Dennis Owino
# Purpose: simple code to get the current price of a crypto token

import requests

def get_token_price(token_id):
    url = f"https://api.coingecko.com/api/v3/simple/price"
    params = {"ids": token_id, "vs_currencies": "usd"}
    response = requests.get(url, params=params)
    data = response.json()
    return data.get(token_id,{}).get("usd", "Token not found")

# Example usage
token = input("Enter the token ID (eg; ethereum, bitcoin, tether, uniswap): ").lower()
price = get_token_price(token)

if price != "Token not found":
    print(f"The current price of {token} is ${price}")
else:
    print(f"Token not found. Check spelling or try another token.")
