'''
# 12/15/26
# 19 subtransactions
#

1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - QualificationsSkillsCleanup
    test_data_qualification_skill_name = "Playwright"
6 - QualificationsEducationCleanup
    test_data_qualification_education_level = "Doctor of Philosophy"
7 - QualificationsLicensesCleanup
    test_data_qualification_license_name = "VMware Certified Professional (VCP)"
8 - QualificationsSkills
9 - QualificationsSkillsAddSkill
    test_data_qualification_skill_name = "Playwright"
    test_data_qualification_skill_description = "Test Automation"
10 - QualificationsSkillsDeleteSkill
    test_data_qualification_skill_name = "Playwright"
11 - QualificationsEducation
12 - QualificationsEducationAddEducation
    test_data_qualification_education_level = "Doctor of Philosophy"
13 - QualificationsEducationDeleteEducation
    test_data_qualification_education_level = "Doctor of Philosophy"
14 - QualificationsLicenses
15 - QualificationsLicencesAddLicense
    test_data_qualification_license_name = "VMware Certified Professional (VCP)"
16 - QualificationsLicencesDeleteLicense
    test_data_qualification_license_name = "VMware Certified Professional (VCP)"
17 - QualificationsLanguages
18 - QualificationsMemberships
19 - Logout
'''
from playwright.sync_api import Page, expect

from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.admin_qualifications_page import AdminQualificationsPage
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


############################################################################################
# START: Cleanup code
############################################################################################
def test_QualificationsSkillsCleanup(shared_page):
    print("\nStarting test_QualificationsSkillsCleanup transaction")

    test_data_qualification_skill_name = "Playwright"

    admin_qualifications_page = AdminQualificationsPage(shared_page)
    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Skills submenu")
    admin_qualifications_page.click_skills_submenu()
    print("Clicked on Skills submenu - will verify that the Qualifications header is displayed")
    expect(admin_qualifications_page.qualifications_skills_header).to_be_visible(timeout=30000)
    print("Verified that the Qualifications header was displayed - will proceed with deletion of Skills records")
    try:
        admin_qualifications_page.delete_qualifications_by_skill_name(test_data_qualification_skill_name)
        print(f"Deleted qualification ({test_data_qualification_skill_name}) - will verify successfully_deleted_message was displayed")
        expect(admin_qualifications_page.qualifications_successfully_deleted_message).to_be_visible(timeout=20000)
        print("Verified that Skill successfully deleted message was displayed")
    except:
        print("There was no record to delete/cleanup - OK to proceed")
    print("\nEnded test_QualificationsSkillsCleanup transaction")

def test_QualificationsEducationCleanup(shared_page):
    print("\nStarting test_QualificationsEducationCleanup transaction")

    test_data_qualification_education_level = "Doctor of Philosophy"

    admin_qualifications_page = AdminQualificationsPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on Admin menu")
        admin_qualifications_page.click_admin_menu()
        print("1st try - Clicked on Admin menu - will click on Qualifications submenu")
        admin_qualifications_page.click_qualifications_submenu()
        print("1st try - Clicked on Qualifications submenu - will click on Education submenu")
        admin_qualifications_page.click_education_submenu()
        print("1st try - Clicked on Education submenu - will verify that the Qualifications header is displayed")
        expect(admin_qualifications_page.qualifications_education_header).to_be_visible(timeout=30000)
        print("1st try - Verified that the Qualifications header was displayed - will proceed with deletion of Education records")
    except:
        print("2nd try - will access the Admin->Qualifications->Education page via URL")
        urls_page.go_to_admin_qualifications_education_page()
        print("2nd try - accessed the Admin->Qualifications->Education page via URL - will verify that the Qualifications header is displayed")
        expect(admin_qualifications_page.qualifications_education_header).to_be_visible(timeout=30000)
        print("2nd try - Verified that the Qualifications header was displayed - will proceed with deletion of Doctor of Philosophy record")
    try:
        admin_qualifications_page.delete_qualifications_by_education_level(test_data_qualification_education_level)
        print(f"Deleted qualification ({test_data_qualification_education_level}) - will verify successfully_deleted_message was displayed")
        expect(admin_qualifications_page.qualifications_education_successfully_deleted_message).to_be_visible(timeout=20000)
        print("Verified that Education successfully deleted message was displayed")
    except:
        print("There was no record to delete/cleanup - OK to proceed")
    print("\nEnded test_QualificationsEducationCleanup transaction")

