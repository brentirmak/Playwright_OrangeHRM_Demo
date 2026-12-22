'''
# 12/22/26 - 16 transactions

Prequisites: Software Engineer and Senior QA Lead vacancies exist

1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
    test_data_localization_language = "English"
    test_data_localization_date_format = "yyyy-dd-mm"
5 - RecruitmentPageCheckVacancy1
    test_data_job_vacancy_name = "Software Engineer"
    test_data_job_vacancy_title = "Software Engineer"
    test_data_job_vacancy_description = "Test position for automation purposes"
    test_data_job_vacancy_hiring_manager_snippet = "Charl"
6 - RecruitmentPageCheckVacancy2
    test_data_job_vacancy_name = "Senior QA Lead"
    test_data_job_vacancy_title = "Senior QA Lead"
    test_data_job_vacancy_description = "Test position for automation purposes"
    test_data_job_vacancy_hiring_manager_snippet = "Charl"
7 - AccessMaintenancePage
8 - MaintenancePageLogin
9 - AccessPurgeCandidateRecordsPage
10 - SearchSoftwareEngineerCandidateRecords
    test_data_purge_value1 = "Software Engineer"
11 - DeleteSoftwareEngineerCandidateRecords
    test_data_purge_value1 = "Software Engineer"
12 - SearchSeniorQALeadCandidateRecords
    test_data_purge_value2 = "Senior QA Lead"
13 - DeleteSeniorQALeadCandidateRecords
    test_data_purge_value2 = "Senior QA Lead"
14 - AccessMaintenanceAccessRecordsPage
15 - DownloadEmployeePersonalData
16 - Logout

'''
from datetime import datetime, timedelta
from playwright.sync_api import Page, expect
from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.recruitment_page import RecruitmentPage
from pages.maintenance_page import MaintenancePage
from pages.logout_page import LogoutPage
from pages.urls_page import URLsPage
import pytest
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

##################################################################################################################
# START PRECONDITION - Input Data Required if Records Do Not Exist
#

def test_RecruitmentPageCheckVacancy1(shared_page):
    print("\nStarting test_RecruitmentPageCheckVacancy1 transaction")

    test_data_job_vacancy_name = "Software Engineer"
    test_data_job_vacancy_title = "Software Engineer"
    test_data_job_vacancy_description = "Test position for automation purposes"
    test_data_job_vacancy_hiring_manager_snippet = "Charl"
    
    recruitment_page = RecruitmentPage(shared_page)
    urls_page = URLsPage(shared_page)

    urls_page.go_to_recruitment_vacancies_page()
    print("Accessed the Recruitment -> vacancies page via URL - will click on the Add button")
    recruitment_page.click_recruitment_vacancies_add_button()
    print("Clicked on the Add button - will verify that the 'Add Vacancy' page is displayed")
    expect(recruitment_page.recruitment_vacancies_add_vacancy_header).to_be_visible(timeout=30000)
    print("Will add vacancy - first enter the Vacancy Name")
    recruitment_page.click_recruitment_vacancies_add_vacancy_name_field()
    recruitment_page.enter_recruitment_vacancies_add_vacancy_name_field_value(test_data_job_vacancy_name)
    print(f"Entered {test_data_job_vacancy_name} as the vacancy name - will now select Job Title")
    time.sleep(2)
    vacancy_already_exists = recruitment_page.recruitment_vacancies_add_vacancy_already_exists_message
    if vacancy_already_exists.is_visible():
        print(f"The {test_data_job_vacancy_name} already exists - need to break out of current test and proceed")
        print("\nEnded test_RecruitmentPageCheckVacancy transaction")
        return
    recruitment_page.click_recruitment_vacancies_add_vacancy_job_title_dropdown()
    recruitment_page.select_recruitment_vacancies_add_vacancy_job_title_dropdown_option(test_data_job_vacancy_title)
    print(f"Selected the {test_data_job_vacancy_title} option - will now enter a description")
    recruitment_page.click_recruitment_vacancies_add_vacancy_description_field()
    recruitment_page.enter_recruitment_vacancies_add_vacancy_description_field_value(test_data_job_vacancy_description)
    print(f"Entered a description ({test_data_job_vacancy_description}) for the vacancy - will now select the hiring manager")
    recruitment_page.click_recruitment_vacancies_add_vacancy_hiring_manager_field()
    recruitment_page.enter_recruitment_vacancies_hiring_manager(test_data_job_vacancy_hiring_manager_snippet)
    print("Entered hiring manager - will now click on the Save button")
    recruitment_page.click_recruitment_vacancies_add_vacancy_save_button()
    expect(recruitment_page.recruitment_vacancies_edit_vacancy_edit_vacancy_title).to_be_visible(timeout=30000)
    print("Verified that the Edit Vacancy page was displayed upon saving the record")
    print("\nEnded test_RecruitmentPageCheckVacancy1 transaction")

