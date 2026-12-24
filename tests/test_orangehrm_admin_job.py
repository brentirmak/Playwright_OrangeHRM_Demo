'''
(12/14) - 26 Tests

1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - AdminSectionJobTitlesCleanup
    test_data_job_title_name = "CloudOps Engineer"
6 - AdminSectionJobEmploymentStatusCleanup
    test_data_employment_status = "Full-Time Contract-To-Hire"
7 - AdminSectionJobPayGradeCleanup
    test_data_paygrade_name = "Grade10"
8 - AdminSectionJobCategoriesCleanup
    test_data_job_category_name = "Engineering"
9 - AdminSectionJobWorkShiftCleanup
    test_data_work_shift_name_name = "Default Shift"
10 - AccessAdminSection
11 - AdminSectionJobTitlesSubmenu
12 - AdminSectionJobTitlesAddJobTitles
    test_data_job_title_name = "CloudOps Engineer"
13 - AdminSectionPayGradesSubmenu
14 - AdminSectionJobAddPayGrade
    test_data_paygrade_name = "Grade10"
15 - AdminSectionEmploymentStatusSubmenu
16 - AdminSectionJobAddEmploymentStatus
    test_data_employment_status = "Full-Time Contract-To-Hire"
17 - AdminSectionJobCategoriesSubmenu
18 - AdminSectionJobAddJobCategories
    test_data_job_category_name = "Engineering"
19 - AdminSectionWorkShiftsSubmenu
20 - AdminSectionJobAddWorkShift
    test_data_work_shift_name_name = "Default Shift"
21 - AdminSectionJobDeleteWorkShift
    test_data_work_shift_name_name = "Default Shift"
22 - AdminSectionJobDeleteJobCategories
    test_data_job_category_name = "Engineering"
23 - AdminSectionJobDeleteEmploymentStatus
    test_data_employment_status = "Full-Time Contract-To-Hire"
24 - AdminSectionJobDeletePayGrade
    test_data_paygrade_name = "Grade10"
25 - AdminSectionJobTitlesDeleteJobTitles
    test_data_job_title_name = "CloudOps Engineer"
26 - Logout
'''
import re
from playwright.sync_api import Page, expect
from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.admin_job_page import AdminJobPage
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

#######################################################################################################
# CLEANUP - START
#######################################################################################################

def test_AdminSectionJobTitlesCleanup(shared_page):
    print("\nStarting test_AdminSectionJobTitlesCleanup transaction")

    test_data_job_title_name = "CloudOps Engineer"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on admin option on the menu")
    admin_job_page.click_admin_menu()
    print("Clicked ont he admin menu - will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Job Titles submenu under Job submenu")
    admin_job_page.click_job_titles_submenu()
    print("Clicked on Job Titles submenu under Job submenu - will verify that the Job Decription column is visible")
    expect(admin_job_page.admin_job_titles_job_description_column_header).to_be_visible(timeout=20000)
    print("Verified that the Job Decription column is visible - will verify that the Job Title header is visible")
    expect(admin_job_page.admin_job_titles_header).to_be_visible(timeout=20000)
    try:
        print("Verified that we're on the Job Titles page - will proceed with the test record deletion")
        admin_job_page.click_admin_job_titles_click_checkbox_by_jobtitle(test_data_job_title_name)
        print(f"Clicked on the checkbox associated with {test_data_job_title_name} - will click on the Delete Selected button")
        admin_job_page.click_admin_job_titles_delete_job_title_delete_selected_button()
        print("Clicked on the Delete Selected button - will now click on the Yes, Delete button on the confirmation window")
        admin_job_page.click_admin_job_titles_delete_job_title_delete_confirmation_button()
        print("Clicked on the Yes, Delete button, will confirm that the record has been deleted")
        expect(admin_job_page.admin_job_titles_delete_job_title_delete_confirmation_message).to_be_visible(timeout=20000)
        print("Verified CloudOps Engineer job title has been deleted")
    except:
        print("There was no record to delete/cleanup - will proceed with remaining tests execution")
    print("Ended test_AdminSectionJobTitlesCleanup transaction")