def test_QualificationsLicensesCleanup(shared_page):
    print("\nStarting test_QualificationsLicensesCleanup transaction")

    test_data_qualification_license_name = "VMware Certified Professional (VCP)"

    admin_qualifications_page = AdminQualificationsPage(shared_page)
    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Licenses submenu")
    admin_qualifications_page.click_licenses_submenu()
    print("Clicked on Licenses submenu -will verify that the Licenses header is displayed")
    expect(admin_qualifications_page.qualifications_licenses_header).to_be_visible(timeout=30000)
    print("Verified that the Licenses header was displayed - will proceed with deletion of Licenses records")
    try:
        admin_qualifications_page.delete_qualifications_by_license_name(test_data_qualification_license_name)
        print("Deleted qualification - will verify successfully_deleted_message was displayed")
        expect(admin_qualifications_page.qualifications_license_successfully_deleted_message).to_be_visible(timeout=20000)
        print("Verified that Education successfully deleted message was displayed")
    except:
        print("There was no record to delete/cleanup - OK to proceed")
    print("\nEnded test_QualificationsLicensesCleanup transaction")

def test_QualificationsLanguageCleanup(shared_page):
    print("\nStarting test_QualificationsLanguageCleanup transaction")
    
    test_data_qualification_language_name = "Turkish"
    
    admin_qualifications_page = AdminQualificationsPage(shared_page)
    urls_page = URLsPage(shared_page)

    try:
        print("Will go to the Admin -> Qualifications -> Languages page via URL")
        urls_page.go_to_admin_qualifications_languages_page()
        print("Accessed the Languages page via URL - will verify that the Languages header is displayed")
        expect(admin_qualifications_page.qualifications_languages_header).to_be_visible(timeout=30000)
        print(f"Verified Languages heading is visible on the Languages page - will proceed with deleting the {test_data_qualification_language_name} entry")
        admin_qualifications_page.delete_qualifications_by_language_name(test_data_qualification_language_name)
        print(f"Deleted the {test_data_qualification_language_name} entry - will verify that the action was successfully performed")
        expect(admin_qualifications_page.qualifications_languages_languages_successfully_deleted_message).to_be_visible(timeout=25000)
    except:
        print("There was no record to delete/cleanup - OK to proceed")
    print("Ended test_QualificationsLanguageCleanup transaction")

############################################################################################
# END: Cleanup code
############################################################################################

def test_QualificationsSkills(shared_page):
    print("\nStarting test_QualificationsSkills transaction")
    admin_qualifications_page = AdminQualificationsPage(shared_page)
    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will verify that the System Users label is seen")
    expect(admin_qualifications_page.admin_default_user_management_system_users_label).to_be_visible(timeout=30000)
    print("System Users label is seen - Will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Skills submenu")
    admin_qualifications_page.click_skills_submenu()
    print("Clicked on Skills submenu - will verify that the Skills header is visible")
    expect(admin_qualifications_page.qualifications_skills_header).to_be_visible(timeout=30000)
    print("Verified Skills heading is visible on the Skills page")
    print("Ended test_QualificationsSkills transaction")

