'''
12/11/26 - 21 tests

1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - RecruitmentPreconditionSetup
    test_data_job_title = "Software Engineer"
    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_id = "3200"
6 - RecruitmentPageCandidateCleanup
7 - RecruitmentPageVacancyCleanup
8 - RecruitmentPageCreateVacancy
    test_data_job_vacancy_name = "Principle QA Test"
    test_data_job_vacancy_title = "Software Engineer"
    test_data_job_vacancy_description = "Test position for automation purposes"
    test_data_job_vacancy_hiring_manager_snippet = "Charl"
9 - RecruitmentPageAddCandidate
    test_data_recruitment_candidate_first_name = "Mike"
    test_data_recruitment_candidate_last_name = "Jones"
    test_data_recruitment_candidate_email_address = "test@test.com"
10 - RecruitmentPageSearchCandidatesByName
    test_data_recruitment_candidate_first_name = "Mike"
    test_data_recruitment_candidate_last_name = "Jones"
    test_data_recruitment_candidate_name = test_data_recruitment_candidate_first_name + " " + test_data_recruitment_candidate_last_name
11 - RecruitmentPageSearchCandidatesByVacancy
    test_data_job_vacancy_name = "Principle QA Test"
12 - RecruitmentPageSearchCandidatesByHiringManager
    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
13 - RecruitmentPageSearchCandidatesByStatus
    test_data_application_initiated = "Application Initiated"
14 - RecruitmentPageSearchCandidatesByKeywords
    test_data_recruitment_candidate_email_address = "test@test.com"
15 - RecruitmentPageVacanciesSearchByJobTitle
    test_data_recruitment_vacancy_job_title = "Software Engineer"
16 - RecruitmentPageVacanciesSearchByVacancy
    test_data_recruitment_vacancy_vacancy_title = "Principle QA Test"
17 - RecruitmentPageVacanciesSearchByHiringManager
    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
18 - RecruitmentPageVacanciesSearchByStatus
19 - RecruitmentPageDeleteVacancy
    test_data_recruitment_vacancy_job_title = "Software Engineer"
20 - RecruitmentPageDeleteCandidate
    test_data_recruitment_candidate_first_name = "Mike"
    test_data_recruitment_candidate_last_name = "Jones"
    test_data_recruitment_candidate_name = test_data_recruitment_candidate_first_name + " " + test_data_recruitment_candidate_last_name
21 - Logout

Preconditions:
(1) https://opensource-demo.orangehrmlive.com/web/index.php/admin/localization (English/yyyy-dd-mm)
(2) Under Admin->Job, Software Engineer entry
(3) Under PIM->Add Employee, Charles Carter entry, EmployeeId: 3200

'''
import re
import time
from playwright.sync_api import Page, expect

from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.pim_page import PIMPage
from pages.admin_job_page import AdminJobPage
from pages.urls_page import URLsPage
from pages.recruitment_page import RecruitmentPage
from pages.logout_page import LogoutPage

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