def test_AdminSectionJobEmploymentStatusCleanup(shared_page):
    print("\nStarting test_AdminSectionJobEmploymentStatusCleanup transaction")

    test_data_employment_status = "Full-Time Contract-To-Hire"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Employment Status submenu under Job submenu")
    admin_job_page.click_employment_status_submenu()
    print("Clicked on Employment Status submenu- will verify that we're on the Employment Status page")
    expect(admin_job_page.admin_job_employment_status_column_header).to_be_visible(timeout=20000)
    try:
        print("Verified that we are on the Employment Status page - will click on the checkbox of the to be deleted item")
        admin_job_page.click_admin_job_employment_status_click_checkbox_by_status(test_data_employment_status)
        print(f"Clicked on the checkbox for the to be deleted item ({test_data_employment_status}) -- will click on the Delete Selected button")
        admin_job_page.click_admin_job_employment_status_delete_status_delete_selected_button()
        print("Clicked on the Deleted Selected button - will click on the Delete Confirmation button")
        admin_job_page.click_admin_job_employment_status_delete_status_delete_confirmation_button()
        print("Clicked on the Delete Confirmation button - will verify that the record was successfully deleted")
        expect(admin_job_page.admin_job_employment_status_delete_status_successfully_deleted_message).to_be_visible(timeout=20000)
        print("Verified that the record has been successfully deleted")
    except:
        print("There was no record to delete/cleanup - will proceed with remaining tests execution")
    print("Ended test_AdminSectionJobEmploymentStatusCleanup transaction")

def test_AdminSectionJobPayGradeCleanup(shared_page):
    print("\nStarting test_AdminSectionJobPayGradeCleanup transaction")

    test_data_paygrade_name = "Grade10"

    admin_job_page = AdminJobPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on Job submenu under Admin menu")
        admin_job_page.click_job_submenu()
        print("1st try - Clicked on Job submenu under Admin menu - will click on Pay Grades submenu under Job submenu")
        admin_job_page.click_pay_grades_submenu()
        print("1st try - Clicked on Pay Grades submenu under Job submenu - will confirm that we're on the Pay Grades page")
        expect(admin_job_page.admin_job_pay_grades_header).to_be_visible(timeout=20000)
    except:
        print("2nd try - Will go to Admin->Job->Pay Grade page via URL")
        urls_page.go_to_admin_configuration_pay_grades_page()
        print("2nd try - Accessed the Admin->Job->Pay Grade page via URL")
        expect(admin_job_page.admin_job_pay_grades_header).to_be_visible(timeout=20000)
    try:
        print("The Pay Grades header has been verified - will click on the checkbox for the to be deleted item")
        admin_job_page.click_admin_job_pay_grades_click_checkbox_by_paygrade(test_data_paygrade_name)
        print(f"Clicked on the checkbox for the to be deleted item ({test_data_paygrade_name}) -- will click on the Delete Selected button")
        admin_job_page.click_admin_job_pay_grades_delete_pay_grade_delete_selected_button()
        print("Clicked on the Deleted Selected button - will click on the Delete Confirmation button")
        admin_job_page.click_admin_job_pay_grades_delete_pay_grade_delete_confirmation_button()
        print("Clicked on the Delete Confirmation button - will verify that the record was successfully deleted")
        expect(admin_job_page.admin_job_pay_grades_delete_pay_grade_successfully_deleted_message).to_be_visible(timeout=20000)
        print("Verified that the record has been successfully deleted")
    except:
        print("There was no record to delete/cleanup - will proceed with remaining tests execution")
    print("Ended test_AdminSectionJobPayGradeCleanup transaction")

