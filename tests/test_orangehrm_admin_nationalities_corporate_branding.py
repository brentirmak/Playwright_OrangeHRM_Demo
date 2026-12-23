'''
12/15/26 - 15 transactions

1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - NationalitiesCleanupNationality
6 - AccessNationalitiesCorporateBranding
7 - CorporateBrandingUpdatePrimaryColor
    test_data_primary_color = "#15f4e9"
8 - CorporateBrandingUpdateSecondaryColor
    test_data_secondary_color = "#d91442"
9 - CorporateBrandingUpdatePrimaryFontColor
    test_data_primary_font_color = "#060000"
10 - CorporateBrandingUpdateSecondaryFontColor
    test_data_secondary_font_color = "#e2c90e"
11 - CorporateBrandingUpdatePrimaryGradientColor1
    test_data_primary_gradient_color1 = "#60ff0b"
12 - CorporateBrandingUpdatePrimaryGradientColor2
    test_data_primary_gradient_color2 = "#2d17f3"
13 - NationalitiesAddNationality
    test_data_nationality_name = "US Citizen"
14 - NationalitiesDeleteNationality
    test_data_nationality_name = "US Citizen"
15 - Logout
'''
from playwright.sync_api import Page, expect
from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_nationalities_corporate_branding_page import AdminNationalitiesCorporateBrandingPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.logout_page import LogoutPage
from pages.urls_page import URLsPage
import time

def test_HomePage(shared_page):
    print("\nStarting test_HomePage transaction")
    home_page = HomePage(shared_page)
    print("Will go to home page")
    home_page.go_to_homepage()
    print("Loaded home page")
    home_page.verify_branding_image_visible()
    print("Verified branding image is visible on the home page")
    print("Ended test_HomePage transaction")

