import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

browser=webdriver.Chrome()
url='https://cabinet.greenline.bz/login'
browser.get(url)
login = browser.find_element(By.ID, "user_login")
login.send_keys("663235")
password = browser.find_element(By.ID, "user_password")
password.send_keys("xxxxxx")
input_log_pas=browser.find_element(By.XPATH, '/html/body/div/div/form/fieldset/div[3]/input')
input_log_pas.click()
balans = browser.find_element(By.XPATH, '/html/body/div[1]/div/div/div/div[2]/div[1]/table/tbody/tr[1]/td[1]/div/div/div[1]/div/div')
print(balans.text)


time.sleep(1)
browser.quit()


#driver=webdriver.Chrome()

#try:
#    url='https://cabinet.greenline.bz/login'
#    driver.get(url)
#    target_element=driver.find_element(By.ID, "user_login")
#    extracted_text=target_element.text
#    print(f"Извлеченный текст: {extracted_text}")
#    time.sleep(1)
#finally:
#    driver.quit()

#/html/body/div[1]/div[2]/div[1]/table/tbody/tr/td[3]/span[2]/a[2]
#/html/body/div[1]/div/div/div/div[2]/div[1]/table/tbody/tr[1]/td[1]/div/div/div[1]/div/div