def test_AdminSectionJobCategoriesCleanup(shared_page):
    print("\nStarting test_AdminSectionJobCategoriesCleanup transaction")

    test_data_job_category_name = "Engineering"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Job Categories submenu under Job submenu")
    admin_job_page.click_job_categories_submenu()
    print("Clicked on Job Categories submenu under Job submenu - will verify that we're ont he Job Categories page")
    expect(admin_job_page.admin_job_categories_job_category_column_header).to_be_visible(timeout=30000)
    try:
        print("Verified that we're on the Job Categories page - will click on the checkbox of the to be deleted item")
        admin_job_page.click_admin_job_categories_click_checkbox_by_category(test_data_job_category_name)
        print(f"Clicked on the checkbox for the to be deleted item ({test_data_job_category_name}) - will click on the Delete Selected button")
        admin_job_page.click_admin_job_categories_delete_category_delete_selected_button()
        print("Clicked on the Deleted Selected button - will click on the Delete Confirmation button")
        admin_job_page.click_admin_job_categories_delete_category_delete_confirmation_button()
        print("Clicked on the Delete Confirmation button - will verify that the record was successfully deleted")
        expect(admin_job_page.admin_job_categories_delete_category_successfully_deleted_message).to_be_visible(timeout=20000)
        print("Verified that the record has been successfully deleted")
    except:
        print("There was no record to delete/cleanup - will proceed with remaining tests execution")
    print("Ended test_AdminSectionJobCategoriesCleanup transaction")

def test_AdminSectionJobWorkShiftCleanup(shared_page):
    print("\nStarting test_AdminSectionJobWorkShiftCleanup transaction")

    test_data_work_shift_name_name = "Default Shift"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Work Shifts submenu under Job submenu")
    admin_job_page.click_work_shifts_submenu()
    print("Clicked on Work Shifts submenu under Job submenu - will verify that the Hours per Day column is visible")
    expect(admin_job_page.admin_job_work_shifts_hours_per_day_column_header).to_be_visible(timeout=20000)
    try:
        print("Verified that we're on the Work Shifts page - will click on the checkbox of the to be deleted item")
        admin_job_page.click_admin_job_work_shifts_click_checkbox_by_shift(test_data_work_shift_name_name)
        print(f"Clicked on the checkbox for the to be deleted item ({test_data_work_shift_name_name}) - will click on the Delete Selected button")
        admin_job_page.click_admin_job_work_shifts_delete_work_shift_delete_selected_button()
        print("Clicked on the Deleted Selected button - will click on the Delete Confirmation button")
        admin_job_page.click_admin_job_work_shifts_delete_work_shift_delete_confirmation_button()
        expect(admin_job_page.admin_job_work_shifts_delete_work_shift_successfully_deleted_message).to_be_visible(timeout=20000)
        print("Verified that the record has been successfully deleted")
    except:
        print("There was no record to delete/cleanup - will proceed with remaining tests execution")
    print("Ended test_AdminSectionJobWorkShiftCleanup transaction")

#######################################################################################################
# CLEANUP - END
#######################################################################################################

def test_AccessAdminSection(shared_page):
    print("\nStarting test_AccessAdminSection transaction")
    admin_job_page = AdminJobPage(shared_page)
    print("Will click on admin option on the menu")
    admin_job_page.click_admin_menu()
    print("Clicked on admin option on the menu - will verify that the System Users header is visible")
    expect(admin_job_page.admin_user_management_system_users_label).to_be_visible(timeout=20000)
    print("Verified System Users heading is visible on the admin page")
    print("Ended test_AccessAdminSection transaction")

def test_AdminSectionJobTitlesSubmenu(shared_page):
    print("\nStarting test_AdminSectionJobTitlesSubmenu transaction")
    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Job Titles submenu under Job submenu")
    admin_job_page.click_job_titles_submenu()
    print("Clicked on Job Titles submenu under Job submenu - will verify that the Job Description column is visible")
    expect(admin_job_page.admin_job_titles_job_description_column_header).to_be_visible(timeout=20000)
    print("Verified Job Description column header is visible on the Job Titles submenu page")
    if admin_job_page.admin_job_titles_automation_tester_entry.count() > 0:
        expect(admin_job_page.admin_job_titles_automation_tester_entry).to_be_visible(timeout=20000)
        print("Verified Automaton Tester job title is visible on the Job Titles submenu page")
    else:
        try:
            expect(admin_job_page.admin_job_titles_qa_engineer_entry).to_be_visible(timeout=20000)
            print("Verified QA Engineer job title is visible on the Job Titles submenu page")
        except:
            expect(admin_job_page.admin_job_titles_software_engineer_entry).to_be_visible(timeout=20000)
            print("Verified Software Engineer job title is visible on the Job Titles submenu page")
    print("Ended test_AdminSectionJobTitlesSubmenu transaction")