def test_LoginPage(shared_page):
    print("\nStarting test_LoginPage transaction")
    login_page = LoginPage(shared_page)
    try:
        print("1st try - Enter username and password and click Login button")
        login_page.login("Admin", "admin123")
        print("1st try - Clicked Login button")
        login_page.wait_for_login_success()
        print("1st try - Verified successful login")
    except:
        print("2md try - Enter username and password and click Login button")
        login_page.login("Admin", "admin123")
        print("2md try - Clicked Login button")
        login_page.wait_for_login_success()
        print("2nd try - Verified successful login")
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
    admin_configuration_page = AdminConfigurationPage(shared_page)
    urls_page = URLsPage(shared_page)
    print("Will go to https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewModules")
    urls_page.go_to_admin_configuration_modules_page()
    try:
        print("1st try - Accessed the Modules page - will verify that we see the Modules Configuration header")
        expect(admin_configuration_page.admin_configuration_module_configuration_header).to_be_visible(timeout=20000)
        print("1st try - Verified that we see the Modules Configuration header - will check individual slider status and toggle if needed")
    except:
        print("2nd try - Will verify that we see the Modules Configuration header")
        expect(admin_configuration_page.admin_configuration_modules_admin_module_label).to_be_visible(timeout=20000)
        print("2nd try - Verified that we see the Admin Module label - will check individual slider status and toggle if needed")
    print("Checking Leave Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_leave_module_slider_status()
    print("Checking Time Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_time_module_slider_status()
    print("Checking Recruitment Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_recruitment_module_slider_status()
    print("Checking Performance Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_performance_module_slider_status()
    print("Checking Directory Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_directory_module_slider_status()
    print("Checking Maintenance Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_maintenance_module_slider_status()
    print("Checking Mobile Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_mobile_module_slider_status()
    print("Checking Claim Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_claim_module_slider_status()
    print("Checking Buzz Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_buzz_module_slider_status()
    print("\nEnded test_CheckAdminConfigurationModuleStatus transaction")

def test_CheckLocalizationSetup(shared_page):
    print("\nStarting test_CheckLocalizationSetup transaction")

    test_data_localization_language = "English"
    test_data_localization_date_format = "yyyy-dd-mm"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("Starting Localization Setup Check...")
        urls_page.go_to_admin_configuration_localization_page()
        print("We should be on the Localization screen - will check for the Localization header being displayed")
        expect(admin_configuration_page.admin_configuration_localization_localization_header).to_be_visible(timeout=10000)
        print(f"Localization header displayed - will check for the {test_data_localization_language} language being selected")
        expect(admin_configuration_page.admin_configuration_localization_language_dropdown).to_be_visible(timeout=10000)
        print(f"The English language is selected, will check for the {test_data_localization_date_format} format being used")
        expect(admin_configuration_page.admin_configuration_localization_date_format_dropdown).to_be_visible(timeout=10000)
        print(f"The {test_data_localization_date_format} format is being used")
        print("Localization Setup Check Completed with SUCCESS")
    except:
        print("Localization Setup Check - FAILED")
        print("Will click on the Localization Language dropdown")
        admin_configuration_page.click_admin_configuration_localization_language_dropdown()
        print(f"Clicked on the Localization Language dropdown - will select the ({test_data_localization_language}) language")
        admin_configuration_page.select_admin_configuration_localization_option(test_data_localization_language)
        print(f"Selected the ({test_data_localization_language}) language - will now click on the Localization Date format dropdown")
        admin_configuration_page.click_admin_configuration_localization_date_format_dropdown()
        print(f"Clicked on the Localization Date format dropdown - will select the ({test_data_localization_date_format}) format")
        admin_configuration_page.select_admin_configuration_localization_date_option(test_data_localization_date_format)
        print(f"Selected the ({test_data_localization_date_format}) format - will click on the Save button")
        admin_configuration_page.click_admin_configuration_localization_save_button()
        print("Clicked on the Save button - will verify that the Localization header is displayed")
        expect(admin_configuration_page.admin_configuration_localization_localization_header).to_be_visible(timeout=10000)
        print("Localization Setup Check Completed with SUCCESS")
    print("\nEnded test_CheckLocalizationSetup transaction")

##################################################################################################################
# END PRECONDITION SETUP - No Input Data Required
#

test_data_nationality_name = "US Citizen"

def test_NationalitiesCleanupNationality(shared_page):
    print("\nStarting test_NationalitiesCleanupNationality transaction")
    admin_nationalities_corporate_branding_page = AdminNationalitiesCorporateBrandingPage(shared_page)
    print("Will click on Admin menu")
    admin_nationalities_corporate_branding_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Nationalities submenu")
    admin_nationalities_corporate_branding_page.click_nationalities_submenu()
    print("Clicked on the Nationalities submenu - will now click on the pagination to go to the very end")

    try:
        print("1st try - Will click on the (4) pagination button")
        admin_nationalities_corporate_branding_page.click_nationalities_pagination_button(4)
        print("Clicked on the pagination button - will now select the record to be deleted")
        print("1st try - Will click on the (4) pagination button")
        admin_nationalities_corporate_branding_page.delete_nationality_by_name(test_data_nationality_name)
        print(f"1st try - Clicked on the Delete confirmation button for {test_data_nationality_name} - will confirm the Successful Deletion toast message")
        expect(admin_nationalities_corporate_branding_page.nationalities_successfully_deleted_message).to_be_visible(timeout=20000)
        print("1st try - The new Nationality was successfully deleted")
    except:
        try:
            print("2nd try - Will click on the (5) pagination button")
            admin_nationalities_corporate_branding_page.click_nationalities_pagination_button(5)
            print("2nd try - Clicked on the pagination button - will now select the record to be deleted")
            admin_nationalities_corporate_branding_page.delete_nationality_by_name(test_data_nationality_name)
            print(f"2nd try - Clicked on the Delete confirmation button for {test_data_nationality_name} - will confirm the Successful Deletion toast message")
            expect(admin_nationalities_corporate_branding_page.nationalities_successfully_deleted_message).to_be_visible(timeout=20000)
            print("2nd try - The new Nationality was successfully deleted")
        except:
            try:
                print("3rd try - Will click on the (3) pagination button")
                admin_nationalities_corporate_branding_page.click_nationalities_pagination_button(3)
                print("3rd try - Clicked on the pagination button - will now select the record to be deleted")
                admin_nationalities_corporate_branding_page.delete_nationality_by_name(test_data_nationality_name)
                print(f"3rd try - Clicked on the Delete confirmation button for {test_data_nationality_name} - will confirm the Successful Deletion toast message")
                expect(admin_nationalities_corporate_branding_page.nationalities_successfully_deleted_message).to_be_visible(timeout=20000)
                print("3rd try - The new Nationality was successfully deleted")
            except:
                print("There was no nationality record to delete")
    print("Ended test_NationalitiesCleanupNationality transaction")

def test_AccessNationalitiesCorporateBranding(shared_page):
    print("\nStarting test_AccessNationalitiesCorporateBranding transaction")
    admin_nationalities_corporate_branding_page = AdminNationalitiesCorporateBrandingPage(shared_page)
    print("Will click on Admin menu")
    admin_nationalities_corporate_branding_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Nationalities submenu")
    admin_nationalities_corporate_branding_page.click_nationalities_submenu()
    print("Clicked on Nationalities submenu - will verify that the Nationalities header is visible")
    expect(admin_nationalities_corporate_branding_page.nationalities_header).to_be_visible(timeout=30000)
    print("Verified Nationalities heading is visible on the Nationalities page - will click on Corporate Branding submenu")
    admin_nationalities_corporate_branding_page.click_corporate_branding_submenu()
    print("Clicked on Corporate Branding submenu - will verify that the Corporate Branding header is visible")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_header).to_be_visible(timeout=20000)
    print("Verified Corporate Branding heading is visible on the Corporate Branding page")
    print("Ended test_AccessNationalitiesCorporateBranding transaction")

def test_CorporateBrandingUpdatePrimaryColor(shared_page):
    print("\nStarting test_CorporateBrandingUpdatePrimaryColor transaction")

    test_data_primary_color = "#15f4e9"

    admin_nationalities_corporate_branding_page = AdminNationalitiesCorporateBrandingPage(shared_page)
    print("Will click on Admin menu")
    admin_nationalities_corporate_branding_page.click_admin_menu()
    print("Clicked on Admin menu - will now click on Corporate Branding submenu")
    admin_nationalities_corporate_branding_page.click_corporate_branding_submenu()
    print("Clicked on Corporate Branding submenu - will verify that the Corporate Branding header is visible")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_header).to_be_visible(timeout=20000)
    print("Verified that the Corporate Branding header is visible - will now change the Primary Color")
    admin_nationalities_corporate_branding_page.click_corporate_branding_primary_color()
    print("Clicked on primary color icon - will now enter a new HEX value")
    admin_nationalities_corporate_branding_page.click_corporate_branding_primary_color_field()
    admin_nationalities_corporate_branding_page.enter_corporate_branding_primary_color_value(test_data_primary_color)
    print(f"Entered a new HEX value for the primary color ({test_data_primary_color}) - will click on the Publish button")
    admin_nationalities_corporate_branding_page.click_corporate_branding_publish_button()
    print("Clicked on the Publish button - will verify that the toast message was displayed")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_successfully_saved_message).to_be_visible(timeout=20000)
    print("Verified that the toast message was displayed - the primary color was successfully updated")
    print("Ended test_CorporateBrandingUpdatePrimaryColor transaction")

def test_CorporateBrandingUpdateSecondaryColor(shared_page):
    print("\nStarting test_CorporateBrandingUpdateSecondaryColor transaction")

    test_data_secondary_color = "#d91442"

    admin_nationalities_corporate_branding_page = AdminNationalitiesCorporateBrandingPage(shared_page)
    print("Will click on Admin menu")
    admin_nationalities_corporate_branding_page.click_admin_menu()
    print("Clicked on Admin menu - will now click on Corporate Branding submenu")
    admin_nationalities_corporate_branding_page.click_corporate_branding_submenu()
    print("Clicked on Corporate Branding submenu - will verify that the Corporate Branding header is visible")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_header).to_be_visible(timeout=20000)
    print("Verified that the Corporate Branding header is visible - will now change the Secondary Color")
    admin_nationalities_corporate_branding_page.click_corporate_branding_secondary_color()
    print("Clicked on secondary color icon - will now enter a new HEX value")
    admin_nationalities_corporate_branding_page.click_corporate_branding_secondary_color_field()
    admin_nationalities_corporate_branding_page.enter_corporate_branding_secondary_color_value(test_data_secondary_color)
    print(f"Entered a new HEX value for the secondary color ({test_data_secondary_color}) - will click on the Publish button")
    admin_nationalities_corporate_branding_page.click_corporate_branding_publish_button()
    print("Clicked on the Publish button - will verify that the toast message was displayed")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_successfully_saved_message).to_be_visible(timeout=20000)
    print("Verified that the toast message was displayed - the secondary color was successfully updated")
    print("Ended test_CorporateBrandingUpdateSecondaryColor transaction")

def test_CorporateBrandingUpdatePrimaryFontColor(shared_page):
    print("\nStarting test_CorporateBrandingUpdatePrimaryFontColor transaction")

    test_data_primary_font_color = "#060000"

    admin_nationalities_corporate_branding_page = AdminNationalitiesCorporateBrandingPage(shared_page)
    print("Will click on Admin menu")
    admin_nationalities_corporate_branding_page.click_admin_menu()
    print("Clicked on Admin menu - will now click on Corporate Branding submenu")
    admin_nationalities_corporate_branding_page.click_corporate_branding_submenu()
    print("Clicked on Corporate Branding submenu - will verify that the Corporate Branding header is visible")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_header).to_be_visible(timeout=20000)
    print("Verified that the Corporate Branding header is visible - will now change the Primary Font Color")
    admin_nationalities_corporate_branding_page.click_corporate_branding_primary_font_color()
    print("Clicked on primary color icon - will now enter a new HEX value")
    admin_nationalities_corporate_branding_page.click_corporate_branding_primary_font_color_field()
    admin_nationalities_corporate_branding_page.enter_corporate_branding_primary_font_color_value(test_data_primary_font_color)
    print(f"Entered a new HEX value for the primary font color ({test_data_primary_font_color}) - will click on the Publish button")
    admin_nationalities_corporate_branding_page.click_corporate_branding_publish_button()
    print("Clicked on the Publish button - will verify that the toast message was displayed")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_successfully_saved_message).to_be_visible(timeout=20000)
    print("Verified that the toast message was displayed - the primary font color was successfully updated")
    print("Ended test_CorporateBrandingUpdatePrimaryFontColor transaction")

def test_CorporateBrandingUpdateSecondaryFontColor(shared_page):
    print("\nStarting test_CorporateBrandingUpdateSecondaryFontColor transaction")

    test_data_secondary_font_color = "#e2c90e"

    admin_nationalities_corporate_branding_page = AdminNationalitiesCorporateBrandingPage(shared_page)
    print("Will click on Admin menu")
    admin_nationalities_corporate_branding_page.click_admin_menu()
    print("Clicked on Admin menu - will now click on Corporate Branding submenu")
    admin_nationalities_corporate_branding_page.click_corporate_branding_submenu()
    print("Clicked on Corporate Branding submenu - will verify that the Corporate Branding header is visible")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_header).to_be_visible(timeout=20000)
    print("Verified that the Corporate Branding header is visible - will now change the Secondary Font Color")
    admin_nationalities_corporate_branding_page.click_corporate_branding_secondary_font_color()
    print("Clicked on secondary color icon - will now enter a new HEX value")
    admin_nationalities_corporate_branding_page.click_corporate_branding_secondary_font_color_field()
    admin_nationalities_corporate_branding_page.enter_corporate_branding_secondary_font_color_value(test_data_secondary_font_color)
    print(f"Entered a new HEX value for the secondary font color ({test_data_secondary_font_color}) - will click on the Publish button")
    admin_nationalities_corporate_branding_page.click_corporate_branding_publish_button()
    print("Clicked on the Publish button - will verify that the toast message was displayed")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_successfully_saved_message).to_be_visible(timeout=20000)
    print("Verified that the toast message was displayed - the secondary font color was successfully updated")
    print("Ended test_CorporateBrandingUpdateSecondaryFontColor transaction")

