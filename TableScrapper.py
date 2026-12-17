from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pathlib import Path


def main() -> None:
    return


def create_brave_driver() -> WebDriver:
    brave_options: Options = Options()
    brave_options.add_argument("--headless=new")
    brave_options.binary_location = str(Path.home() / r"AppData\Local\BraveSoftware\Brave-Browser\Application\brave.exe")
    return webdriver.Chrome(options=brave_options)


if __name__ == "__main__":
    main()