from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ANSI COLORS
RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
BOLD = "\033[1m"

def check_facebook_url_selenium(url):
    options = Options()
    options.add_argument("--headless")
    options.add_argument("user-agent=Mozilla/5.0")
    driver = webdriver.Chrome(options=options)

    driver.get(url)

    print(BLUE + BOLD +"╔═══════════════════════════════════════════════════════════════════════════════════════╗")
    print(f"║ Target URL: {url}     ")
    print("╚═══════════════════════════════════════════════════════════════════════════════════════╝" + RESET) 

    try:
        try:
            account_name = None
            try:
                account_name = WebDriverWait(driver, 8).until(
                    EC.presence_of_element_located((By.XPATH, "//meta[@property='og:title']"))
                ).get_attribute("content")
            except:
                account_name = driver.title

            if account_name and "facebook" not in account_name.lower():
                print(GREEN + f"{url} → ACTIVE (Account name: {account_name})" + RESET)
                return

            # If no account name found, check for error message
            if "content isn't available" in driver.page_source.lower() or \
               "page isn't available" in driver.page_source.lower() or \
               "the link you followed may be broken" in driver.page_source.lower():
                print(RED + f"{url} → NOT ACTIVE (deleted, private, or invalid)" + RESET)
            else:
                print(YELLOW + f"{url} → ACTIVE (visible, but name not found)" + RESET)

        except Exception as e:
            print(RED + f"{url} → Error: {e}" + RESET)
    finally:
        driver.quit()


# Banner
def print_banner():
    print(BLUE + BOLD +"╔═══════════════════════════════════════════╗")
    print("║   🔵 URL Checker V1.1                     ║")
    print("║   🔵 Developed By: kyleezxc               ║")
    print("╚═══════════════════════════════════════════╝" + RESET)
    print(YELLOW + BOLD + "Choose command below" + RESET)

while True:
    print_banner()
    print("1. Check URL")
    print("2. Exit")
    choice = input("Enter your choice (1 or 2): ")
    if choice == "1":
        while True:
            url = input("Enter Facebook URL (or q to go back to menu): ")
            if url.lower() == "q":
                break 
            check_facebook_url_selenium(url)
    elif choice == "2":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please enter 1 or 2.")

