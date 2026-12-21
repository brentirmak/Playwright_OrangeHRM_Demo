'''
(12/11) - 9 Tests

1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - AdminSectionUserManagementBulkCleanup
6 - AdminSectionJobTitlesBulkCleanup
7 - QualificationsSkillsBulkCleanup
8 - PIMPageEmployeeBulkCleanup
9 - Logout

Preconditions: None
'''
import time, re
from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.admin_user_management_page import AdminUserManagementPage
from pages.admin_qualifications_page import AdminQualificationsPage
from pages.admin_job_page import AdminJobPage
from pages.urls_page import URLsPage

from pages.pim_page import PIMPage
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

def test_AdminSectionUserManagementBulkCleanup(shared_page):
    print("\nStarting test_AdminSectionUserManagementBulkCleanup transaction")
    admin_user_management_page = AdminUserManagementPage(shared_page)
    print("Will click on admin option on the menu")
    admin_user_management_page.click_admin_menu()
    print("Clicked on admin option on the menu - will verify the System Users header")
    expect(admin_user_management_page.admin_default_user_management_system_users_label).to_be_visible(timeout=20000)
    print("Verified that the System Users header is visible - will capture the current user count")
    admin_user_management_page.user_records.wait_for(state="visible")
    user_count_text = admin_user_management_page.user_records.inner_text()
    match = re.search(r"\d+", user_count_text)
    if match:
        user_count = int(match.group())
    print("Current user Count:", user_count)
    if int(user_count) > 1:
        print("User count is greater than 1")
        while int(user_count) > 1:
            print("Will click on the checkbox to highlight all records")
            admin_user_management_page.click_admin_user_management_system_users_all_checkbox()
            print("Clicked on the checkbox to highlight all records - will click on the Delete Selected button")
            admin_user_management_page.click_admin_user_management_system_users_delete_selected_button()
            print("Clicked on the Delete Selected button - will click on Yes on the confirmation window")
            admin_user_management_page.click_admin_user_management_system_users_delete_confirmation_button()
            print("Clicked on Yes, Delete on the confirmation window - will verify that the deletion was successful")
            expect(admin_user_management_page.admin_user_management_system_users_delete_successful_message).to_be_visible(timeout=20000)
            admin_user_management_page.user_records.wait_for(state="visible")
            user_count_text = admin_user_management_page.user_records.inner_text()
            match = re.search(r"\d+", user_count_text)
            if match:
                user_count = int(match.group())
            print("Current user Count:", user_count)
    else:
        expect(admin_user_management_page.admin_user_management_system_users_one_record_found_header).to_be_visible(timeout=20000)
        print("Only 1 record found - there's nothing to cleanup")
    
    print("\nEnded test_AdminSectionUserManagementBulkCleanup transaction")

def test_AdminSectionJobTitlesBulkCleanup(shared_page):
    print("\nStarting test_AdminSectionJobTitlesBulkCleanup transaction")
    admin_job_page = AdminJobPage(shared_page)
    print("Will click on admin option on the menu")
    admin_job_page.click_admin_menu()
    print("Clicked on the admin option - will click on Job submenu under Admin menu")
    admin_job_page.click_job_submenu()
    print("Clicked on Job submenu under Admin menu - will click on Job Titles submenu under Job submenu")
    admin_job_page.click_job_titles_submenu()
    print("Clicked on Job Titles submenu under Job submenu - will verify that the Job Description column header is visible")
    expect(admin_job_page.admin_job_titles_job_description_column_header).to_be_visible(timeout=20000)
    print("Verified that the Job Description column header is visible - will verify that the Job Titles header is visible")
    expect(admin_job_page.admin_job_titles_header).to_be_visible(timeout=20000)
    try:
        print("Verified that we're on the Job Titles page - scanning for records to cleanup...")
        
        # Define the set of job titles to keep/preserve
        preserved_titles = {
            "Account Assistant", "Chief Executive Officer", "Chief Financial Officer", 
            "Chief Technical Officer", "Content Specialist", "Customer Success Manager", 
            "Database Administrator", "Finance Manager", "Financial Analyst", 
            "Head of Support", "HR Associate", "HR Manager", "IT Manager", 
            "Network Administrator", "Payroll Administrator", "Pre-Sales Coordinator", 
            "QA Engineer", "QA Lead", "Sales Representative", "Social Media Marketer", 
            "Software Architect", "Software Engineer", "Support Specialist", 
            "VP - Client Services", "VP - Sales & Marketing"
        }
        
        # Locate all job title cells in the table (adjust the selector if your page object has a specific locator for them)
        # OrangeHRM typically stores job titles in the second column of the table rows
        job_title_elements = admin_job_page.page.locator("div.oxd-table-body div.oxd-table-card div.oxd-table-cell:nth-child(2)")
        
        # Get all text contents currently displayed on the page
        current_titles = job_title_elements.all_inner_texts()
        
        # Filter out titles that are in our preserved list
        titles_to_delete = [title.strip() for title in current_titles if title.strip() and title.strip() not in preserved_titles]
        
        if titles_to_delete:
            print(f"Found {len(titles_to_delete)} unpreserved job title(s) to delete: {titles_to_delete}")
            
            # Select the checkboxes for each unpreserved job title using your existing page helper
            for title in titles_to_delete:
                admin_job_page.click_admin_job_titles_click_checkbox_by_jobtitle(title)
                print(f"Clicked on the checkbox associated with {title}")
                
            # Perform the bulk delete for all selected items
            admin_job_page.click_admin_job_titles_delete_job_title_delete_selected_button()
            print("Clicked on the Delete Selected button - will now click on the Yes, Delete button on the confirmation window")
            
            admin_job_page.click_admin_job_titles_delete_job_title_delete_confirmation_button()
            print("Clicked on the Yes, Delete button, will confirm that the records have been deleted")
            
            expect(admin_job_page.admin_job_titles_delete_job_title_delete_confirmation_message).to_be_visible(timeout=10000)
            print("Verified unpreserved job titles have been successfully deleted")
        else:
            print("No cleanup needed: All current job titles are in the preserved list.")

    except Exception as e:
        print(f"There was no record to delete/cleanup or an error occurred: {e} - will proceed with remaining tests execution")
    print("Ended test_AdminSectionJobTitlesBulkCleanup transaction")