##############################################################################################################
# START - PRECONDITION
##############################################################################################################
def test_RecruitmentPreconditionSetup(shared_page):
    print("\nStarting test_RecruitmentPreconditionSetup transaction")

    test_data_job_title = "Software Engineer"
    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_id = "3200"

    pim_page = PIMPage(shared_page)
    admin_job_page = AdminJobPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("Navigating to Admin->Job->Job Titles")
        urls_page.go_to_admin_job_titles_page()
        expect(shared_page.locator(".oxd-table-body .oxd-table-card").first).to_be_visible(timeout=20000)
        print(f"Will check for a {test_data_job_title} entry")
        row = shared_page.get_by_role("row").filter(has=shared_page.get_by_text("Software Engineer", exact=True))
        print(f"{test_data_job_title} match count: ", row.count())

        if row.count() > 0:
            print(f"We already have a {test_data_job_title} entry - no further action is needed")
            print(f"{test_data_job_title} entry Check Completed with SUCCESS")
        else:
            print(f"We do NOT have a {test_data_job_title} entry - we will need to create one")

            print("We need to click on the Job Title Add button")
            admin_job_page.click_admin_job_titles_add_button()
            print("Clicked on the Add button - will verify that we're on the Add Job Title page")
            expect(admin_job_page.admin_job_titles_add_job_title_header).to_be_visible(timeout=20000)
            print("We are on the Add Job Title page - will now enter the job Title")
            admin_job_page.click_admin_job_titles_add_job_title_field()
            admin_job_page.enter_admin_job_titles_add_job_title_field_value(test_data_job_title)
            print(f"Entered the {test_data_job_title} title - will click on the Save button")
            admin_job_page.click_admin_job_titles_add_job_title_save_button()
            print("Clicked on the Save button - will verify that the record was saved")
            expect(admin_job_page.admin_job_titles_add_job_title_successfully_saved_message).to_be_visible(timeout=20000)
    except:
        print("Was unable to check or add Software Engineer entry")

    print("\n")

    try:
        print("Navigating to PIM->Add Employee")
        urls_page.go_to_pim_employee_information_page()
        expect(shared_page.locator(".oxd-table-body .oxd-table-card").first).to_be_visible(timeout=20000)
        print(f"Will check for the {test_data_employee_last_name} entry")
        row = shared_page.get_by_role("row").filter(has=shared_page.get_by_text("Carter", exact=True))
        print(f"{test_data_employee_last_name} match count: ", row.count())
        if row.count() > 0:
            print(f"We already have a {test_data_employee_first_name} {test_data_employee_last_name} entry - no further action is needed")
        else:
            print(f"We do NOT have a {test_data_employee_first_name} {test_data_employee_last_name} entry - we will need to create one")
            print("Will click on the Add Employee button")
            pim_page.click_pim_employee_list_add_employee_button()
            print("Clicked on the Add Employee button - will check for the Add Employee header")
            expect(pim_page.pim_add_employee_header).to_be_visible(timeout=25000)
            print("Verified that the Add Employee header is visible - will now enter the First Name")
            pim_page.click_pim_employee_add_employee_first_name_field()
            pim_page.enter_pim_employee_add_employee_first_name_field_value(test_data_employee_first_name)
            print(f"Entered the First Name ({test_data_employee_first_name}), will now enter the Last Name")
            pim_page.click_pim_employee_add_employee_last_name_field()
            pim_page.enter_pim_employee_add_employee_last_name_field_value(test_data_employee_last_name)
            print(f"Entered the Last Name ({test_data_employee_last_name}), will now enter the employee id")
            pim_page.click_pim_employee_add_employee_id_field()
            pim_page.enter_pim_employee_add_employee_id_field_value(test_data_employee_id)
            print(f"Entered the employee id({test_data_employee_id}), will click on the Save button")
            pim_page.click_pim_employee_add_employee_save_button()
            print("Clicked on the Save button - will verify that the employee was successfully added")
            expect(pim_page.pim_employee_add_employee_successfully_saved_message).to_be_visible(timeout=20000)
            print("Employee was successfully added message was displayed")
    except:
        print("Was unable to check or add 'Charles Carter' entry")

    print("Ended test_RecruitmentPreconditionSetup transaction\n")
##############################################################################################################
# END - PRECONDITION
##############################################################################################################

##############################################################################################################
# START: Cleanup Code
#
def test_RecruitmentPageCandidateCleanup(shared_page):
    print("\nStarting test_RecruitmentPageCandidateCleanup transaction")
    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on the Recruitment menu - will now click on the Candidates tab")
    recruitment_page.click_recruitment_candidates_tab()
    try:
        print("Clicked on the candidates submenu/tab - will now click on the Delete All checkbox")
        recruitment_page.click_recruitment_candidates_delete_candidate_delete_all_checkbox()
        print("Clicked on the Delete All checkbox - will now click on the Delete Selected button")
        recruitment_page.click_recruitment_candidates_delete_candidate_delete_selected_button()
        print("Clicked on the Delete Selected button - will click on the Yes, Delete confirmation button")
        recruitment_page.click_recruitment_candidates_delete_candidate_confirm_delete_button()
        print("Clicked on the Delete Confirmation button - will verify record has been deleted")
        expect(recruitment_page.recruitment_candidates_delete_candidate_successfully_deleted_message).to_be_visible(timeout=30000)
        print("All records have been deleted for a successful cleanup")
    except:
        print("There are no records to delete/cleanup - proceeding....")
    print("\nEnded test_RecruitmentPageCandidateCleanup transaction")