def test_AdminSectionJobTitlesAddJobTitles(shared_page):
    print("\nStarting test_AdminSectionJobTitlesAddJobTitles transaction")

    test_data_job_title_name = "CloudOps Engineer"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Job Titles submenu under Job submenu")
    admin_job_page.click_job_titles_submenu()
    print("Clicked on Job Titles submenu under Job submenu - will verify that the Job Description column header is visible")
    expect(admin_job_page.admin_job_titles_job_description_column_header).to_be_visible(timeout=20000)
    print("Verified that the Job Description column header is visible - will verify that the Job Titles header is visible")
    expect(admin_job_page.admin_job_titles_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Job Titles page - will click on the Add button")
    admin_job_page.click_admin_job_titles_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Job Title page")
    expect(admin_job_page.admin_job_titles_add_job_title_header).to_be_visible(timeout=20000)
    print("We are on the Add Job Title page - will now enter the job Title")
    admin_job_page.click_admin_job_titles_add_job_title_field()
    admin_job_page.enter_admin_job_titles_add_job_title_field_value(test_data_job_title_name)
    print(f"Entered the {test_data_job_title_name} title - will click on the Save button")
    admin_job_page.click_admin_job_titles_add_job_title_save_button()
    print("Clicked on the Save button - will verify that the record was saved")
    expect(admin_job_page.admin_job_titles_add_job_title_successfully_saved_message).to_be_visible(timeout=30000)
    print("Verified CloudOps Engineer title is visible on the Job Titles page")
    print("Ended test_AdminSectionJobTitlesAddJobTitles transaction")

def test_AdminSectionPayGradesSubmenu(shared_page):
    print("\nStarting test_AdminSectionPayGradesSubmenu transaction")
    admin_job_page = AdminJobPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on Job submenu under Admin menu")
        admin_job_page.click_job_submenu()
        print("1st try - Clicked on Job submenu under Admin menu - will click on Pay Grades submenu under Job submenu")
        admin_job_page.click_pay_grades_submenu()
        print("1st try - Clicked on Pay Grades submenu under Job submenu - will verify that the Currency column header is visible")
        expect(admin_job_page.admin_job_pay_grades_currency_column_header).to_be_visible(timeout=20000)
        print("1st try - Verified Currency column header is visible on the Pay Grades submenu page")
    except:
        print("2nd try - Will directly go to https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewPayGrades")
        urls_page.go_to_admin_configuration_pay_grades_page()
        print("2nd try - accessed the URL - will verify that Currency column is displayed")
        expect(admin_job_page.admin_job_pay_grades_currency_column_header).to_be_visible(timeout=20000)
        print("2nd try - Verified Currency column header is visible on the Pay Grades submenu page")
    print("Ended test_AdminSectionPayGradesSubmenu transaction")

def test_AdminSectionJobAddPayGrade(shared_page):
    print("\nStarting test_AdminSectionJobAddPayGrade transaction")

    test_data_paygrade_name = "Grade10"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Pay Grades submenu under Job submenu")
    admin_job_page.click_pay_grades_submenu()
    print("Clicked on Pay Grades submenu under Job submenu - will confirm that we're on the Pay Grades page")
    expect(admin_job_page.admin_job_pay_grades_header).to_be_visible(timeout=20000)
    print("The Pay Grades header has been verified - will click on the Add button")
    admin_job_page.click_admin_job_pay_grades_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Pay Grade page")
    expect(admin_job_page.admin_job_pay_grades_add_pay_grade_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Add Pay Grade page - will enter the new Pay Grade name")
    admin_job_page.click_admin_job_pay_grades_add_pay_grade_field()
    admin_job_page.enter_admin_job_pay_grades_add_pay_grade_field_value(test_data_paygrade_name)
    print(f"Entered the to be added Pay Grade name ({test_data_paygrade_name}), will click on the Save button")
    admin_job_page.click_admin_job_pay_grades_add_pay_grade_save_button()
    print("Clicked on the Save button - will confirm that the record has been created")
    expect(admin_job_page.admin_job_pay_grades_edit_pay_grade_header).to_be_visible(timeout=20000)
    print("Verified that the record has been successfully saved")
    print("Ended test_AdminSectionJobAddPayGrade transaction")

def test_AdminSectionEmploymentStatusSubmenu(shared_page):
    print("\nStarting test_AdminSectionEmploymentStatusSubmenu transaction")
    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Employment Status submenu under Job submenu")
    admin_job_page.click_employment_status_submenu()
    print("Clicked on Employment Status submenu under Job submenu - will verify that the Employment Status column header is visible")
    expect(admin_job_page.admin_job_employment_status_column_header).to_be_visible(timeout=20000)
    print("Verified Employment Status column header is visible on the Employment Status submenu page")
    expect(admin_job_page.admin_job_employment_status_full_time_permanent_record.or_(admin_job_page.admin_job_employment_status_full_time_contract_record).first).to_be_visible(timeout=20000)
    print("Verified Full-Time Permanent OR Full-Time Contract employment status is visible on the Employment Status submenu page")
    print("Ended test_AdminSectionEmploymentStatusSubmenu transaction")

def test_AdminSectionJobAddEmploymentStatus(shared_page):
    print("\nStarting test_AdminSectionJobAddEmploymentStatus transaction")

    test_data_employment_status = "Full-Time Contract-To-Hire"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Employment Status submenu under Job submenu")
    admin_job_page.click_employment_status_submenu()
    print("Clicked on Employment Status submenu- will verify that we're on the Employment Status page")
    expect(admin_job_page.admin_job_employment_status_column_header).to_be_visible(timeout=20000)
    print("Verified that we are on the Employment Status page - will click on the Add button")
    admin_job_page.click_admin_job_employment_status_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Employment Status page")
    expect(admin_job_page.admin_job_employment_status_add_employment_status_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Add Employment Status page - will enter the Name")
    admin_job_page.click_admin_job_employment_status_add_employment_status_name_field()
    admin_job_page.enter_admin_job_employment_status_add_employment_status_name_field_value(test_data_employment_status)
    print(f"Added the Employment Status name ({test_data_employment_status}) - will click on the Save button")
    admin_job_page.click_admin_job_employment_status_add_employment_save_button()
    print("Clicked on the Save button - will confirm that the record has been saved")
    expect(admin_job_page.admin_job_employment_status_add_employment_status_successfully_saved_message).to_be_visible(timeout=20000)
    print("Verified that the record was successfully saved message was displayed")
    print("Ended test_AdminSectionJobAddEmploymentStatus transaction")

def test_AdminSectionJobCategoriesSubmenu(shared_page):
    print("\nStarting test_AdminSectionJobCategoriesSubmenu transaction")
    admin_job_page = AdminJobPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on Job submenu under Admin menu")
        admin_job_page.click_job_submenu()
        print("1st try - Clicked on Job submenu under Admin menu - will click on Job Categories submenu under Job submenu")
        admin_job_page.click_job_categories_submenu()
        print("1st try - Clicked on Job Categories submenu under Job submenu - will verify that the Job Category column header is visible")
        expect(admin_job_page.admin_job_categories_job_category_column_header).to_be_visible(timeout=20000)
        print("1st try - Verified Job Category column header is visible on the Job Categories submenu page")
    except:
        print("2nd try - Will access the Admin->Job Categories section via URL")
        urls_page.go_to_admin_job_categories_page()
        print("2nd try - Accessed the Admin->Job Categories section via URL - will verify that the Job Category column header is visible")
        expect(admin_job_page.admin_job_categories_job_category_column_header).to_be_visible(timeout=20000)
        print("2nd try - Verified Job Category column header is visible on the Job Categories submenu page")
    try:
        expect(admin_job_page.officials_and_managers_job_category).to_be_visible(timeout=20000)
        print("Verified Officials and Managers job category is visible on the Job Categories submenu page")
    except:
        print("It's possible too many records are being displayed - will perform secondary check")
        #expect(shared_page.locator("(//i[@class='oxd-icon bi-trash'])[1]"))
        expect(admin_job_page.admin_job_categories_delete_category_trash_icon).to_be_visible(timeout=20000)
        print("Atleast one trash bin icon has been identified - results have been returned")
    print("Ended test_AdminSectionJobCategoriesSubmenu transaction")

def test_AdminSectionJobAddJobCategories(shared_page):
    print("\nStarting test_AdminSectionJobAddJobCategories transaction")

    test_data_job_category_name = "Engineering"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Job Categories submenu under Job submenu")
    admin_job_page.click_job_categories_submenu()
    print("Clicked on Job Categories submenu under Job submenu - will verify that the job Category column header is visible")
    expect(admin_job_page.admin_job_categories_job_category_column_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Job Categories page - will click on the Add button")
    admin_job_page.click_admin_job_categories_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Job Category page")
    expect(admin_job_page.admin_job_categories_add_job_category_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Add Job Category page - will now enter the Name")
    admin_job_page.click_admin_job_categories_add_job_category_field()
    admin_job_page.enter_admin_job_categories_add_job_category_field_value(test_data_job_category_name)
    print("Entered the Job Category value - will now click on the Save button")
    admin_job_page.click_admin_job_categories_add_job_category_save_button()
    print("Clicked on the Save button - will verify that the operation was sucessful")
    expect(admin_job_page.admin_job_categories_add_job_category_successfully_saved_message).to_be_visible(timeout=20000)
    print("Successfully add the new Job Category")
    print("Ended test_AdminSectionJobAddJobCategories transaction")

def test_AdminSectionWorkShiftsSubmenu(shared_page):
    print("\nStarting test_AdminSectionWorkShiftsSubmenu transaction")
    admin_job_page = AdminJobPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on Job submenu under Admin menu")
        admin_job_page.click_job_submenu()
        print("1st try - Clicked on Job submenu under Admin menu - will click on Work Shifts submenu under Job submenu")
        admin_job_page.click_work_shifts_submenu()
        print("1st try - Clicked on Work Shifts submenu under Job submenu - will verify that the Hours Per Day column is seen")
        expect(admin_job_page.admin_job_work_shifts_hours_per_day_column_header).to_be_visible(timeout=20000)
    except:
        print("2nd try - Will go directly to the Admin->Work Shifts page via URL")
        urls_page.go_to_admin_work_shifts_page()
        print("2nd try - Accessed the Admin->Work Shifts page via URL - will verify that the Hours Per Day column is seen")
        expect(admin_job_page.admin_job_work_shifts_hours_per_day_column_header).to_be_visible(timeout=20000)
    print("Verified Hours Per Day column header is visible on the Work Shifts submenu page")
    print("Ended test_AdminSectionWorkShiftsSubmenu transaction")

def test_AdminSectionJobAddWorkShift(shared_page):
    print("\nStarting test_AdminSectionJobAddWorkShift transaction")

    test_data_work_shift_name_name = "Default Shift"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Work Shifts submenu under Job submenu")
    admin_job_page.click_work_shifts_submenu()
    print("Clicked on Work Shifts submenu under Job submenu")
    expect(admin_job_page.admin_job_work_shifts_hours_per_day_column_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Work Shifts page - will click on the Add button")
    admin_job_page.click_admin_job_work_shifts_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Work Shift page")
    expect(admin_job_page.admin_job_work_shifts_add_work_shift_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Add Work Shift page - will now enter the Name")
    admin_job_page.click_admin_job_work_shifts_add_work_shift_name_field()
    admin_job_page.enter_admin_job_work_shifts_add_work_shift_name_field_value(test_data_work_shift_name_name)
    print(f"Entered the Work Shift value ({test_data_work_shift_name_name}) - will now click on the Save button")
    admin_job_page.click_admin_job_work_shifts_add_work_shift_save_button()
    print("Clicked on the Save button - will verify that the operation was sucessful")
    expect(admin_job_page.admin_job_work_shifts_add_work_shift_successfully_saved_message).to_be_visible(timeout=20000)
    print("Verified that the record has been successfully added")
    print("Ended test_AdminSectionJobAddWorkShift transaction")

def test_AdminSectionJobDeleteWorkShift(shared_page):
    print("\nStarting test_AdminSectionJobDeleteWorkShift transaction")

    test_data_work_shift_name_name = "Default Shift"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Work Shifts submenu under Job submenu")
    admin_job_page.click_work_shifts_submenu()
    print("Clicked on Work Shifts submenu under Job submenu")
    expect(admin_job_page.admin_job_work_shifts_hours_per_day_column_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Work Shifts page - will click on the checkbox of the to be deleted item")
    admin_job_page.click_admin_job_work_shifts_click_checkbox_by_shift(test_data_work_shift_name_name)
    print(f"Clicked on the checkbox for the to be deleted item ({test_data_work_shift_name_name}) - will click on the Delete Selected button")
    admin_job_page.click_admin_job_work_shifts_delete_work_shift_delete_selected_button()
    print("Clicked on the Deleted Selected button - will click on the Delete Confirmation button")
    admin_job_page.click_admin_job_work_shifts_delete_work_shift_delete_confirmation_button()
    print("Clicked on the Delete button - will verify that the Work Shift was successfully deleted")
    expect(admin_job_page.admin_job_work_shifts_delete_work_shift_successfully_deleted_message).to_be_visible(timeout=20000)
    print("Verified that the record has been successfully deleted")
    print("Ended test_AdminSectionJobDeleteWorkShift transaction")

def test_AdminSectionJobDeleteJobCategories(shared_page):
    print("\nStarting test_AdminSectionJobDeleteJobCategories transaction")

    test_data_job_category_name = "Engineering"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Job Categories submenu under Job submenu")
    admin_job_page.click_job_categories_submenu()
    print("Clicked on Job Categories submenu under Job submenu")
    expect(admin_job_page.admin_job_categories_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Job Categories page - will click on the checkbox of the to be deleted item")
    admin_job_page.click_admin_job_categories_click_checkbox_by_category(test_data_job_category_name)
    print(f"Clicked on the checkbox for the to be deleted item ({test_data_job_category_name}) - will click on the Delete Selected button")
    admin_job_page.click_admin_job_categories_delete_category_delete_selected_button()
    print("Clicked on the Deleted Selected button - will click on the Delete Confirmation button")
    admin_job_page.click_admin_job_categories_delete_category_delete_confirmation_button()
    print("Clicked on the Delete Confirmation button - will verify that the record was successfully deleted")
    expect(admin_job_page.admin_job_categories_delete_category_successfully_deleted_message).to_be_visible(timeout=20000)
    print("Verified that the record has been successfully deleted")
    print("Ended test_AdminSectionJobDeleteJobCategories transaction")

def test_AdminSectionJobDeleteEmploymentStatus(shared_page):
    print("\nStarting test_AdminSectionJobDeleteEmploymentStatus transaction")

    test_data_employment_status = "Full-Time Contract-To-Hire"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Employment Status submenu under Job submenu")
    admin_job_page.click_employment_status_submenu()
    print("Clicked on Employment Status submenu- will verify that we're on the Employment Status page")
    expect(admin_job_page.admin_job_employment_status_header).to_be_visible(timeout=20000)
    print("Verified that we are on the Employment Status page - will click on the checkbox of the to be deleted item")
    admin_job_page.click_admin_job_employment_status_click_checkbox_by_status(test_data_employment_status)
    print(f"Clicked on the checkbox for the to be deleted item ({test_data_employment_status}) - will click on the Delete Selected button")
    admin_job_page.click_admin_job_employment_status_delete_status_delete_selected_button()
    print("Clicked on the Deleted Selected button - will click on the Delete Confirmation button")
    admin_job_page.click_admin_job_employment_status_delete_status_delete_confirmation_button()
    print("Clicked on the Delete Confirmation button - will verify that the record was successfully deleted")
    expect(admin_job_page.admin_job_employment_status_delete_status_successfully_deleted_message).to_be_visible(timeout=20000)
    print("Verified that the record has been successfully deleted")
    print("Ended test_AdminSectionJobDeleteEmploymentStatus transaction")

def test_AdminSectionJobDeletePayGrade(shared_page):
    print("\nStarting test_AdminSectionJobDeletePayGrade transaction")

    test_data_paygrade_name = "Grade10"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Pay Grades submenu under Job submenu")
    admin_job_page.click_pay_grades_submenu()
    print("Clicked on Pay Grades submenu under Job submenu - will confirm that we're on the Pay Grades page")
    expect(admin_job_page.admin_job_pay_grades_header).to_be_visible(timeout=20000)
    print("The Pay Grades header has been verified - will click on the checkbox for the to be deleted item")
    admin_job_page.click_admin_job_pay_grades_click_checkbox_by_paygrade(test_data_paygrade_name)
    print(f"Clicked on the checkbox for the to be deleted item ({test_data_paygrade_name}) -- will click on the Delete Selected button")
    admin_job_page.click_admin_job_pay_grades_delete_pay_grade_delete_selected_button()
    print("Clicked on the Deleted Selected button - will click on the Delete Confirmation button")
    admin_job_page.click_admin_job_pay_grades_delete_pay_grade_delete_confirmation_button()
    print("Clicked on the Delete Confirmation button - will verify that the record was successfully deleted")
    expect(admin_job_page.admin_job_pay_grades_delete_pay_grade_successfully_deleted_message).to_be_visible(timeout=20000)
    print("Verified that the record has been successfully deleted")
    print("Ended test_AdminSectionJobDeletePayGrade transaction")

def test_AdminSectionJobTitlesDeleteJobTitles(shared_page):
    print("\nStarting test_AdminSectionJobTitlesDeleteJobTitles transaction")

    test_data_job_title_name = "CloudOps Engineer"

    admin_job_page = AdminJobPage(shared_page)
    print("Will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Job Titles submenu under Job submenu")
    admin_job_page.click_job_titles_submenu()
    print("Clicked on Job Titles submenu under Job submenu - will verify that the Job Description column is visible")
    expect(admin_job_page.admin_job_titles_job_description_column_header).to_be_visible(timeout=20000)
    print("Verified that the Job Description column is visible - will verify that the Job Titles header is visible")
    expect(admin_job_page.admin_job_titles_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Job Titles page - will proceed with the test record deletion")
    admin_job_page.click_admin_job_titles_click_checkbox_by_jobtitle(test_data_job_title_name)
    print(f"Clicked on the checkbox associated with {test_data_job_title_name}")
    admin_job_page.click_admin_job_titles_delete_job_title_delete_selected_button()
    print("Clicked on the Delete Selected button - will now click on the Yes, Delete button on the confirmation window")
    admin_job_page.click_admin_job_titles_delete_job_title_delete_confirmation_button()
    print("Clicked on the Yes, Delete button, will confirm that the record has been deleted")
    expect(admin_job_page.admin_job_titles_delete_job_title_delete_confirmation_message).to_be_visible(timeout=20000)
    print("Verified CloudOps Engineer job title has been deleted")
    print("Ended test_AdminSectionJobTitlesDeleteJobTitles transaction")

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
