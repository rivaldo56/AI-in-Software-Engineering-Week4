from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium_ai import SmartDriver
from test_ai_classifier import TestAiClassifier
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize AI-powered WebDriver
options = webdriver.ChromeOptions()
driver = SmartDriver(webdriver.Chrome(options=options))
classifier = TestAiClassifier()

try:
    # Navigate to the login page
    driver.get("https://practicetestautomation.com/practice-test-login/")
    logger.info("Navigated to login page")

    # Use AI to smartly locate elements
    username_field = driver.smart_find("username field")
    password_field = driver.smart_find("password field")
    submit_button = driver.smart_find("submit button", classifier=classifier)

    # Perform login actions
    username_field.send_keys("student")
    password_field.send_keys("Password123")
    submit_button.click()

    # Capture and verify results
    success_message = driver.smart_find("success message")
    assert "Logged In Successfully" in success_message.text
    
    # Take screenshot for evidence
    driver.save_screenshot("login_success.png")
    logger.info("Login test completed successfully")

except Exception as e:
    logger.error(f"Test failed: {str(e)}")
    driver.save_screenshot("login_failure.png")
    raise

finally:
    driver.quit()
    logger.info("Browser closed")
