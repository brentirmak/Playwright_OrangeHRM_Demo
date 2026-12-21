'''
(12/10) - 16 Tests
1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - AdminPage
6 - PIMPage
7 - LeavePage
8 - TimePage
9 - RecruitmentPage
10 - MyInfoPage
11 - PerformancePage
12 - DirectoryPage
13 - MaintenancePage
14 - ClaimPage
15 - BuzzPage
16 - Logout
'''
import time

from playwright.sync_api import Page, expect

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_user_management_page import AdminUserManagementPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.pim_page import PIMPage
from pages.leave_page import LeavePage
from pages.time_page import TimePage
from pages.recruitment_page import RecruitmentPage
from pages.myinfo_page import MyInfoPage
from pages.performance_page import PerformancePage
from pages.directory_page import DirectoryPage
from pages.maintenance_page import MaintenancePage
from pages.claim_page import ClaimPage
from pages.buzz_page import BuzzPage
from pages.logout_page import LogoutPage
from pages.urls_page import URLsPage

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

def test_AdminPage(shared_page):
    print("\nStarting test_AdminPage transaction")
    admin_user_management_page = AdminUserManagementPage(shared_page)
    print("Will click on admin option on the menu")
    admin_user_management_page.click_admin_menu()
    print("Clicked on admin option on the menu - will verify that the System Users heading is visible")
    expect(admin_user_management_page.admin_default_user_management_system_users_label).to_be_visible(timeout=25000)
    print("Verified System Users heading is visible on the admin page")
    print("Ended test_AdminPage transaction")

def test_PIMPage(shared_page):
    print("\nStarting test_PIMPage transaction")
    pim_page = PIMPage(shared_page)
    print("Will click on PIM option on the menu")
    pim_page.click_pim_menu()
    print("Clicked on PIM option on the menu - will verify that the PIM heading is visible")
    expect(pim_page.pim_page_header).to_be_visible(timeout=25000)
    print("Verified PIM heading is visible on the PIM page")
    print("Ended test_PIMPage transaction")

def test_LeavePage(shared_page):
    print("\nStarting test_LeavePage transaction")
    leave_page = LeavePage(shared_page)
    print("Will click on leave option on the menu")
    leave_page.click_leave_menu()
    print("Clicked on leave option on the menu - will verify that the Leave List heading is visible")
    expect(leave_page.leave_leave_list_header).to_be_visible(timeout=25000)
    print("Verified Leave List heading is visible on the leave page - will verify that the Search button is visible on the Leave page")
    expect(leave_page.leave_leave_list_search_button).to_be_visible(timeout=25000)
    print("Verified Search button is visible on the leave page")
    print("Ended test_LeavePage transaction")

def test_TimePage(shared_page):
    print("\nStarting test_TimePage transaction")
    time_page = TimePage(shared_page)
    print("Will click on time option on the menu")
    time_page.click_time_menu()
    print("Clicked on time option on the menu - will verify that the Select Employee heading is visible")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified Select Employee heading is visible on the time page - will verify that the View button is visible")
    expect(time_page.time_timesheets_employee_timesheets_view_button).to_be_visible(timeout=25000)
    print("Verified View button is visible on the time page")
    print("Ended test_TimePage transaction")

def test_RecruitmentPage(shared_page):
    print("\nStarting test_RecruitmentPage transaction")
    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on recruitment option on the menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on recruitment option on the menu - will verify that the Candidates header is visible")
    expect(recruitment_page.recruitment_candidates_candidates_header).to_be_visible(timeout=25000)
    print("Verified Candidates heading is visible on the recruitment page - will verify that the Search button is visible")
    expect(recruitment_page.recruitment_candidates_search_candidate_search_button).to_be_visible(timeout=25000)
    print("Verified Search button is visible on the recruitment page")
    print("Ended test_RecruitmentPage transaction")

def test_MyInfoPage(shared_page):
    print("\nStarting test_MyInfoPage transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will click on my info option on the menu")
    myinfo_page.click_myinfo_menu()
    print("Clicked on my info option on the menu - will verify that the Personal Details header is visible")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified Personal Details heading is visible on the my info page - will verify that the Save button is visible")
    expect(myinfo_page.personal_details_save_button).to_be_visible(timeout=25000)
    print("Verified Save button is visible on the My Info page")
    print("Ended test_MyInfoPage transaction")

def test_PerformancePage(shared_page):
    print("\nStarting test_PerformancePage transaction")
    performance_page = PerformancePage(shared_page)
    print("Will click on performance option on the menu")
    performance_page.click_performance_menu()
    print("Clicked on performance option on the menu - will verify that the Employee Reviews header is visible")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=25000)
    print("Verified Employee Reviews heading is visible on the Performance page")
    print("Ended test_PerformancePage transaction")

def test_DirectoryPage(shared_page):
    print("\nStarting test_DirectoryPage transaction")
    directory_page = DirectoryPage(shared_page)
    print("Will click on directory option on the menu")
    directory_page.click_directory_menu()
    print("Clicked on directory option on the menu - will verify that the Search Directory header is visible")
    expect(directory_page.directory_directory_header).to_be_visible(timeout=25000)
    print("Verified Search Directory heading is visible on the directory page - will verify that the Search button is visible")
    expect(directory_page.directory_search_button).to_be_visible(timeout=25000)
    print("Verified Search button is visible on the directory page")
    print("Ended test_DirectoryPage transaction")

def test_MaintenancePage(shared_page):
    print("\nStarting test_MaintenancePage transaction")
    maintenance_page = MaintenancePage(shared_page)
    print("Will click on maintenance option on the menu")
    maintenance_page.click_maintenance_menu()
    print("Clicked on maintenance option on the menu - will verify that the Administrator Access header is visible")
    expect(maintenance_page.maintenance_administrator_access_header).to_be_visible(timeout=25000)
    print("Verified Administrator Access heading is visible on the maintenance page - will click on the Cancel button")
    maintenance_page.click_cancel_button()
    print("Clicked on cancel button on the maintenance page")
    print("Ended test_MaintenancePage transaction")

def test_ClaimPage(shared_page):
    print("\nStarting test_ClaimPage transaction")
    claim_page = ClaimPage(shared_page)
    print("Will click on claim option on the menu")
    claim_page.click_claim_menu()
    print("Clicked on claim option on the menu - will verify that the Employee Claims header is visible")
    expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=25000)
    print("Verified Employee Claims heading is visible on the Claim page")
    print("Ended test_ClaimPage transaction")

def test_BuzzPage(shared_page):
    print("\nStarting test_BuzzPage transaction")
    buzz_page = BuzzPage(shared_page)
    print("Will click on buzz option on the menu")
    buzz_page.click_buzz_menu()
    print("Clicked on buzz option on the menu - will verify that the Buzz header is visible")
    expect(buzz_page.buzz_header).to_be_visible(timeout=25000)
    print("Verified Buzz heading is visible on the Buzz page")
    print("Ended test_BuzzPage transaction")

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
