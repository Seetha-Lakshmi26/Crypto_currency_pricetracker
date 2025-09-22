# Cryptocurrency Price Tracker
# Scrapes top 10 cryptocurrencies from CoinMarketCap using Selenium

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
from datetime import datetime

def get_crypto_data():
    # Selenium setup (Headless mode)
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # comment this line to see the browser
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

    # Load CoinMarketCap
    driver.get("https://coinmarketcap.com/")
    time.sleep(5)  # wait for JS to load

    # Scrape top 10 rows
    coins = []
    rows = driver.find_elements(By.XPATH, '//table//tbody/tr')[:10]

    for row in rows:
        try:
            name = row.find_element(By.XPATH, './/td[3]//p').text
            price = row.find_element(By.XPATH, './/td[4]//span').text
            change_24h = row.find_element(By.XPATH, './/td[5]//span').text
            market_cap = row.find_element(By.XPATH, './/td[8]//p').text

            coins.append({
                "Name": name,
                "Price": price,
                "24h Change": change_24h,
                "Market Cap": market_cap,
                "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
        except Exception as e:
            print(f"Error scraping a row: {e}")

    driver.quit()
    return coins

def save_to_csv(data, filename="crypto_prices.csv"):
    df = pd.DataFrame(data)
    # Append data if file exists
    try:
        old_df = pd.read_csv(filename)
        df = pd.concat([old_df, df], ignore_index=True)
    except FileNotFoundError:
        pass
    df.to_csv(filename, index=False)
    print(f"Data saved to {filename}")

if __name__ == "__main__":
    crypto_data = get_crypto_data()
    for coin in crypto_data:
        print(coin)
    save_to_csv(crypto_data)