def test_QualificationsSkillsBulkCleanup(shared_page):
    print("\nStarting test_QualificationsSkillsBulkCleanup transaction")
    admin_qualifications_page = AdminQualificationsPage(shared_page)
    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Skills submenu")
    admin_qualifications_page.click_skills_submenu()
    print("Clicked on Skills submenu - will verify that the Skills header is visible")
    expect(admin_qualifications_page.qualifications_skills_header).to_be_visible(timeout=20000)
    print("Verified that the Skills header was displayed - will proceed with scanning for records to cleanup")
    
    try:
        preserved_skills = {
            "Content Creation", "Copywriting", "G Suite", "Google Analytics", 
            "Java", "JavaScript", "JIRA", "Office Suite", "Perl", "Photoshop", 
            "PHP", "Python", "React Native", "Ruby", "Search Engine Optimization (SEO)", 
            "SQL", "Swift", "Trello", "UI/UX Design", "Wireframing"
        }
        
        skill_name_elements = shared_page.locator("div.oxd-table-body div.oxd-table-card div.oxd-table-cell:nth-child(2)")
        current_skills = skill_name_elements.all_inner_texts()
        skills_to_delete = [skill.strip() for skill in current_skills if skill.strip() and skill.strip() not in preserved_skills]
        
        if skills_to_delete:
            print(f"Found {len(skills_to_delete)} unpreserved skill(s) to delete: {skills_to_delete}")
            
            for skill in skills_to_delete:
                try:
                    print(f"Attempting to delete skill: {skill}")
                    # Find the specific row and click its trash icon safely
                    row = shared_page.locator("div.oxd-table-row").filter(has_text=skill)
                    row.locator("button i.bi-trash").click()
                    
                    # Confirm deletion on the modal popup window that appears
                    confirm_btn = shared_page.locator("button.oxd-button--label-danger", has_text="Yes, Delete")
                    confirm_btn.click()
                    
                    # Wait for the success toast message and for the modal overlay to fully detach/disappear
                    expect(admin_qualifications_page.qualifications_successfully_deleted_message).to_be_visible(timeout=10000)
                    shared_page.locator("div.oxd-dialog-container-default").wait_for(state="detached", timeout=10000)
                    
                    print(f"Successfully deleted skill: {skill}")
                except Exception as inner_e:
                    print(f"Could not delete skill '{skill}' due to error: {inner_e}")
        else:
            print("No cleanup needed: All current skills are in the preserved list.")
            
    except Exception as e:
        print(f"There was no record to delete/cleanup or an error occurred: {e} - OK to proceed")
    print("\nEnded test_QualificationsSkillsBulkCleanup transaction")

def test_PIMPageEmployeeBulkCleanup(shared_page):
    print("\nStarting test_PIMPageEmployeeBulkCleanup transaction")
    pim_page = PIMPage(shared_page)
    pim_page.click_pim_menu()
    print("Clicked PIM menu option")
    expect(pim_page.pim_employee_information_header).to_be_visible(timeout=25000)
    print("Verified Employee Information header - will capture the current user count")

    pim_page.pim_employee_list_user_records.wait_for(state="visible")
    user_count_text = pim_page.pim_employee_list_user_records.inner_text()
    match = re.search(r"\d+", user_count_text)
    if match:
        user_count = int(match.group())
    print("Current user Count:", user_count)

    if int(user_count) > 1:
        while int(user_count) > 1:
            print("Will click on the checkbox to highlight all records")
            pim_page.click_pim_employee_list_bulk_delete_checkbox()
            print("Clicked on the checkbox to highlight all records - will click on the Delete Selected button")
            pim_page.click_pim_employee_list_bulk_delete_delete_selected_button()
            print("Clicked on the Delete Selected button - will click on Yes on the confirmation window")
            pim_page.click_pim_employee_list_bulk_delete_delete_confirmation_button()
            print("Clicked on Yes, Delete on the confirmation window - will verify that the deletion was successful")
            expect(pim_page.pim_employee_list_bulk_delete_successfully_deleted_message).to_be_visible(timeout=20000)

            pim_page.pim_employee_list_user_records.wait_for(state="visible")
            user_count_text = pim_page.pim_employee_list_user_records.inner_text()
            match = re.search(r"\d+", user_count_text)
            if match:
                user_count = int(match.group())
            print("User Count:", user_count)
    else:
        expect(pim_page.pim_employee_list_one_record_found_header).to_be_visible(timeout=20000)
        print("Only 1 record found - there's nothing to cleanup")
    print("\nEnded test_PIMPageEmployeeBulkCleanup transaction")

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