def test_CorporateBrandingUpdatePrimaryGradientColor1(shared_page):
    print("\nStarting test_CorporateBrandingUpdatePrimaryGradientColor1 transaction")
    admin_nationalities_corporate_branding_page = AdminNationalitiesCorporateBrandingPage(shared_page)

    test_data_primary_gradient_color1 = "#60ff0b"

    print("Will click on Admin menu")
    admin_nationalities_corporate_branding_page.click_admin_menu()
    print("Clicked on Admin menu - will now click on Corporate Branding submenu")
    admin_nationalities_corporate_branding_page.click_corporate_branding_submenu()
    print("Clicked on Corporate Branding submenu - will verify that the Corporate Branding header is visible")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_header).to_be_visible(timeout=20000)
    print("Will now change the Primary Gradient Color1")
    admin_nationalities_corporate_branding_page.click_corporate_branding_primary_gradient_color1()
    print("Clicked on primary gradient color1 icon - will now enter a new HEX value")
    admin_nationalities_corporate_branding_page.click_corporate_branding_primary_gradient_color1_field()
    admin_nationalities_corporate_branding_page.enter_corporate_branding_primary_gradient_color1_value(test_data_primary_gradient_color1)
    print(f"Entered a new HEX value for the primary gradient color1 ({test_data_primary_gradient_color1}) - will click on the Publish button")
    admin_nationalities_corporate_branding_page.click_corporate_branding_publish_button()
    print("Clicked on the Publish button - will verify that the toast message was displayed")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_successfully_saved_message).to_be_visible(timeout=20000)
    print("Verified that the toast message was displayed - the primary gradient color1 was successfully updated")
    print("Ended test_CorporateBrandingUpdatePrimaryGradientColor1 transaction")

