from bs4 import BeautifulSoup
import lxml
import requests
import pandas as pd


# ## Données cibles à extraire

# - Top N coins de la page de classement de CoinGecko (ex. top 50). Pour chaque coin :  
#   - rank (classement)  
#   - id_slug (ex: “bitcoin”)  
#   - name (ex: “Bitcoin”)  
#   - symbol (ex: “BTC”)  
#   - price_usd (dernier cours affiché)  
#   - market_cap_usd  
#   - 24h_volume_usd  
#   - percent_change_24h  

url = "http://localhost:8080/cryptos.html"
headers = { 'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

print("=== EXTRACT ===")
print("URL cible : ", url)
print("=" * 120)


response = requests.get(url , headers=headers)
soup = BeautifulSoup(response.text,'lxml')

coin_elements = soup.find_all("tr", class_="coin-row")
print(f"Nombres de coins : {len(coin_elements)}")


coins = []
for row in soup.select("tr.coin-row"):
    coin = {
        "rank": row.select_one(".coin-rank").text,
        "id_slug": row.select_one(".coin-id_slug").text,
        "name": row.select_one(".coin-name").text,
        "symbol": row.select_one(".coin-symbol").text,
        "price_usd": row.select_one(".coin-price_usd").text,
        "market_cap_usd": row.select_one(".coin-market_cap_usd").text,
        "24h_volume_usd": row.select_one(".coin-24h_volume_usd").text,
        "percent_change_24h": row.select_one(".coin-percent_change_24h").text,
    }
    coins.append(coin)
    
df_coins = pd.DataFrame(coins)
print(df_coins.head(20).to_string(index=False))


print("=" * 120)