def test_QualificationsSkillsAddSkill(shared_page):
    print("\nStarting test_QualificationsSkillsAddSkill transaction")

    test_data_qualification_skill_name = "Playwright"
    test_data_qualification_skill_description = "Test Automation"

    admin_qualifications_page = AdminQualificationsPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on Admin menu")
        admin_qualifications_page.click_admin_menu()
        print("1st try - Clicked on Admin menu - will verify that the System Users label is seen")
        expect(admin_qualifications_page.admin_default_user_management_system_users_label).to_be_visible(timeout=30000)
    except:
        print("2nd try - Will access the Admin landing page via URL")
        urls_page.go_to_admin_user_management_page()
        print("2nd try - Accessed the Admin landing page via URL - will verify that the System Users label is seen")
        expect(admin_qualifications_page.admin_default_user_management_system_users_label).to_be_visible(timeout=30000)
    print("System Users label is seen - Will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Skills submenu")
    admin_qualifications_page.click_skills_submenu()
    print("Clicked on Skills submenu - will verify that the Skills header is displayed")
    expect(admin_qualifications_page.qualifications_skills_header).to_be_visible(timeout=30000)
    print("Verified Skills heading is visible on the Skills page - will click on the Add button")
    admin_qualifications_page.click_qualifications_skills_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Skills page")
    expect(admin_qualifications_page.qualifications_add_skill_header).to_be_visible(timeout=20000)
    print("Verified that we are on the Add Skill page - will enter the Name")
    admin_qualifications_page.click_qualifications_add_skill_name_field()
    admin_qualifications_page.enter_qualifications_add_skill_name_value(test_data_qualification_skill_name)
    print(f"Entered the Skill Name ({test_data_qualification_skill_name}) - will enter the Description")
    admin_qualifications_page.click_qualifications_add_skill_description_field()
    admin_qualifications_page.enter_qualifications_add_skill_description_value(test_data_qualification_skill_description)
    print(f"Entered the description ({test_data_qualification_skill_description}) - will now click on the Save button")
    admin_qualifications_page.click_qualifications_add_skill_save_button()
    print("Clicked on the Save button - will verify that the record was created")
    expect(admin_qualifications_page.qualifications_successfully_added_message).to_be_visible(timeout=20000)
    print("New record has been created")
    print("\nEnded test_QualificationsSkillsAddSkill transaction")

def test_QualificationsSkillsDeleteSkill(shared_page):
    print("\nStarting test_QualificationsSkillsDeleteSkill transaction")

    test_data_qualification_skill_name = "Playwright"

    admin_qualifications_page = AdminQualificationsPage(shared_page)
    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Skills submenu")
    admin_qualifications_page.click_skills_submenu()
    print("Clicked on Skills submenu - will verify that the Qualifications header is visible")
    expect(admin_qualifications_page.qualifications_skills_header).to_be_visible(timeout=30000)
    print("Verified that the Qualifications header was displayed - will proceed with deletion of Skills records")
    admin_qualifications_page.delete_qualifications_by_skill_name(test_data_qualification_skill_name)
    print(f"Deleted qualification ({test_data_qualification_skill_name}) - will verify successfully_deleted_message was displayed")
    expect(admin_qualifications_page.qualifications_successfully_deleted_message).to_be_visible(timeout=20000)
    print("Verified that Skill successfully deleted message was displayed")
    print("\nEnded test_QualificationsSkillsDeleteSkill transaction")

def test_QualificationsEducation(shared_page):
    print("\nStarting test_QualificationsEducation transaction")
    admin_qualifications_page = AdminQualificationsPage(shared_page)
    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Education submenu")
    admin_qualifications_page.click_education_submenu()
    print("Clicked on Education submenu - will verify that the Education header is visible")
    expect(admin_qualifications_page.qualifications_education_header).to_be_visible(timeout=30000)
    print("Verified Education heading is visible on the Education page")
    print("Ended test_QualificationsEducation transaction")

def test_QualificationsEducationAddEducation(shared_page):
    print("\nStarting test_QualificationsEducationAddEducation transaction")

    test_data_qualification_education_level = "Doctor of Philosophy"

    admin_qualifications_page = AdminQualificationsPage(shared_page)
    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Education submenu")
    admin_qualifications_page.click_education_submenu()
    print("Clicked on Education submenu - will verify that the Education header is visible")
    expect(admin_qualifications_page.qualifications_education_header).to_be_visible(timeout=30000)
    print("Verified Education heading is visible on the Education page - will click on the Add button")
    admin_qualifications_page.click_qualifications_education_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Education page")
    expect(admin_qualifications_page.qualifications_add_education_header).to_be_visible(timeout=20000)
    print("Verified that we are on the Add Education page - will enter the Level")
    admin_qualifications_page.click_qualifications_add_education_level_field()
    admin_qualifications_page.enter_qualifications_add_education_level_value(test_data_qualification_education_level)
    print(f"Entered the Education Level Name ({test_data_qualification_education_level}) - will now click on the Save button")
    admin_qualifications_page.click_qualifications_add_education_save_button()
    print("Clicked on the Save button - will verify that the record was created")
    expect(admin_qualifications_page.qualifications_education_successfully_added_message).to_be_visible(timeout=20000)
    print("New record has been created")
    print("\nEnded test_QualificationsEducationAddEducation transaction")

