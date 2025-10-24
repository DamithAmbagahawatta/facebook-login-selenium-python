from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


# ========== Facebook Login Automation ==========

# Step 1: Setup Chrome WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

# Step 2: Open Facebook login page
driver.get("https://www.facebook.com/")

time.sleep(2)  # wait for page to load

# Step 3: Enter email and password
email = "damithtestemailqa@gmail.com"        # <-- replace with your Facebook email
password = "damithtestpassword"  # <-- replace with your Facebook password

# Find email and password fields
email_box = driver.find_element(By.ID, "email")
password_box = driver.find_element(By.ID, "pass")

email_box.send_keys(email)
password_box.send_keys(password)

# Step 4: Press Enter to login
password_box.send_keys(Keys.RETURN)

# Step 5: Wait a few seconds to see result
time.sleep(8)

# Step 6: Close browser
driver.quit()
