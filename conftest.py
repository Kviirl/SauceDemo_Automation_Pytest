import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

driver = None


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="edge", help="browser selection")


@pytest.fixture(scope="function")
def browserInstance(request):
    global driver
    browser_name = request.config.getoption("browser_name")
    service_obj = Service()

    if browser_name == "chrome":
        driver = webdriver.Chrome(service=service_obj)
    elif browser_name == "edge":
        driver = webdriver.Edge(service=service_obj)

    driver.implicitly_wait(5)
    driver.maximize_window()

    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when in ('call', 'setup'):
        xfail = hasattr(report, 'wasxfail')

        if (report.failed and not xfail) or (report.skipped and xfail):

            # -------- Screenshot folder --------
            reports_dir = os.path.join(os.path.dirname(__file__), 'reports', 'assets')
            os.makedirs(reports_dir, exist_ok=True)

            # -------- FIX: Safe filename (NO slashes or brackets) --------
            safe_name = report.nodeid
            safe_name = safe_name.replace("::", "_")
            safe_name = safe_name.replace("/", "_")
            safe_name = safe_name.replace("\\", "_")
            safe_name = safe_name.replace("[", "_")
            safe_name = safe_name.replace("]", "_")
            file_name = safe_name + ".png"

            file_path = os.path.join(reports_dir, file_name)

            print("Saving screenshot to:", file_path)

            # Capture screenshot
            _capture_screenshot(file_path)

            # Correct HTML <img src> path
            rel_path = f"assets/{file_name}"

            if os.path.exists(file_path):
                html = (
                    f'<div><img src="{rel_path}" alt="screenshot" '
                    f'style="width:304px;height:228px;" '
                    f'onclick="window.open(this.src)" align="right"/></div>'
                )
                extra.append(pytest_html.extras.html(html))

        report.extra = extra


def _capture_screenshot(file_path):
    global driver
    try:
        if driver:
            driver.save_screenshot(file_path)
        else:
            print("Screenshot skipped: driver is None")
    except Exception as e:
        print(f"Screenshot failed: {e}")
