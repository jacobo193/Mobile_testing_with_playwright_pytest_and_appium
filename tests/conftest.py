import logging
import os
import sys

import allure
import pytest
import yaml
from appium import webdriver
from appium.options.android import UiAutomator2Options

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("test_execution.log"),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)


def load_config():
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.yaml')
    config_path = os.path.abspath(config_path)
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)


@pytest.fixture()
def driver():
    config = load_config()
    logger.info(f"Cargando configuración: dispositivo={config['device_name']}, app={config['app_path']}")

    app_path = os.path.join(os.path.dirname(__file__), '..', config['app_path'])
    app_path = os.path.abspath(app_path)

    options = UiAutomator2Options()
    options.platform_name = config['platform_name']
    options.device_name = config['device_name']
    options.app = app_path
    options.automation_name = config['automation_name']
    options.app_wait_activity = config['app_wait_activity']
    options.app_wait_duration = config['app_wait_duration']

    logger.info("Iniciando sesión de Appium...")
    appium_driver = webdriver.Remote(config['appium_server'], options=options)
    logger.info("Sesión de Appium iniciada correctamente")

    yield appium_driver

    logger.info("Cerrando sesión de Appium...")
    appium_driver.quit()
    logger.info("Sesión de Appium cerrada correctamente")


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == 'call' and report.failed:
        driver_fixture = item.funcargs.get("driver")
        if driver_fixture:
            screenshot = driver_fixture.get_screenshot_as_png()
            allure.attach(screenshot, name="screenshot", attachment_type=allure.attachment_type.PNG)