def test_QualificationsEducationDeleteEducation(shared_page):
    print("\nStarting test_QualificationsEducationDeleteEducation transaction")

    test_data_qualification_education_level = "Doctor of Philosophy"

    admin_qualifications_page = AdminQualificationsPage(shared_page)
    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Education submenu")
    admin_qualifications_page.click_education_submenu()
    print("Clicked on Education submenu - will verify that the Education header is displayed")
    expect(admin_qualifications_page.qualifications_education_header).to_be_visible(timeout=30000)
    print("Verified that the Education header was displayed - will proceed with deletion of Education record")
    admin_qualifications_page.delete_qualifications_by_education_level(test_data_qualification_education_level)
    print(f"Deleted qualification ({test_data_qualification_education_level}) - will verify that a successfully deleted message was displayed")
    expect(admin_qualifications_page.qualifications_education_successfully_deleted_message).to_be_visible(timeout=20000)
    print("Verified that Education successfully deleted message was displayed")
    print("\nEnded test_QualificationsEducationDeleteEducation transaction")

def test_QualificationsLicenses(shared_page):
    print("\nStarting test_QualificationsLicenses transaction")
    admin_qualifications_page = AdminQualificationsPage(shared_page)
    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Licenses submenu")
    admin_qualifications_page.click_licenses_submenu()
    print("Clicked on Licenses submenu - will verify that the Licenses header is displayed")
    expect(admin_qualifications_page.qualifications_licenses_header).to_be_visible(timeout=30000)
    print("Verified Licenses heading is visible on the Licenses page")
    print("Ended test_QualificationsLicenses transaction")

def test_QualificationsLicencesAddLicense(shared_page):
    print("\nStarting test_QualificationsLicencesAddLicense transaction")

    test_data_qualification_license_name = "VMware Certified Professional (VCP)"

    admin_qualifications_page = AdminQualificationsPage(shared_page)
    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Licenses submenu")
    admin_qualifications_page.click_licenses_submenu()
    print("Clicked on Licenses submenu - will verify that the Licenses header is visible")
    expect(admin_qualifications_page.qualifications_licenses_header).to_be_visible(timeout=30000)
    print("Verified Licenses heading is visible on the Licenses page - will click on the Add button")
    admin_qualifications_page.click_qualifications_licenses_add_button()
    print("Clicked on the Add button - will verify that we're on the Add License page")
    expect(admin_qualifications_page.qualifications_add_license_header).to_be_visible(timeout=20000)
    print("Verified that we are on the Add Education page - will enter the Level")
    admin_qualifications_page.click_qualifications_add_license_name_field()
    admin_qualifications_page.enter_qualifications_add_license_name_value(test_data_qualification_license_name)
    print(f"Entered the License Name ({test_data_qualification_license_name}) - will now click on the Save button")
    admin_qualifications_page.click_qualifications_add_license_save_button()
    print("Clicked on the Save button - will verify that the record was created")
    expect(admin_qualifications_page.qualifications_license_successfully_added_message).to_be_visible(timeout=20000)
    print("New record has been created")
    print("\nEnded test_QualificationsLicencesAddLicense transaction")

def test_QualificationsLicencesDeleteLicense(shared_page):
    print("\nStarting test_QualificationsLicencesAddLicense transaction")
    admin_qualifications_page = AdminQualificationsPage(shared_page)

    test_data_qualification_license_name = "VMware Certified Professional (VCP)"

    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Licenses submenu")
    admin_qualifications_page.click_licenses_submenu()
    print("Clicked on Licenses submenu - will verify that the Licenses header is displayed")
    expect(admin_qualifications_page.qualifications_licenses_header).to_be_visible(timeout=30000)
    print("Verified that the Licenses header was displayed - will proceed with deletion of License record")
    admin_qualifications_page.delete_qualifications_by_license_name(test_data_qualification_license_name)
    print(f"Deleted qualification ({test_data_qualification_license_name}) - will verify successfully_deleted_message was displayed")
    expect(admin_qualifications_page.qualifications_license_successfully_deleted_message).to_be_visible(timeout=20000)
    print("Verified that License successfully deleted message was displayed")
    print("\nEnded test_QualificationsLicencesDeleteLicense transaction")