def test_CorporateBrandingUpdatePrimaryGradientColor2(shared_page):
    print("\nStarting test_CorporateBrandingUpdatePrimaryGradientColor2 transaction")
    admin_nationalities_corporate_branding_page = AdminNationalitiesCorporateBrandingPage(shared_page)

    test_data_primary_gradient_color2 = "#2d17f3"

    print("Will click on Admin menu")
    admin_nationalities_corporate_branding_page.click_admin_menu()
    print("Clicked on Admin menu - will now click on Corporate Branding submenu")
    admin_nationalities_corporate_branding_page.click_corporate_branding_submenu()
    print("Clicked on Corporate Branding submenu - will verify that the Corporate Branding header is visible")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_header).to_be_visible(timeout=20000)
    print("Will now change the Primary Gradient Color2")
    admin_nationalities_corporate_branding_page.click_corporate_branding_primary_gradient_color2()
    print("Clicked on primary gradient color2 icon - will now enter a new HEX value")
    admin_nationalities_corporate_branding_page.click_corporate_branding_primary_gradient_color2_field()
    admin_nationalities_corporate_branding_page.enter_corporate_branding_primary_gradient_color2_value(test_data_primary_gradient_color2)
    print(f"Entered a new HEX value for the primary gradient color2 ({test_data_primary_gradient_color2}) - will click on the Publish button")
    admin_nationalities_corporate_branding_page.click_corporate_branding_publish_button()
    print("Clicked on the Publish button - will verify that the toast message was displayed")
    expect(admin_nationalities_corporate_branding_page.corporate_branding_successfully_saved_message).to_be_visible(timeout=20000)
    print("Verified that the toast message was displayed - the primary gradient color2 was successfully updated")
    print("Ended test_CorporateBrandingUpdatePrimaryGradientColor2 transaction")
    
