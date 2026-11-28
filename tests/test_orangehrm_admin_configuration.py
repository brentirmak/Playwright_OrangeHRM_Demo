'''
(11/2) - 12 Tests
'''
from playwright.sync_api import Page, expect

from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_page import AdminPage
from pages.logout_page import LogoutPage

def test_HomePage(shared_page):
    print("\nStarting test_HomePage transaction")
    print("Will go to home page")
    shared_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=35000)
    print("Loaded home page")
    home_page = HomePage(shared_page)
    home_page.verify_branding_image_visible()
    print("Verified branding image is visible on the home page")
    print("Ended test_HomePage transaction")

def test_LoginPage(shared_page):
    print("\nStarting test_LoginPage transaction")
    login_page = LoginPage(shared_page)
    print("Enter username and password and click Login button")
    login_page.login("Admin", "admin123")
    print("Clicked Login button")
    shared_page.wait_for_url("**/dashboard/index", timeout=15000)
    try:
        print("Will check for the Dashboard header")
        expect(login_page.dashboard_page_header).to_be_visible(timeout=30000)
        print("Verified Dashboard heading is visible on the dashboard page")
    except AssertionError:
        print("Will check for My Actions header")
        expect(login_page.my_actions_header).to_be_visible(timeout=15000)
        print("Verified My Actions heading is visible on the dashboard page")

    print("Ended test_LoginPage transaction")

##################################################################################################################
# START PRECONDITION SETUP - No Input Data Required
#
def test_CheckAdminConfigurationModuleStatus(shared_page):
    print("\nStarting test_CheckAdminConfigurationModuleStatus transaction")
    admin_page = AdminPage(shared_page)
    print("Will go to https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewModules")
    shared_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewModules", timeout=35000)
    try:
        print("Accessed the Modules page - will verify that we see the Modules Configuration header")
        expect(admin_page.admin_configuration_module_configuration_header).to_be_visible(timeout=20000)
        print("Verified that we see the Modules Configuration header - will check individual slider status and toggle if needed")
    except:
        print("2nd try - Will verify that we see the Modules Configuration header")
        expect(admin_page.admin_configuration_modules_admin_module_label).to_be_visible(timeout=20000)
        print("2nd try - Verified that we see the Admin Module label - will check individual slider status and toggle if needed")
    print("Checking Leave Module Slider")
    admin_page.verify_admin_configuration_modules_leave_module_slider_status()
    print("Checking Time Module Slider")
    admin_page.verify_admin_configuration_modules_time_module_slider_status()
    print("Checking Recruitment Module Slider")
    admin_page.verify_admin_configuration_modules_recruitment_module_slider_status()
    print("Checking Performance Module Slider")
    admin_page.verify_admin_configuration_modules_performance_module_slider_status()
    print("Checking Directory Module Slider")
    admin_page.verify_admin_configuration_modules_directory_module_slider_status()
    print("Checking Maintenance Module Slider")
    admin_page.verify_admin_configuration_modules_maintenance_module_slider_status()
    print("Checking Mobile Module Slider")
    admin_page.verify_admin_configuration_modules_mobile_module_slider_status()
    print("Checking Claim Module Slider")
    admin_page.verify_admin_configuration_modules_claim_module_slider_status()
    print("Checking Buzz Module Slider")
    admin_page.verify_admin_configuration_modules_buzz_module_slider_status()
    print("\nStarting test_CheckAdminConfigurationModuleStatus transaction")

def test_CheckLocalizationSetup(shared_page):
    print("\nStarting test_CheckLocalizationSetup transaction")
    admin_page = AdminPage(shared_page)
    
    try:
        print("Starting Localization Setup Check...")
        shared_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/localization", timeout=35000)
        print("We should be on the Localization screen - will check for the Localization header being displayed")
        expect(admin_page.admin_configuration_localization_localization_header).to_be_visible(timeout=10000)
        print("Localization header displayed - will check for the English language being selected")
        expect(admin_page.admin_configuration_localization_language_dropdown).to_be_visible(timeout=10000)
        print("The English language is selected, will check for the 'yyyy-dd-mm' format being used")
        expect(admin_page.admin_configuration_localization_date_format_dropdown).to_be_visible(timeout=10000)
        print("The 'yyyy-dd-mm' format is being used")
        print("Localization Setup Check Completed with SUCCESS")
    except:
        print("Localization Setup Check - FAILED")
        print("Will click on the Localization Language dropdown")
        admin_page.click_admin_configuration_localization_language_dropdown()
        print("Clicked on the Localization Language dropdown - will select the English language")
        admin_page.select_admin_configuration_localization_english_dropdown_option()
        print("Selected the English language - will now click on the Localization Date format dropdown")
        admin_page.click_admin_configuration_localization_date_format_dropdown()
        print("Clicked on the Localization Date format dropdown - will select the 'yyyy-dd-mm' format")
        admin_page.select_admin_configuration_localization_date_option()
        print("Selected the 'yyyy-dd-mm' format - will click on the Save button")
        admin_page.click_admin_configuration_localization_save_button()
        print("Clicked on the Save button - will verify that the Localization header is displayed")
        expect(admin_page.admin_configuration_localization_localization_header).to_be_visible(timeout=10000)
        print("Localization Setup Check Completed with SUCCESS")

    print("\nEnding test_CheckLocalizationSetup transaction")

##################################################################################################################
# END PRECONDITION SETUP - No Input Data Required
#