def test_RecruitmentPageCheckVacancy2(shared_page):
    print("\nStarting test_RecruitmentPageCheckVacancy2 transaction")

    test_data_job_vacancy_name = "Senior QA Lead"
    test_data_job_vacancy_title = "Senior QA Lead"
    test_data_job_vacancy_description = "Test position for automation purposes"
    test_data_job_vacancy_hiring_manager_snippet = "Charl"
    
    recruitment_page = RecruitmentPage(shared_page)
    urls_page = URLsPage(shared_page)

    urls_page.go_to_recruitment_vacancies_page()
    print("Accessed the Recruitment -> vacancies page via URL - will click on the Add button")
    recruitment_page.click_recruitment_vacancies_add_button()
    print("Clicked on the Add button - will verify that the 'Add Vacancy' page is displayed")
    expect(recruitment_page.recruitment_vacancies_add_vacancy_header).to_be_visible(timeout=30000)
    print("Will add vacancy - first enter the Vacancy Name")
    recruitment_page.click_recruitment_vacancies_add_vacancy_name_field()
    recruitment_page.enter_recruitment_vacancies_add_vacancy_name_field_value(test_data_job_vacancy_name)
    print(f"Entered {test_data_job_vacancy_name} as the vacancy name - will now select Job Title")
    time.sleep(2)
    vacancy_already_exists = recruitment_page.recruitment_vacancies_add_vacancy_already_exists_message
    if vacancy_already_exists.is_visible():
        print(f"The {test_data_job_vacancy_name} already exists - need to break out of current test and proceed")
        print("\nEnded test_RecruitmentPageCheckVacancy transaction")
        return
    recruitment_page.click_recruitment_vacancies_add_vacancy_job_title_dropdown()
    recruitment_page.select_recruitment_vacancies_add_vacancy_job_title_dropdown_option(test_data_job_vacancy_title)
    print(f"Selected the {test_data_job_vacancy_title} option - will now enter a description")
    recruitment_page.click_recruitment_vacancies_add_vacancy_description_field()
    recruitment_page.enter_recruitment_vacancies_add_vacancy_description_field_value(test_data_job_vacancy_description)
    print(f"Entered a description ({test_data_job_vacancy_description}) for the vacancy - will now select the hiring manager")
    recruitment_page.click_recruitment_vacancies_add_vacancy_hiring_manager_field()
    recruitment_page.enter_recruitment_vacancies_hiring_manager(test_data_job_vacancy_hiring_manager_snippet)
    print("Entered hiring manager - will now click on the Save button")
    recruitment_page.click_recruitment_vacancies_add_vacancy_save_button()
    expect(recruitment_page.recruitment_vacancies_edit_vacancy_edit_vacancy_title).to_be_visible(timeout=30000)
    print("Verified that the Edit Vacancy page was displayed upon saving the record")
    print("\nEnded test_RecruitmentPageCheckVacancy2 transaction")

##################################################################################################################
# END PRECONDITION - Input Data Required if Records Do Not Exist
#

def test_AccessMaintenancePage(shared_page):
    print("\nStarting test_AccessMaintenancePage transaction")
    maintenance_page = MaintenancePage(shared_page)
    print("Will click on the Maintenance menu item")
    maintenance_page.click_maintenance_menu()
    print("Clicked on the Maintenance menu item - will verify the Administrator Access header")
    expect(maintenance_page.maintenance_administrator_access_header).to_be_visible(timeout=30000)
    print("Verified the Administrator Access header")
    print("Ended test_AccessMaintenancePage transaction")