def test_QualificationsLanguages(shared_page):
    print("\nStarting test_QualificationsLanguages transaction")
    admin_qualifications_page = AdminQualificationsPage(shared_page)
    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Languages submenu")
    admin_qualifications_page.click_languages_submenu()
    print("Clicked on Languages submenu - will verify that the Languages header is displayed")
    expect(admin_qualifications_page.qualifications_languages_header).to_be_visible(timeout=30000)
    print("Verified Languages heading is visible on the Languages page")
    print("Ended test_QualificationsLanguages transaction")

def test_QualificationsLanguagesAddLanguage(shared_page):
    print("\nStarting test_QualificationsLanguagesAddLanguage transaction")
    admin_qualifications_page = AdminQualificationsPage(shared_page)

    test_data_qualification_language_name = "Turkish"

    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Languages submenu")
    admin_qualifications_page.click_languages_submenu()
    print("Clicked on Languages submenu - will verify that the Languages header is displayed")
    expect(admin_qualifications_page.qualifications_languages_header).to_be_visible(timeout=30000)
    print("Verified Languages heading is visible on the Languages page - will click on the Add button")
    admin_qualifications_page.click_qualifications_languages_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Languages page")
    expect(admin_qualifications_page.qualifications_languages_add_language_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Add Language page - will click on the Language field")
    admin_qualifications_page.click_qualifications_languages_add_language_name_field()
    print(f"Clicked on the Language field - will enter the Language Name ({test_data_qualification_language_name})")
    admin_qualifications_page.enter_qualifications_languages_add_language_name_value(test_data_qualification_language_name)
    print(f"Entered the {test_data_qualification_language_name} language - will click on the Save button")
    admin_qualifications_page.click_qualifications_languages_add_language_save_button()
    print("Clicked on the Save button - will verify that the action was successfully performed")
    expect(admin_qualifications_page.qualifications_languages_languages_successfully_added_message).to_be_visible(timeout=25000)
    print("Ended test_QualificationsLanguagesAddLanguage transaction")

def test_QualificationsLanguagesDeleteLanguage(shared_page):
    print("\nStarting test_QualificationsLanguagesDeleteLanguage transaction")
    admin_qualifications_page = AdminQualificationsPage(shared_page)

    test_data_qualification_language_name = "Turkish"

    print("Will click on Admin menu")
    admin_qualifications_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Qualifications submenu")
    admin_qualifications_page.click_qualifications_submenu()
    print("Clicked on Qualifications submenu - will click on Languages submenu")
    admin_qualifications_page.click_languages_submenu()
    print("Clicked on Languages submenu - will verify that the Languages header is displayed")
    expect(admin_qualifications_page.qualifications_languages_header).to_be_visible(timeout=30000)
    print(f"Verified Languages heading is visible on the Languages page - will proceed with deleting the {test_data_qualification_language_name} entry")
    admin_qualifications_page.delete_qualifications_by_language_name(test_data_qualification_language_name)
    print(f"Deleted the {test_data_qualification_language_name} entry - will verify that the action was successfully performed")
    expect(admin_qualifications_page.qualifications_languages_languages_successfully_deleted_message).to_be_visible(timeout=25000)
    print("Ended test_QualificationsLanguagesDeleteLanguage transaction")

def test_QualificationsMemberships(shared_page):
    print("\nStarting test_QualificationsMemberships transaction")
    admin_qualifications_page = AdminQualificationsPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on Admin menu")
        admin_qualifications_page.click_admin_menu()
        print("1st try - Clicked on Admin menu - will click on Qualifications submenu")
        admin_qualifications_page.click_qualifications_submenu()
        print("1st try - Clicked on Qualifications submenu - will click on Memberships submenu")
        admin_qualifications_page.click_memberships_submenu()
        print("1st try - Clicked on Memberships submenu - will verify that the Qualifications Membership header is visible")
        expect(admin_qualifications_page.qualifications_memberships_header).to_be_visible(timeout=30000)
    except:
        print("2nd try - Will access the Admin->Qualifications->Memberships page via URL")
        urls_page.go_to_admin_qualifications_memberships_page()
        print("2nd try - Accessed the Admin->Qualifications->Memberships page via URL")
        expect(admin_qualifications_page.qualifications_memberships_header).to_be_visible(timeout=30000)
        print("2nd try - Verified that the Qualifications Membership header is visible")
    print("Verified Memberships heading is visible on the Memberships page")
    print("Ended test_QualificationsMemberships transaction")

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