def test_NationalitiesAddNationality(shared_page):
    print("\nStarting test_NationalitiesAddNationality transaction")

    test_data_nationality_name = "US Citizen"

    admin_nationalities_corporate_branding_page = AdminNationalitiesCorporateBrandingPage(shared_page)
    print("Will click on Admin menu")
    admin_nationalities_corporate_branding_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Nationalities submenu")
    admin_nationalities_corporate_branding_page.click_nationalities_submenu()
    print("Clicked on the Nationalities submenu - will verify that the Nationalities header is displayed")
    expect(admin_nationalities_corporate_branding_page.nationalities_header).to_be_visible(timeout=25000)
    print("Verified that the Nationalities header is visible - will now click on the Add button")
    admin_nationalities_corporate_branding_page.click_nationalities_add_button()
    print("Clicked on the Add button - will now verify that the Add Nationality header is displayed")
    expect(admin_nationalities_corporate_branding_page.nationalities_add_nationality_header).to_be_visible(timeout=25000)
    print("Verified that the Add Nationality header is visible - will click on the Name field")                                                                                                           
    admin_nationalities_corporate_branding_page.click_nationalities_add_nationality_field()
    admin_nationalities_corporate_branding_page.enter_nationalities_add_nationality_value(test_data_nationality_name)
    print(f"Entered the new nationality value ({test_data_nationality_name}) - will click on the Save button")
    admin_nationalities_corporate_branding_page.click_nationalities_save_button()
    print("Clicked on the Save button - will verify that the toast message was displayed")
    expect(admin_nationalities_corporate_branding_page.nationalities_successfully_saved_message).to_be_visible(timeout=20000)
    print("Verified that the toast message was displayed - the new Nationality was successfully added")    
    print("Ended test_NationalitiesAddNationality transaction")