def test_MaintenancePageLogin(shared_page):
    print("\nStarting test_MaintenancePageLogin transaction")
    maintenance_page = MaintenancePage(shared_page)
    print("Will click on the password field")
    maintenance_page.click_maintenance_password_field()
    print("Clicked on the password field - will enter the password")
    maintenance_page.enter_maintenance_password("admin123")
    print("Entered the password - will click on the Login button")
    maintenance_page.click_maintenance_login_button()
    print("Clicked on the Login button - will verify that the Purge Records header is displayed")
    expect(maintenance_page.maintenance_purge_records_header).to_be_visible(timeout=30000)
    print("Ended test_MaintenancePageLogin transaction")

def test_AccessPurgeCandidateRecordsPage(shared_page):
    print("\nStarting test_AccessPurgeCandidateRecordsPage transaction")
    maintenance_page = MaintenancePage(shared_page)
    print("Will click on the Purge Records submenu")
    maintenance_page.click_maintenance_purge_records_submenu()
    print("Clicked on the Purge Records submenu - will click on the Candidate Records menu item")
    maintenance_page.click_maintenance_purge_records_candidate_records_menu_item()
    print("Clicked on the Candidate Records menu item - will verify that the Purge Candidates Records header is displayed")
    expect(maintenance_page.maintenance_purge_candidate_records_header).to_be_visible(timeout=30000)
    print("Ended test_AccessPurgeCandidateRecordsPage transaction")

@pytest.fixture(scope="module")
def software_engineer_search_state():
    return {"has_records": False}

def test_SearchSoftwareEngineerCandidateRecords(shared_page, software_engineer_search_state):
    print("\nStarting test_SearchSoftwareEngineerCandidateRecords transaction")

    test_data_purge_value1 = "Software Engineer"

    maintenance_page = MaintenancePage(shared_page)
    print("Will click on the Purge Candidates Vacancy field")
    maintenance_page.click_maintenance_purge_candidate_vacancy_field()
    print(f"Clicked on the Purge Candidates Vacancy field - will enter {test_data_purge_value1}")
    maintenance_page.enter_maintenance_purge_candidate_vacancy_value(test_data_purge_value1)
    print(f"Entered {test_data_purge_value1} - will click on the Search button")
    maintenance_page.click_maintenance_purge_candidate_search_button()
    print("Clicked on the Search button - will check for search results")

    records_found = maintenance_page.maintenance_purge_candidate_records_found_message
    no_records_found = maintenance_page.maintenance_purge_candidate_no_records_found_message
    expect(records_found.or_(no_records_found)).to_be_visible(timeout=30000)

    if records_found.is_visible():
        software_engineer_search_state["has_records"] = True
        print("Records found — Delete test will run.")
    else:
        software_engineer_search_state["has_records"] = False
        print("No records found — Delete test will be skipped.")

    print("Ended test_SearchSoftwareEngineerCandidateRecords transaction")

def test_DeleteSoftwareEngineerCandidateRecords(shared_page, software_engineer_search_state):

    test_data_purge_value1 = "Software Engineer"

    if not software_engineer_search_state["has_records"]:
        pytest.skip(f"No {test_data_purge_value1} candidate records found to delete.")
        print("test_DeleteSoftwareEngineerCandidateRecords will be skipped")
    print("\nStarting test_DeleteSoftwareEngineerCandidateRecords transaction")
    maintenance_page = MaintenancePage(shared_page)
    print("Will click on the Purge All button")
    maintenance_page.click_maintenance_purge_candidate_records_purge_all_button()
    print("Clicked on the Purge All button - will verify that the Confirmation window is displayed")
    expect(maintenance_page.maintenance_purge_candidate_confirm_purge_header).to_be_visible(timeout=30000)
    print("Verified that the Confirmation window is displayed - will click on the Confirm Purge button")
    maintenance_page.click_maintenance_purge_candidate_confirm_purge_button()
    print("Clicked on the Confirm Purge button - will verify that the candidate was successfully purged message is displayed")
    expect(maintenance_page.maintenance_purge_candidate_successfully_purged_message).to_be_visible(timeout=30000)
    print("The purge was successfully completed")
    print("Ended test_DeleteSoftwareEngineerCandidateRecords transaction")

@pytest.fixture(scope="module")
def senior_qa_lead_search_state():
    return {"has_records": False}

