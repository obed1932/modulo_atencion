
import os
import re
from playwright.sync_api import sync_playwright, expect

def verify_triage_module():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Construct the file URL for index.html
        cwd = os.getcwd()
        file_url = f"file://{cwd}/index.html"

        print(f"Navigating to: {file_url}")
        page.goto(file_url)

        # 1. Verify Header exists
        print("Verifying Triage Header...")
        header = page.get_by_role("heading", name="Triaje y Signos Vitales")
        expect(header).to_be_visible()

        # 2. Fill in some data
        print("Filling in Triage Data...")
        page.fill("#temp", "37.5")
        page.fill("#bp", "120/80")
        page.fill("#hr", "85")
        page.fill("#o2", "99")
        page.fill("#weight", "70")
        page.fill("#height", "175")

        # 3. Select Priority and Verify Visual Change
        print("Selecting Priority...")
        priority_select = page.locator("#priority")

        # Select "Urgencia (Amarillo)" which has value 'yellow'
        priority_select.select_option("yellow")

        # Check if the class 'bg-yellow-50' is applied
        # expect(locator).to_have_class(pattern) can take a regex
        expect(priority_select).to_have_class(re.compile(r"bg-yellow-50"))

        print("Taking screenshot...")
        page.screenshot(path="verification/triage_verification.png", full_page=True)

        browser.close()
        print("Verification complete.")

if __name__ == "__main__":
    verify_triage_module()