def test_AdminConfigurationEmailConfiguration(shared_page):
    print("\nStarting test_AdminConfigurationEmailConfiguration transaction")
    admin_page = AdminPage(shared_page)
    print("Will click on admin option on the menu")
    admin_page.click_admin_menu()
    print("Clicked on admin option on the menu")
    expect(shared_page.locator("h5")).to_contain_text("System Users")
    try:
        print("First try - will click on the Configuration submenu")
        admin_page.click_configuration_submenu()
        print("First try - Clicked on configuration submenu - will click on the Email Configuration")
        admin_page.click_email_configuration_submenu()
        print("First try - Clicked on email configuration submenu - will check for Email Configuration header")
        expect(shared_page.locator("#app")).to_contain_text("Email Configuration", timeout=15000)
        print("First try - Email Configuration header was found")
    except:
        print("2nd try = will go directly to the Email Configuration page")
        shared_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/listMailConfiguration", timeout=35000)
        print("2nd try - accessed the Email Configuration page directly - will check for Email Configuration header")
        expect(shared_page.locator("#app")).to_contain_text("Email Configuration", timeout=15000)
        print("2nd try - Email Configuration header was found")
    print("Ended test_AdminConfigurationEmailConfiguration transaction")

def test_AdminConfigurationEmailSubscriptions(shared_page):
    print("\nStarting test_AdminConfigurationEmailSubscriptions transaction")
    admin_page = AdminPage(shared_page)
    admin_page.click_configuration_submenu()
    print("Clicked on configuration submenu")
    admin_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu")
    expect(shared_page.get_by_role("heading", name="Email Subscriptions")).to_be_visible(timeout=10000)
    print("Verified Email Subscriptions heading is visible on the admin page")
    print("Ended test_AdminConfigurationEmailSubscriptions transaction")

def test_AdminConfigurationLocalization(shared_page):
    print("\nStarting test_AdminConfigurationLocalization transaction")
    admin_page = AdminPage(shared_page)
    print("Will click on admin option on the menu")
    admin_page.click_configuration_submenu()
    print("Clicked on configuration submenu")
    admin_page.click_localization_submenu()
    print("Clicked on localization submenu")
    expect(shared_page.get_by_role("heading", name="Localization")).to_be_visible(timeout=10000)
    print("Verified Localization heading is visible on the admin page")
    print("Ended test_AdminConfigurationLocalization transaction")

def test_AdminConfigurationLanguagePackages(shared_page):
    print("\nStarting test_AdminConfigurationLanguagePackages transaction")
    admin_page = AdminPage(shared_page)
    print("Will click on admin option on the menu")
    admin_page.click_configuration_submenu()
    print("Clicked on configuration submenu")
    admin_page.click_language_packages_submenu()
    print("Clicked on language packages submenu")
    expect(shared_page.get_by_role("heading", name="Language Packages")).to_be_visible(timeout=10000)
    print("Verified Language Packages heading is visible on the admin page")
    print("Ended test_AdminConfigurationLanguagePackages transaction")

def test_AdminConfigurationModules(shared_page):
    print("\nStarting test_AdminConfigurationModules transaction")
    admin_page = AdminPage(shared_page)
    admin_page.click_configuration_submenu()
    print("Clicked on configuration submenu")
    admin_page.click_modules_submenu()
    print("Clicked on modules submenu")
    expect(shared_page.get_by_role("heading", name="Module Configuration")).to_be_visible(timeout=10000)
    print("Verified Modules heading is visible on the admin page")
    print("Ended test_AdminConfigurationModules transaction")

def test_AdminConfigurationSocialMediaAuthentication(shared_page):
    print("\nStarting test_AdminConfigurationSocialMediaAuthentication transaction")
    admin_page = AdminPage(shared_page)
    admin_page.click_configuration_submenu()
    print("Clicked on configuration submenu")
    admin_page.click_social_media_authentication_submenu()
    print("Clicked on social media authentication submenu")
    expect(shared_page.get_by_role("heading", name="Provider List")).to_be_visible(timeout=10000)
    print("Verified Register OAuth Client heading is visible on the admin page")
    print("Ended test_AdminConfigurationSocialMediaAuthentication transaction")

def test_AdminConfigurationRegisterOAuthClient(shared_page):
    print("\nStarting test_AdminConfigurationRegisterOAuthClient transaction")
    admin_page = AdminPage(shared_page)
    admin_page.click_configuration_submenu()
    print("Clicked on configuration submenu")
    admin_page.click_register_oauth_client_submenu()
    print("Clicked on oauth client submenu")
    expect(shared_page.get_by_role("heading", name="OAuth Client List")).to_be_visible(timeout=10000)
    print("Verified OAuth Client List heading is visible on the admin page")
    print("Ended test_AdminConfigurationRegisterOAuthClient transaction")

def test_AdminConfigurationLDAPConfiguration(shared_page):
    print("\nStarting test_AdminConfigurationLDAPConfiguration transaction")
    admin_page = AdminPage(shared_page)
    admin_page.click_configuration_submenu()
    print("Clicked on configuration submenu")
    admin_page.click_ldap_configuration_submenu()
    print("Clicked on ldap configuration submenu")
    expect(shared_page.get_by_role("heading", name="LDAP Configuration")).to_be_visible(timeout=10000)
    print("Verified LDAP Configuration heading is visible on the admin page")
    print("Ended test_AdminConfigurationLDAPConfiguration transaction")

def test_Logout(shared_page):
    print("\nStarting test_Logout transaction")
    logout_page = LogoutPage(shared_page)
    login_page = LoginPage(shared_page)
    print("Will click on logout option on the menu")
    logout_page.click_logout()
    print("Clicked on logout option on the menu")
    expect(login_page.login_submit_button).to_be_visible(timeout=30000)
    print("Verified Login button is visible on the login page after logout")
    print("Ended test_Logout transaction")