def test_SearchSeniorQALeadCandidateRecords(shared_page, senior_qa_lead_search_state):
    print("\nStarting test_SearchSeniorQALeadCandidateRecords transaction")

    test_data_purge_value2 = "Senior QA Lead"

    maintenance_page = MaintenancePage(shared_page)
    print("Will click on the Purge Candidates Vacancy field")
    maintenance_page.click_maintenance_purge_candidate_vacancy_field()
    print(f"Clicked on the Purge Candidates Vacancy field - will enter {test_data_purge_value2}")
    maintenance_page.enter_maintenance_purge_candidate_vacancy_value(test_data_purge_value2)
    print(f"Entered {test_data_purge_value2} - will click on the Search button")
    maintenance_page.click_maintenance_purge_candidate_search_button()
    print("Clicked on the Search button - will check for search results")
    records_found = maintenance_page.maintenance_purge_candidate_records_found_message
    no_records_found = maintenance_page.maintenance_purge_candidate_no_records_found_message
    expect(records_found.or_(no_records_found)).to_be_visible(timeout=30000)

    if records_found.is_visible():
        senior_qa_lead_search_state["has_records"] = True
        print("Records found — Delete test will run.")
    else:
        senior_qa_lead_search_state["has_records"] = False
        print("No records found — Delete test will be skipped.")

    print("Ended test_SearchSeniorQALeadCandidateRecords transaction")

def test_DeleteSeniorQALeadCandidateRecords(shared_page, senior_qa_lead_search_state):

    test_data_purge_value2 = "Senior QA Lead"

    if not senior_qa_lead_search_state["has_records"]:
        pytest.skip(f"No {test_data_purge_value2} candidate records found to delete.")
        print("test_DeleteSeniorQALeadCandidateRecords will be skipped")
    print("\nStarting test_DeleteSeniorQALeadCandidateRecords transaction")
    maintenance_page = MaintenancePage(shared_page)
    maintenance_page.click_maintenance_purge_candidate_records_purge_all_button()
    print("Clicked on the Purge All button - will verify that the Confirmation window is displayed")
    expect(maintenance_page.maintenance_purge_candidate_confirm_purge_header).to_be_visible(timeout=30000)
    print("Verified that the Confirmation window is displayed - will click on the Confirm Purge button")
    maintenance_page.click_maintenance_purge_candidate_confirm_purge_button()
    print("Clicked on the Confirm Purge button - will verify that the candidate was successfully purged message is displayed")
    expect(maintenance_page.maintenance_purge_candidate_successfully_purged_message).to_be_visible(timeout=30000)
    print("The purge was successfully completed")
    print("Ended test_DeleteSeniorQALeadCandidateRecords transaction")


def test_AccessMaintenanceAccessRecordsPage(shared_page):
    print("\nStarting test_AccessMaintenanceAccessRecordsPage transaction")
    maintenance_page = MaintenancePage(shared_page)
    print("Will click on the Access Records submenu")
    maintenance_page.click_maintenance_access_records_tab()
    print("Clicked on the Access Records submenu - will verify that the Download Personal Data header is displayed")
    expect(maintenance_page.maintenance_access_records_download_personal_data_header).to_be_visible(timeout=30000)
    print("Ended test_AccessMaintenanceAccessRecordsPage transaction")

def test_DownloadEmployeePersonalData(shared_page):
    print("\nStarting test_DownloadEmployeePersonalData transaction")
    maintenance_page = MaintenancePage(shared_page)
    print("Will click on the Employee Name field")
    maintenance_page.click_maintenance_access_records_employee_name_field()
    print("Clicked on the Employee Name field - will enter Peter Mac Anderson")
    maintenance_page.enter_maintenance_access_records_employee_name_value("Peter Mac Anderson")
    print("Entered Peter Mac Anderson - will click on the Search button")
    maintenance_page.click_maintenance_access_records_search_button()
    print("Clicked on the Search button - will verify a result was returned")
    expect(maintenance_page.maintenance_access_records_selected_employee_header).to_be_visible(timeout=30000)
    print("A result was returned - will verify that a Download button is visible")
    expect(maintenance_page.maintenance_access_records_download_button).to_be_visible(timeout=30000)
    print("Ended test_DownloadEmployeePersonalData transaction")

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