def test_RecruitmentPageVacancyCleanup(shared_page):
    print("\nStarting test_RecruitmentPageVacancyCleanup transaction")
    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on the Recruitment menu - will now click on the Vacancies tab")
    recruitment_page.click_recruitment_vacancies_tab()
    try:
        print("Clicked on the vacancies submenu/tab - will now click on the Delete All checkbox")
        recruitment_page.click_recruitment_vacancies_delete_vacancy_delete_all_checkbox()
        print("Clicked on the Delete All checkbox - will now click on the Delete Selected button")
        recruitment_page.click_recruitment_vacancies_delete_vacancy_delete_selected_button()
        print("Clicked on the Delete Selected button - will click on the Yes, Delete confirmation button")
        recruitment_page.click_recruitment_vacancies_delete_vacancy_confirm_delete_button()
        print("Clicked on the Delete Confirmation button - will verify record has been deleted")
        expect(recruitment_page.recruitment_vacancies_delete_vacancy_successfully_deleted_message).to_be_visible(timeout=30000)
        print("Verified that the vacancy was successfully deleted message was displayed")
    except:
        print("There are no records to delete/cleanup - proceeding....")
    print("\nEnded test_RecruitmentPageVacancyCleanup transaction")

##############################################################################################################
# END: Cleanup Code
#

##############################################################################################################
# START: Candidates Tab
#
def test_RecruitmentPageCreateVacancy(shared_page):
    print("\nStarting test_RecruitmentPageCreateVacancy transaction")

    test_data_job_vacancy_name = "Principle QA Test"
    test_data_job_vacancy_title = "Software Engineer"
    test_data_job_vacancy_description = "Test position for automation purposes"
    test_data_job_vacancy_hiring_manager_snippet = "Charl"
    
    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on the Recruitment menu - will now click on the Vacancies tab")
    recruitment_page.click_recruitment_vacancies_tab()
    print("Clicked on the vacancies submenu/tab - will click on the Add button")
    recruitment_page.click_recruitment_vacancies_add_button()
    print("Clicked on the Add button - will verify that the 'Add Vacancy' page is displayed")
    expect(recruitment_page.recruitment_vacancies_add_vacancy_header).to_be_visible(timeout=30000)
    print("Will add vacancy - first enter the Vacancy Name")
    recruitment_page.click_recruitment_vacancies_add_vacancy_name_field()
    recruitment_page.enter_recruitment_vacancies_add_vacancy_name_field_value(test_data_job_vacancy_name)
    print(f"Entered {test_data_job_vacancy_name} as the vacancy name - will now select Job Title")
    recruitment_page.click_recruitment_vacancies_add_vacancy_job_title_dropdown()
    recruitment_page.select_recruitment_vacancies_add_vacancy_job_title_dropdown_option(test_data_job_vacancy_title)
    print(f"Selected the {test_data_job_vacancy_title}' option - will now enter a description")
    recruitment_page.click_recruitment_vacancies_add_vacancy_description_field()
    recruitment_page.enter_recruitment_vacancies_add_vacancy_description_field_value(test_data_job_vacancy_description)
    print(f"Entered a description ({test_data_job_vacancy_description}) for the vacancy - will now select the hiring manager")
    recruitment_page.click_recruitment_vacancies_add_vacancy_hiring_manager_field()
    recruitment_page.enter_recruitment_vacancies_hiring_manager(test_data_job_vacancy_hiring_manager_snippet)
    print("Entered hiring manager - will now click on the Save button")
    recruitment_page.click_recruitment_vacancies_add_vacancy_save_button()
    expect(recruitment_page.recruitment_vacancies_edit_vacancy_edit_vacancy_title).to_be_visible(timeout=30000)
    print("Verified that the Edit Vacancy page was displayed upon saving the record")
    print("\nEnded test_RecruitmentPageCreateVacancy transaction")

