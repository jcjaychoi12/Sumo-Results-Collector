from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from pathlib import Path


def main() -> None:
    return


def create_brave_driver() -> WebDriver:
    brave_options: Options = Options()
    brave_options.add_argument("--headless=new")
    brave_options.binary_location = str(Path.home() / r"AppData\Local\BraveSoftware\Brave-Browser\Application\brave.exe")
    return webdriver.Chrome(options=brave_options)


def get_table(driver: WebDriver, division: int) -> BeautifulSoup:
    url: str = ""
    if (division > 6) or (division < 1):
        print(f"[ERROR] Division number is not within 1~6; Defaulting to 1 --- TableScrapper.py/get_table()")
        url = "https://www.sumo.or.jp/ResultData/hoshitori/1/1/"
    else:
        url = f"https://www.sumo.or.jp/ResultData/hoshitori/{division}/1/"

    return


if __name__ == "__main__":
    main()