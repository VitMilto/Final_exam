from datetime import datetime
from pathlib import Path

class Base():


    def __init__(self, driver):
        self.driver = driver




    # Method current url
    def get_current_url(self):
        get_url = self.driver.current_url
        print("Current url is: " + get_url)

    #Method assert word
    def assert_word (self, word, result):
        value_word = word.text
        assert value_word == result
        print("Good value word")

    #Method screenshot
    def get_screenshot(self):
        now_date = datetime.now().strftime("%Y-%m-%d.%H-%M-%S")
        name_screenshot = f'screenshot_{now_date}.png'

        current_dir = Path(__file__).resolve().parent
        screen_dir = current_dir.parent / 'screen'

        screen_dir.mkdir(parents=True, exist_ok=True)

        self.driver.save_screenshot(str(screen_dir / name_screenshot))

    # Method assert url
    def assert_url(self,result):
        get_url = self.driver.current_url
        assert get_url == result
        print("Good value url")