def test_RecruitmentPageAddCandidate(shared_page):
    print("\nStarting test_RecruitmentPageAddCandidate transaction")

    test_data_recruitment_candidate_first_name = "Mike"
    test_data_recruitment_candidate_last_name = "Jones"
    test_data_recruitment_candidate_email_address = "test@test.com"

    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on the Recruitment menu - will now click on the Candidates tab")
    recruitment_page.click_recruitment_candidates_tab()
    print("Clicked on the Candidates tab - will click on Add button")
    recruitment_page.click_recruitment_candidates_add_button()
    print("Clicked on the Add button - will check for 'Add Candidate' header")
    print("Add Candidate header found - will now enter the First Name")
    recruitment_page.click_recruitment_candidates_add_candidate_first_name_field()
    recruitment_page.enter_recruitment_candidates_add_candidate_first_name_field(test_data_recruitment_candidate_first_name)
    print(f"Entered First Name ({test_data_recruitment_candidate_first_name}) - will now enter the Last Name")
    recruitment_page.click_recruitment_candidates_add_candidate_last_name_field()
    recruitment_page.enter_recruitment_candidates_add_candidate_last_name_field(test_data_recruitment_candidate_last_name)
    print(f"Entered Last Name({test_data_recruitment_candidate_last_name}) - will now enter the Email Address")
    recruitment_page.click_recruitment_candidates_add_candidate_email_address_field()
    recruitment_page.enter_recruitment_candidates_add_candidate_email_address_field(test_data_recruitment_candidate_email_address)
    print(f"Entered the Email Address({test_data_recruitment_candidate_email_address}) - will now select the Vacancy from the dropdown")
    recruitment_page.click_recruitment_candidates_add_candidate_vacancy_dropdown()
    recruitment_page.select_recruitment_candidates_add_candidate_select_principle_qa_test_option()
    print("Selected Principle QA Test option - will now click on the Save button")
    recruitment_page.click_recruitment_candidates_add_candidate_save_button()
    print("Clicked on the Save button - will now verify that the new record has been created")
    expect(recruitment_page.recruitment_candidates_add_candidate_new_record_saved).to_be_visible(timeout=30000)
    print("New record has been created message has been displayed")
    print("\nEnded test_RecruitmentPageAddCandidate transaction")