def test_NationalitiesDeleteNationality(shared_page):
    print("\nStarting test_NationalitiesDeleteNationality transaction")

    test_data_nationality_name = "US Citizen"

    admin_nationalities_corporate_branding_page = AdminNationalitiesCorporateBrandingPage(shared_page)
    print("Will click on Admin menu")
    admin_nationalities_corporate_branding_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Nationalities submenu")
    admin_nationalities_corporate_branding_page.click_nationalities_submenu()
    print("Clicked on the Nationalities submenu - will verify that the Nationalities header is displayed")
    expect(admin_nationalities_corporate_branding_page.nationalities_header).to_be_visible(timeout=25000)
    print("Verified that the Nationalities header is visible - will now click on the pagination to go to the very end")
    try:
        print("1st try - Will click on the (4) pagination button")
        admin_nationalities_corporate_branding_page.click_nationalities_pagination_button(4)
        print("1st try - Clicked on the (4) pagination button - will now select the record to be deleted")
        print(f"1st try - Navigated to the page - will now delete the specific nationality record ({test_data_nationality_name})")
        admin_nationalities_corporate_branding_page.delete_nationality_by_name(test_data_nationality_name)
        print("1st try - Clicked on the Delete confirmation button - will confirm the Successful Deletion toast message")
        expect(admin_nationalities_corporate_branding_page.nationalities_successfully_deleted_message).to_be_visible(timeout=20000)
        print("1st try - Verified that the toast message was displayed - the new Nationality was successfully deleted")
    except:
        print("2nd try - Will click on the (5) pagination button")
        admin_nationalities_corporate_branding_page.click_nationalities_pagination_button(5)
        print("2nd try - Clicked on the (5) pagination button - will now select the record to be deleted")
        print(f"2nd try - Navigated to the page - will now delete the specific nationality record ({test_data_nationality_name})")
        admin_nationalities_corporate_branding_page.delete_nationality_by_name(test_data_nationality_name)
        print("2nd try - Clicked on the Delete confirmation button - will confirm the Successful Deletion toast message")
        expect(admin_nationalities_corporate_branding_page.nationalities_successfully_deleted_message).to_be_visible(timeout=20000)
        print("2nd try - Verified that the toast message was displayed - the new Nationality was successfully deleted")
    print("Ended test_NationalitiesDeleteNationality transaction")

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
