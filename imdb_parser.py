from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import pandas as pd
import time

def parse_imdb_ratings(user_id):
    url = f"https://www.imdb.com/user/{user_id}/ratings"
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(options=options)
    driver.get(url)
    time.sleep(2)

    results = []

    while True:
        ratings = driver.find_elements(By.CLASS_NAME, "lister-item")

        for rating in ratings:
            try:
                title = rating.find_element(By.TAG_NAME, "h3").text.split(". ")[1]
                year = rating.find_element(By.CLASS_NAME, "lister-item-year").text.strip("()")
                user_rating = rating.find_element(By.CLASS_NAME, "rating-rating").text.strip()
                results.append({
                    "Название": title,
                    "Год": year,
                    "Оценка": user_rating
                })
            except:
                continue

        try:
            next_btn = driver.find_element(By.CLASS_NAME, "next-page")
            if 'disabled' in next_btn.get_attribute("class"):
                break
            next_btn.click()
            time.sleep(2)
        except:
            break

    driver.quit()
    df = pd.DataFrame(results)
    df.to_excel("imdb_ratings.xlsx", index=False)
    print("✅ Парсинг завершён. Данные сохранены в imdb_ratings.xlsx.")

if __name__ == "__main__":
    user_id = input("Введите IMDb user ID (например: ur1000000): ")
    parse_imdb_ratings(user_id)