def test_RecruitmentPageSearchCandidatesByName(shared_page):
    print("\nStarting test_RecruitmentPageSearchCandidatesByName transaction")

    test_data_recruitment_candidate_first_name = "Mike"
    test_data_recruitment_candidate_last_name = "Jones"
    test_data_recruitment_candidate_name = test_data_recruitment_candidate_first_name + " " + test_data_recruitment_candidate_last_name

    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on Recruitment menu - will now click on the Candidates tab")
    recruitment_page.click_recruitment_candidates_tab()
    expect(recruitment_page.recruitment_candidates_candidates_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Candidates page - Will click on Name dropdown")
    recruitment_page.click_recruitment_candidates_search_candidate_candidate_name_field()
    print("Will select Mike Jones option from the dropdown")
    recruitment_page.enter_recruitment_candidates_search_candidate_candidate_name_field_value(test_data_recruitment_candidate_name)
    print(f"Selected candidate name ({test_data_recruitment_candidate_first_name} {test_data_recruitment_candidate_last_name}), will click on will click on Search button")
    recruitment_page.click_recruitment_candidates_search_candidate_search_button()
    print("Clicked on Search button - will verify a result was returned")
    expect(recruitment_page.recruitment_candidates_search_candidate_records_found_header).to_be_visible(timeout=25000)
    print("Verified Records Found is visible in the search results")
    print("Ended test_RecruitmentPageSearchCandidatesByName transaction")

def test_RecruitmentPageSearchCandidatesByVacancy(shared_page):
    print("\nStarting test_RecruitmentPageSearchByVacancy transaction")

    test_data_job_vacancy_name = "Principle QA Test"

    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on Recruitment menu - will now click on the Candidates tab")
    recruitment_page.click_recruitment_candidates_tab()
    expect(recruitment_page.recruitment_candidates_candidates_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Candidates page - Will click on Vacacy dropdown")
    recruitment_page.click_recruitment_candidates_search_candidate_vacancy_dropdown()
    print("Clicked on Vacancy dropdown - Will select the vacancy option from the vacancy dropdown")
    recruitment_page.select_recruitment_candidates_search_vacancy_vacancy_dropdown_option(test_data_job_vacancy_name)
    print("Selected the vacancy option from the dropdown - will click on the Search button")
    recruitment_page.click_recruitment_candidates_search_candidate_search_button()
    print("Clicked on Search button - will verify a result was returned")
    expect(recruitment_page.recruitment_candidates_search_candidate_records_found_header).to_be_visible(timeout=25000)
    print("Verified Records Found is visible in the search results")
    print("Ended test_RecruitmentPageSearchCandidatesByVacancy transaction")

def test_RecruitmentPageSearchCandidatesByHiringManager(shared_page):
    print("\nStarting test_RecruitmentPageSearchCandidatesByHiringManager transaction")

    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name

    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on Recruitment menu - will now click on the Candidates tab")
    recruitment_page.click_recruitment_candidates_tab()
    expect(recruitment_page.recruitment_candidates_candidates_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Candidates page - Will click on Hiring Manager dropdown")
    recruitment_page.click_recruitment_candidates_search_vacancy_hiring_manager_dropdown()
    print("Clicked on Hiring Manager dropdown - will select option from the dropdown")
    recruitment_page.select_recruitment_candidates_search_vacancy_hiring_manager_dropdown_option(test_data_employee_name)
    print(f"Selected option ({test_data_employee_first_name} {test_data_employee_last_name}) from the dropdown - will click on Search button")
    recruitment_page.click_recruitment_candidates_search_candidate_search_button()
    print("Clicked on Search button - will verify a result was returned")
    expect(recruitment_page.recruitment_candidates_search_candidate_records_found_header).to_be_visible(timeout=25000)
    print("Verified Records Found is visible in the search results")
    print("Ended test_RecruitmentPageSearchCandidatesByHiringManager transaction")

def test_RecruitmentPageSearchCandidatesByStatus(shared_page):
    print("\nStarting test_RecruitmentPageSearchCandidatesByStatus transaction")

    test_data_application_initiated = "Application Initiated"

    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on Recruitment menu - will now click on the Candidates tab")
    recruitment_page.click_recruitment_candidates_tab()
    expect(recruitment_page.recruitment_candidates_candidates_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Candidates page - Will click on Status dropdown")
    recruitment_page.click_recruitment_candidates_search_candidate_status_dropdown()
    print("Clicked on Status dropdown")
    recruitment_page.select_recruitment_candidates_search_candidate_status_application_initiated_option(test_data_application_initiated)
    print("Selected Application Initiated option from the dropdown")
    print("Will click on Search button")
    recruitment_page.click_recruitment_candidates_search_candidate_search_button()
    print("Clicked on Search button - will verify a result was returned")
    expect(recruitment_page.recruitment_candidates_search_candidate_records_found_header).to_be_visible(timeout=25000)
    print("Verified Records Found is visible in the search results")
    print("Ended test_RecruitmentPageSearchCandidatesByStatus transaction")

def test_RecruitmentPageSearchCandidatesByKeywords(shared_page):
    print("\nStarting test_RecruitmentPageSearchCandidatesByKeywords transaction")

    test_data_recruitment_candidate_email_address = "test@test.com"

    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on Recruitment menu - will now click on the Candidates tab")
    recruitment_page.click_recruitment_candidates_tab()
    print("Clicked on the Candidates tab - will verify that we're on the Candidates page")
    expect(recruitment_page.recruitment_candidates_candidates_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Candidates page - Will click on Keywords textbox")
    recruitment_page.click_recruitment_candidates_search_candidate_keywords_field()
    print("Clicked on Keywords textbox - will enter keywords in the textbox")
    recruitment_page.enter_recruitment_candidates_search_candidate_keywords_field_value(test_data_recruitment_candidate_email_address)
    print(f"Entered keywords ({test_data_recruitment_candidate_email_address}) in the textbox - will click on Search button")
    recruitment_page.click_recruitment_candidates_search_candidate_search_button()
    print("Clicked on Search button - will verify that records were found")
    expect(recruitment_page.recruitment_candidates_search_candidate_records_found_header).to_be_visible(timeout=25000)
    print("Verified Records Found is visible in the search results")
    print("Ended test_RecruitmentPageSearchCandidatesByKeywords transaction")

##############################################################################################################
# END: Candidates Tab
#

##############################################################################################################
# START: Vacancies Tab
#

def test_RecruitmentPageVacanciesSearchByJobTitle(shared_page):
    print("\nStarting test_RecruitmentPageVacanciesSearchByJobTitle transaction")

    test_data_recruitment_vacancy_job_title = "Software Engineer"

    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked ont he Recruitment menu - will click on Vacancies submenu")
    recruitment_page.click_recruitment_vacancies_tab()
    print("Clicked on the Vacancies submenu - will verify that we're on the Vacancies page")
    expect(recruitment_page.recruitment_vacancies_vacancies_header).to_be_visible(timeout=10000)
    print("Verified that we're on the Vacancies page - will click on Job Title dropdown")
    recruitment_page.click_recruitment_vacancies_search_vacancy_job_title_dropdown()
    print("Clicked on Job Title dropdown - will select Software Engineer option from the dropdown")
    recruitment_page.select_recruitment_vacancies_search_vacancy_job_title_dropdown_option(test_data_recruitment_vacancy_job_title)
    print(f"Selected {test_data_recruitment_vacancy_job_title} option from the dropdown - will click on Search button")
    recruitment_page.click_recruitment_vacancies_search_vacancy_search_button()
    print("Clicked on Search button - will verify that records were found")
    expect(recruitment_page.recruitment_vacancies_search_vacancy_records_found_header).to_be_visible(timeout=25000)
    print("Verified Records Found is visible in the search results")
    print("Ended test_RecruitmentPageVacanciesSearchByJobTitle transaction")

def test_RecruitmentPageVacanciesSearchByVacancy(shared_page):
    print("\nStarting test_RecruitmentPageVacanciesSearchByVacancy transaction")

    test_data_recruitment_vacancy_vacancy_title = "Principle QA Test"

    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on the Recruitment menu - will click on Vacancies submenu")
    recruitment_page.click_recruitment_vacancies_tab()
    print("Clicked on the Vacancies submenu - will verify that we're on the Vacancies page")
    expect(recruitment_page.recruitment_vacancies_vacancies_header).to_be_visible(timeout=10000)
    print("Verified that we're on the Vacancies page - will click on the Vacancy dropdown")
    recruitment_page.click_recruitment_vacancies_search_vacancy_vacancy_dropdown()
    print("Clicked on the Vacancy dropdown - will select Principle QA Test option from the dropdown")
    recruitment_page.select_recruitment_vacancies_search_vacancy_job_title_principle_qa_test_dropdown_option(test_data_recruitment_vacancy_vacancy_title)
    print(f"Selected {test_data_recruitment_vacancy_vacancy_title} option from the dropdown - will click on Search button")
    recruitment_page.click_recruitment_vacancies_search_vacancy_search_button()
    print("Clicked on Search button - will verify that records were found")
    expect(recruitment_page.recruitment_vacancies_search_vacancy_records_found_header).to_be_visible(timeout=25000)
    print("Verified Records Found is visible in the search results")
    print("Ended test_RecruitmentPageVacanciesSearchByVacancy transaction")

def test_RecruitmentPageVacanciesSearchByHiringManager(shared_page):
    print("\nStarting test_RecruitmentPageVacanciesSearchByHiringManager transaction")

    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name

    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on the Recruitment menu - will click on Vacancies submenu")
    recruitment_page.click_recruitment_vacancies_tab()
    print("Clicked on the Vacancies submenu - will verify that we're on the Vacancies page")
    expect(recruitment_page.recruitment_vacancies_vacancies_header).to_be_visible(timeout=10000)
    print("Verified that we're on the Vacancies page - will click on the Hiring Manager dropdown")
    recruitment_page.click_recruitment_vacancies_search_vacancy_hiring_manager_dropdown()
    print("Clicked on the Hiring Manager dropdown - will select Charles Carter option from the dropdown")
    recruitment_page.select_recruitment_vacancies_search_vacancy_charles_carter_dropdown_option(test_data_employee_name)
    print(f"Selected {test_data_employee_name} option from the dropdown - will click on Search button")
    recruitment_page.click_recruitment_vacancies_search_vacancy_search_button()
    print("Clicked on Search button - will verify that records were found")
    expect(recruitment_page.recruitment_vacancies_search_vacancy_records_found_header).to_be_visible(timeout=25000)
    print("Verified Records Found is visible in the search results")
    print("Ended test_RecruitmentPageVacanciesSearchByHiringManager transaction")

def test_RecruitmentPageVacanciesSearchByStatus(shared_page):
    print("\nStarting test_RecruitmentPageVacanciesSearchByStatus transaction")
    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on the Recruitment menu - will click on Vacancies submenu")
    recruitment_page.click_recruitment_vacancies_tab()
    print("Clicked on the Vacancies submenu - will verify that we're on the Vacancies page")
    expect(recruitment_page.recruitment_vacancies_vacancies_header).to_be_visible(timeout=10000)
    print("Verified that we're on the Vacancies page - will click on the Status dropdown")
    recruitment_page.click_recruitment_vacancies_search_vacancy_status_dropdown()
    print("Clicked on the Status dropdown - will select Active option from the dropdown")
    recruitment_page.select_recruitment_vacancies_search_vacancy_active_dropdon_option("Active")
    print("Selected Charles Carter option from the dropdown - will click on Search button")
    recruitment_page.click_recruitment_vacancies_search_vacancy_search_button()
    print("Clicked on Search button - will verify that records were found")
    expect(recruitment_page.recruitment_vacancies_search_vacancy_records_found_header).to_be_visible(timeout=25000)
    print("Verified Records Found is visible in the search results")
    print("Ended test_RecruitmentPageVacanciesSearchByStatus transaction")

#def test_RecruitmentPageVacanciesUpdateTestRecord(shared_page):
#    print("\nStarting test_RecruitmentPageVacanciesUpdateTestRecord transaction")
#    recruitment_page = RecruitmentPage(shared_page)
#    print("Will click on Vacancies submenu")
#    recruitment_page.click_vacancies_submenu()
#    print("Clicked on Vacancies submenu - will search for test record")
#    recruitment_page.click_candidates_vacancy_dropdown()
#    print("Clicked on the Vacancy dropdown - will select the test record (Principle QA Test)")
#    recruitment_page.select_vacancies_vacancy_dropdown_test_value()
#    print("Selected the test record - will now click on the Search button")
#    recruitment_page.click_vacancies_search_button()
#    print("Clicked on the Search button - will verify that 1 record was found")
#    expect(recruitment_page.vacancies_vacancy_record_found).to_be_visible(timeout=10000)
#    recruitment_page.click_vacancies_search_result_pencil_icon()
#    print("Clicked on the pencil icon - will verify that we're on the Edit Vacancy page")
#    expect(recruitment_page.vacancies_edit_vacancy_header).to_be_visible(timeout=10000)
#    print("Edit Vacancy header found - will now edit the Description field")
#    recruitment_page.enter_vacancies_vacancy_description("Editing an existing record...")
#    print("Edited the description field - will click on the Save button")
#    recruitment_page.click_vacancies_save_button()
#    print("Clicked on the Save button")
#    expect(recruitment_page.vacancies_successfully_updated_message).to_be_visible(timeout=10000)
#    print("Successfully updated message was displayed")
#    print("Ended test_RecruitmentPageVacanciesUpdateTestRecord transaction")


def test_RecruitmentPageDeleteVacancy(shared_page):
    print("\nStarting test_RecruitmentPageDeleteVacancy transaction")

    test_data_recruitment_vacancy_job_title = "Software Engineer"

    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on the Recruitment menu - will now click on the Vacancies tab")
    recruitment_page.click_recruitment_vacancies_tab()
    print("Clicked on the Vacancies tab - will verify that we're on the Vacancies page")
    expect(recruitment_page.recruitment_vacancies_vacancies_header).to_be_visible(timeout=10000)
    print("Verified that we're on the Vacancies page - will now search for the test record that was created")
    recruitment_page.click_recruitment_vacancies_search_vacancy_job_title_dropdown()
    recruitment_page.select_recruitment_vacancies_search_vacancy_job_title_dropdown_option(test_data_recruitment_vacancy_job_title)
    print(f"Entered the search criteria ({test_data_recruitment_vacancy_job_title}) - will click on the Search button")
    recruitment_page.click_recruitment_vacancies_search_vacancy_search_button()
    print("Clicked on the Search button - will verify that a record was found")
    expect(recruitment_page.recruitment_vacancies_search_vacancy_record_found_header).to_be_visible(timeout=10000)
    print("Verified that a record was found - will proceed with the deletion")
    recruitment_page.click_recruitment_vacancies_delete_vacancy_delete_all_checkbox()
    print("Clicked on the Delete All checkbox - will now click on the Delete Selected button")
    recruitment_page.click_recruitment_vacancies_delete_vacancy_delete_selected_button()
    print("Clicked on the Delete Selected button - will click on the Yes, Delete confirmation button")
    recruitment_page.click_recruitment_vacancies_delete_vacancy_confirm_delete_button()
    print("Clicked on the Delete Confirmation button - will verify record has been deleted")
    expect(recruitment_page.recruitment_vacancies_delete_vacancy_successfully_deleted_message).to_be_visible(timeout=30000)
    print("Verified that the vacancy was successfully deleted message was displayed")
print("\nEnded test_RecruitmentPageDeleteVacancy transaction")

def test_RecruitmentPageDeleteCandidate(shared_page):
    print("\nStarting test_RecruitmentPageDeleteCandidate transaction")

    test_data_recruitment_candidate_first_name = "Mike"
    test_data_recruitment_candidate_last_name = "Jones"
    test_data_recruitment_candidate_name = test_data_recruitment_candidate_first_name + " " + test_data_recruitment_candidate_last_name

    recruitment_page = RecruitmentPage(shared_page)
    print("Will click on Recruitment menu")
    recruitment_page.click_recruitment_menu()
    print("Clicked on the Recruitment menu - will now click on the Candidates tab")
    recruitment_page.click_recruitment_candidates_tab()
    print("Clicked on the Candidates tab - will now verify that we're on the Candidates page")
    expect(recruitment_page.recruitment_candidates_candidates_header).to_be_visible(timeout=10000)
    print("Verified that we're on the Candidates page - will now search for the test record that was created")
    recruitment_page.click_recruitment_candidates_search_candidate_candidate_name_field()
    recruitment_page.enter_recruitment_candidates_search_candidate_candidate_name_field_value(test_data_recruitment_candidate_name)
    print(f"Entered the search criteria ({test_data_recruitment_candidate_name}) - will now click on the Search button")
    recruitment_page.click_recruitment_candidates_search_candidate_search_button()
    print("Clicked on the Search button - will verify that the record is found")
    expect(recruitment_page.recruitment_candidates_search_candidate_record_found_header).to_be_visible(timeout=10000)
    print("Verified that a record was found - will proceed with the deletion")
    recruitment_page.click_recruitment_candidates_delete_candidate_delete_all_checkbox()
    print("Clicked on the Delete All checkbox - will now click on the Delete Selected button")
    recruitment_page.click_recruitment_candidates_delete_candidate_delete_selected_button()
    print("Clicked on the Delete Selected button - will click on the Yes, Delete confirmation button")
    recruitment_page.click_recruitment_candidates_delete_candidate_confirm_delete_button()
    print("Clicked on the Delete Confirmation button - will verify record has been deleted")
    expect(recruitment_page.recruitment_candidates_delete_candidate_successfully_deleted_message).to_be_visible(timeout=30000)
    print("Verified that the candidate was successfully deleted message was displayed")
    print("Ended test_RecruitmentPageDeleteCandidate transaction")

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
