'''
# 12/16/26 - 44 transactions
1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - CheckSkillPrerequisite
    test_data_skill_name = "Content Creation"
    test_data_skill_description = "Marketing Skill"
6 - CheckQualificationsLicencesPrerequisite
    test_data_license_name = "Microsoft Certified Systems Engineer (MCSE)"
7 - MyInfoMembershipCleanup
8 - MyInfoEmergencyContactCleanup
9 - MyInfoDependentCleanup
10 - MyInfoImmigrationDocumentCleanup
11 - MyInfoQualifications WorkExperienceCleanup
12 - MyInfoQualifications SkillsCleanup
13 - MyInfoQualifications LanguageCleanup
14 - MyInfoQualifications LicenseCleanup
15 - AccessMyInfoSection
16 - MyInfoChangeProfilePicture
    test_data_profile_picture = "myinfo_profile_picture.jpg"
17 - MyInfoUpdatePersonalDetails
    test_data_first_name = "John"
    test_data_middle_name = "Mike"
    test_data_last_name = "Doe"
    test_data_employee_id = "55555"
    test_data_other_id = "ABCXYZ"
    test_data_drivers_license = "B12345678"
18 - AccessMyInfoContactDetailsSubmenu
19 - MyInfoUpdateContactDetails
    test_data_contact_details_street1 = "123 Street Ave"
    test_data_contact_details_street2 = "Apt 456"
    test_data_contact_details_city = "San Jose"
    test_data_contact_details_state = "CA"
    test_data_contact_details_zip = "95112"
    test_data_contact_details_email = "test@test.com"
20 - AccessMyInfoEmergencyContactsSubmenu
21 - MyInfoAddEmergencyContactsDetails
    test_data_emergency_contact_name = "John Smith"
    test_data_emergency_contact_relationship = "Cousin"
    test_data_emergency_contact_home_phone = "111-222-3333"
    test_data_emergency_contact_mobile_phone = "777-666-5555"
    test_data_emergency_contact_work_phone = "999-888-7777"
22 - MyInfoDeleteEmergencyContactsDetails
23 - AccessMyInfoDependentsSubmenu
24 - MyInfoAddDependent
    test_data_dependents_name = "Mehmet"
    test_data_dependents_birth_value1 = "11-11-1980"
    test_data_dependents_birth_value2 = "1980-11-11"
    test_data_dependents_birth_value3 = "1980-11-11"
25 - MyInfoDeleteDependent
26 - AccessMyInfoImmigrationSubmenu
27 - MyInfoAddImmigrationDocument
    test_data_immigration_number = "123456789"
    test_data_immigration_issued_date = "2026-01-01"
    test_data_immigration_expiry_date = "2030-06-06"
    test_data_immigration_status = "Pending"
    test_data_immigration_issued_by = "United States"
    test_data_immigration_eligible_review_date = "2028-06-06"
28 - MyInfoDeleteImmigrationDocument
    test_data_immigration_number = "123456789"
29 - AccessMyInfoJobSubmenu
30 - AccessMyInfoSalarySubmenu
31 - AccessMyInfoReportToSubmenu
32 - AccessMyInfoQualificationsSubmenu
33 - MyInfoAddQualificationsWorkExperience
    test_data_work_experience_company = "TigerFly"
    test_data_work_experience_job_title = "CEO"
34 - MyInfoAddQualificationsSkills
    test_data_qualifications_skill_name = "Content Creation"
    test_data_qualifications_years_of_experience = "5"
    test_data_qualifications_comments = "This is a test"
35 - MyInfoAddQualificationsLanguage
    test_data_language = "Spanish"
    test_data_fluency = "Writing"
    test_data_competency = "Mother Tongue"
36 - MyInfoAddQualificationsLicense
    test_data_license_type1 = "MCSE"
    test_data_license_type2 = "CCNA"
    test_data_license_number = "123456789"
    test_data_license_issued_date = "2024-01-01"
    test_data_license_expiry_date = "2030-12-12"
37 - MyInfoDeleteQualificationsLicense
    test_data_license_name1 = "Microsoft Certified Systems Engineer (MCSE)"
    test_data_license_name2 = "Cisco Certified Network Associate (CCNA)"
38 - MyInfoDeleteQualificationsLanguage
    test_data_language_name = "Spanish"
39 - MyInfoDeleteQualificationsSkills
    test_data_skill_name = "Content Creation"
40 - MyInfoDeleteQualificationsWorkExperience
    test_data_work_experience_company = "TigerFly"
41 - AccessMyInfoMembershipsSubmenu
42 - MyInfoAddMembership
    test_data_membership_name = "ACCA"
    test_data_subscription_paid_by = "Company"
    test_data_subscription_amount = "500"
43 - MyInfoDeleteMembership
    test_data_membership_name = "ACCA"
44 - Logout

#
# Prequisities:
# 1) Need to have Content Creation available as a skill
# 2) Localization needs to be in 'yyyy-dd-mm' format
# 3) Microsoft Certified Systems Engineer (MCSE) license needs to exist
'''
from playwright.sync_api import Page, expect
from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.myinfo_page import MyInfoPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.admin_qualifications_page import AdminQualificationsPage
from pages.logout_page import LogoutPage
from pages.urls_page import URLsPage
import time
import re
import pytest
from pathlib import Path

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

##################################################################################################################
# START PRECONDITION SETUP - Input Data Required
# 

def test_CheckQualificationsLanguagesPrequisite(shared_page):
    print("\nStarting test_CheckQualificationsLanguagesPrequisite transaction")
    admin_qualifications_page = AdminQualificationsPage(shared_page)
    urls_page = URLsPage(shared_page)

    test_data_qualification_language_name = "Spanish"

    print("Will access the Admin->Qualifications->Languages page via URL")
    urls_page.go_to_admin_qualifications_languages_page()
    print("Accessed the Admin->Qualifications->Languages page via URL - will verify that the Languages header is visible")
    expect(admin_qualifications_page.qualifications_languages_header).to_be_visible(timeout=30000)
    print("The Languages header is visible")
    try:
        print(f"Will check to see if the {test_data_qualification_language_name} language entry is present")
        expect(admin_qualifications_page.qualifications_languages_spanish_entry).to_be_visible(timeout=25000)
        print(f"The {test_data_qualification_language_name} language entry is present - will proceed with the rest of the test")
    except:
        print("The Spanish entry is NOT present - will proceed with the creation of it")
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
    print("Ended test_CheckQualificationsLanguagesPrequisite transaction")

def test_CheckSkillPrerequisite(shared_page):
    print("\nStarting test_CheckSkillPrerequisite transaction")

    test_data_skill_name = "Content Creation"
    test_data_skill_description = "Marketing Skill"

    admin_qualifications_page = AdminQualificationsPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("Going to https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveSkills")
        urls_page.go_to_admin_qualifications_add_skill_page()
        expect(admin_qualifications_page.qualifications_add_skill_header).to_be_visible(timeout=20000)
        print("Verified that we are on the Add Skill page - will enter the Name")
        admin_qualifications_page.click_qualifications_add_skill_name_field()
        admin_qualifications_page.enter_qualifications_add_skill_name_value(test_data_skill_name)
        print(f"Entered the Skill Name ({test_data_skill_name}) - will enter the Description")
        admin_qualifications_page.click_qualifications_add_skill_description_field()
        admin_qualifications_page.enter_qualifications_add_skill_description_value(test_data_skill_description)
        print(f"Entered the description ({test_data_skill_description}) - will now click on the Save button")
        admin_qualifications_page.click_qualifications_add_skill_save_button()
        print("Clicked on the Save button - will verify that the record was created")
        expect(admin_qualifications_page.qualifications_successfully_added_message).to_be_visible(timeout=20000)
        print("New record has been created")
    except:
        print(f"Unable to create the {test_data_skill_name} skill - it probably already exists. Proceeding...")
    print("\nEnded test_CheckSkillPrerequisite transaction")

def test_CheckQualificationsLicencesPrerequisite(shared_page):
    print("\nStarting test_CheckQualificationsLicencesPrerequisite transaction")

    test_data_license_name = "Microsoft Certified Systems Engineer (MCSE)"

    try:
        admin_qualifications_page = AdminQualificationsPage(shared_page)
        print("Will click on Admin menu")
        admin_qualifications_page.click_admin_menu()
        print("Clicked on Admin menu - will click on Qualifications submenu")
        admin_qualifications_page.click_qualifications_submenu()
        print("Clicked on Qualifications submenu - will click on Licenses submenu")
        admin_qualifications_page.click_licenses_submenu()
        print("Clicked on Licenses submenu - will verify that the Licenses header is displayed")
        expect(admin_qualifications_page.qualifications_licenses_header).to_be_visible(timeout=30000)
        print("Verified Licenses heading is visible on the Licenses page - will click on the Add button")
        admin_qualifications_page.click_qualifications_licenses_add_button()
        print("Clicked on the Add button - will verify that we're on the Add License page")
        expect(admin_qualifications_page.qualifications_add_license_header).to_be_visible(timeout=20000)
        print("Verified that we are on the Add Education page - will enter the Level")
        admin_qualifications_page.click_qualifications_add_license_name_field()
        admin_qualifications_page.enter_qualifications_add_license_name_value(test_data_license_name)
        print(f"Entered the License Name ({test_data_license_name}) - will now click on the Save button")
        admin_qualifications_page.click_qualifications_add_license_save_button()
        print("Clicked on the Save button - will verify that the record was created")
        expect(admin_qualifications_page.qualifications_license_successfully_added_message).to_be_visible(timeout=20000)
        print("New record has been created")
    except:
        print(f"Unable to create the {test_data_license_name} license - it probably already exists. Proceeding...")
    print("\nEnded test_CheckQualificationsLicencesPrerequisite transaction")

##################################################################################################################
# END PRECONDITION SETUP - Input Data Required
#

#######################################################################################################################
# START OF BULK CLEANUP
#

def test_MyInfoMembershipCleanup(shared_page):
    print("\nStarting test_MyInfoMembershipCleanup transaction")
    myinfo_page = MyInfoPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will access the My Info section/page")
        myinfo_page.click_myinfo_menu()
        print("1st try - Clicked on the My Info menu item - will verify that the Personal Details header was displayed")
        expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
        print("1st try - The Personal Details header was displayed")
    except:
        print("2nd try - Will access the My Info section/page via URL")
        urls_page.go_to_myinfo_page()
        print("2nd try - Accessed the My Info section/page via URL - will verify that the Personal Details header was displayed")
        expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
        print("2nd try - The Personal Details header was displayed")
    print("Will access the Memberships submenu under My Info section/page")
    myinfo_page.click_memberships_submenu()
    print("Clicked on the Memberships submenu item - will verify the Assigned Memberships header")
    expect(myinfo_page.memberships_assigned_memberships_header).to_be_visible(timeout=20000)
    print("Waiting for membership records to load...")
    try:
        expect(myinfo_page.memberships_trash_icons.first).to_be_visible(timeout=20000)
        count = myinfo_page.memberships_trash_icons.count()
        print("Membership Record count: ", count)
        try:
            print("Will click on the delete all checkbox to select all membership records")
            myinfo_page.click_memberships_records_delete_all_checkbox()
            print("Clicked on the checkbox to select all membership records - will click on the Delete Selected button")
            myinfo_page.click_memberships_delete_selected_button()
            print("Clicked on the Delete Selected button - will now click on the Yes, Delete button on the confirmation window")
            myinfo_page.click_memberships_confirm_delete_button()
            print("Clicked on the Yes, Delete button - will confirm that the confirmation toast message is displayed")
            expect(myinfo_page.memberships_successfully_deleted_message).to_be_visible(timeout=20000)
            print("Verified that all membership records have been deleted")
        except:
            print("There's a record - but it's not an membership record - it's probably an attachment")
    except:
        print("No membership record found to delete - ending test cleanly.")
    try:
        expect(myinfo_page.memberships_trash_icons.first).to_be_visible(timeout=20000)
        count = myinfo_page.memberships_trash_icons.count()
        print("Membership Attachment count: ", count)
        myinfo_page.click_memberships_attachments_delete_all_checkbox()
        print("Clicked on the checkbox to select all immigration attachments - will click on the Delete Selected button")
        myinfo_page.click_memberships_delete_selected_button()
        print("Clicked on the Delete Selected button - will now click on the Yes, Delete button on the confirmation window")
        myinfo_page.click_memberships_confirm_delete_button()
        print("Clicked on the Yes, Delete button - will confirm that the confirmation toast message is displayed")
        expect(myinfo_page.memberships_successfully_deleted_message).to_be_visible(timeout=20000)
    except:
        print("No membership attachments found to delete - ending test cleanly.")
    print("\nEnded test_MyInfoMembershipCleanup transaction")

def test_MyInfoEmergencyContactCleanup(shared_page):
    print("\nStarting test_MyInfoEmergencyContactCleanup transaction")
    myinfo_page = MyInfoPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("First try - Will access the My Info section/page")
        myinfo_page.click_myinfo_menu()
        print("First try - Clicked on the My Info menu item - will verify that the Personal Details header is visible")
        expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
        print("First try - Verified that the Personal Details header was displayed - will click on the Emergency Contacts link")
        myinfo_page.click_emergency_contacts_submenu()
        print("First try - Clicked on the Emergency Contacts link - will verify that the Assigned Emergency Contacts header is displayed")
        expect(myinfo_page.emergency_contacts_header).to_be_visible(timeout=20000)
    except:
        print("2nd try - will access the My Info->Personal Details page directly")
        urls_page.go_to_myinfo_page()
        expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
        print("2nd try - Verified that the Personal Details header was displayed - will click on the Emergency Contacts link")
        myinfo_page.click_emergency_contacts_submenu()
        print("2nd try - Clicked on the Emergency Contacts link - will verify that the Assigned Emergency Contacts header is displayed")
        expect(myinfo_page.emergency_contacts_header).to_be_visible(timeout=20000)
    try:
        print("Verified that the Assigned Emergency Contacts header is displayed - will verify that there's atleast 1 record found")
        expect(myinfo_page.emergency_contact_record_found).to_be_visible(timeout=20000)
        print("Atleast 1 Record found header was found - will proceed with deletion")
        print("Record count: ", myinfo_page.emergency_contact_trash_icons.count())
        while myinfo_page.emergency_contact_trash_icons.count() > 0:
            print("Will click on the first available trash icon")
            myinfo_page.click_emergency_contact_trash_icon()
            print("Clicked on the first available trash icon - will click on Yes, Delete on the confirmation modal")
            myinfo_page.click_emergency_contact_delete_button()
            expect(myinfo_page.emergency_contact_record_found).to_be_visible(timeout=20000)
            time.sleep(5)
            print("Verified that the Emergency Contact was successfully deleted")
    except:
        print("There was no record to delete - ending the test")
    print("\nEnded test_MyInfoEmergencyContactCleanup transaction")

def test_MyInfoDependentCleanup(shared_page):
    print("\nStarting test_MyInfoDependentCleanup transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Dependents submenu under My Info section/page")
    myinfo_page.click_dependents_submenu()
    print("Clicked on the Dependents submenu item - will verify that the Assigned Dependents header is displayed")
    expect(myinfo_page.dependents_assigned_dependents_header).to_be_visible(timeout=25000)
    print("Verified that the Assigned Dependents header is displayed - will verify that there is a record to delete")
    try:
        expect(myinfo_page.dependents_trash_icons.first).to_be_visible(timeout=20000)
        print("Verified that there's a record to delete")
    except:
        print("No records found or timeout waiting for dependents table.")
        return
    count = myinfo_page.dependents_trash_icons.count()
    print("Record count: ", count)
    while myinfo_page.dependents_trash_icons.count() > 0:
        print("Will click on the first available trash icon")
        myinfo_page.click_dependents_trash_icon()
        print("Clicked on the first available trash icon - will click on Yes, Delete on the confirmation modal")
        myinfo_page.click_dependents_delete_button()
        print("Clicked on the Delete button - will verify that the record was successfully deleted")
        expect(myinfo_page.successfully_deleted_message).to_be_visible(timeout=20000)
        time.sleep(5)
        print("Verified that the Dependent was successfully deleted")
    print("\nEnded test_MyInfoDependentCleanup transaction")

def test_MyInfoImmigrationDocumentCleanup(shared_page):
    print("\nStarting test_MyInfoImmigrationDocumentCleanup transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is displayed")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header is displayed - will access the Immigration submenu under My Info section/page")
    myinfo_page.click_immigration_submenu()
    print("Clicked on the Immigration submenu item - wuill verify that the Immigration records header is displayed")
    expect(myinfo_page.immigration_assigned_immigration_records_header).to_be_visible(timeout=25000)
    print("Immigration records header is displayed - will verfiy that there's a trash icon for deletion")
    try:
        expect(myinfo_page.immigration_documents_trash_icons.first).to_be_visible(timeout=20000)
        print("Verified that there's a trash icon - will capture the record count")
        count = myinfo_page.immigration_documents_trash_icons.count()
        print("Immigration Record count: ", count)
        try:
            print("Will click on the delete all checkbox to select all immigration records")
            myinfo_page.click_immigration_assigned_immigration_records_delete_all_checkbox()
            print("Clicked on the checkbox to select all immigration records - will click on the Delete Selected button")
            myinfo_page.click_immigration_delete_selected_button()
            print("Clicked on the Delete Selected button - will now click on the Yes, Delete button on the confirmation window")
            myinfo_page.click_immigration_confirm_delete_button()
            print("Clicked on the Yes, Delete button - will confirm that the confirmation toast message is displayed")
            expect(myinfo_page.immigration_successfully_deleted_message).to_be_visible(timeout=20000)
            print("Verified that all immigration records have been deleted")
        except:
            print("There's a record - but it's not an immigration record - it's probably an attachment")
    except:
        print("No immigration records found to delete - ending test cleanly.")
    try:
        expect(myinfo_page.immigration_documents_trash_icons.first).to_be_visible(timeout=20000)
        print("Verified that there's a trash icon - will capture the record count")
        count = myinfo_page.immigration_documents_trash_icons.count()
        print("Immigration Attachment count: ", count)
        myinfo_page.click_immigration_attachments_delete_all_checkbox()
        print("Clicked on the checkbox to select all immigration attachments - will click on the Delete Selected button")
        myinfo_page.click_immigration_delete_selected_button()
        print("Clicked on the Delete Selected button - will now click on the Yes, Delete button on the confirmation window")
        myinfo_page.click_immigration_confirm_delete_button()
        print("Clicked on the Yes, Delete button - will confirm that the confirmation toast message is displayed")
        expect(myinfo_page.immigration_successfully_deleted_message).to_be_visible(timeout=20000)
    except:
        print("No immigration attachments found to delete - ending test cleanly.")

    ##############################################################################################
    # Single record deletion
    ##############################################################################################
    #try:
    #    print("Verified that the Assigned Immigration Records header was displayed - will now delete the record that was previously created")
    #    myinfo_page.delete_immigration_records_by_id("123456789")
    #    print("Verified that the Immigration document was successfully deleted")
    #except:
    #    print("There was no record to delete - ending the test")
    ##############################################################################################
    print("\nEnded test_MyInfoImmigrationDocumentCleanup transaction")

###################################################################################
# Qualifications Work Experience Cleanup - one record at a time
#
#def test_MyInfoQualifications_WorkExperienceCleanup(shared_page):
#    print("\nStarting test_MyInfoQualifications_WorkExperienceCleanup transaction")
#    myinfo_page = MyInfoPage(shared_page)
#    print("Will access the My Info section/page")
#    myinfo_page.click_myinfo_menu()
#    print("Clicked on the My Info menu item")
#    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=10000)
#    print("Will access the Qualifications submenu under My Info section/page")
#    myinfo_page.click_qualifications_submenu()
#    print("Clicked on the Qualifications submenu item")
#    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=20000)
#    print("Waiting for work experience records to load...")
#    try:
#        work_experience_table = shared_page.locator(
#            "//h6[text()='Work Experience']"
#            "/ancestor::div[contains(@class,'orangehrm-action-header')]"
#            "/parent::div"
#            "/following-sibling::div[contains(@class,'orangehrm-container')][1]"
#        )
#        expect(work_experience_table).to_be_visible(timeout=10000)
#        shared_page.wait_for_load_state("networkidle")
#        delete_buttons = work_experience_table.locator("button:has(i.bi-trash)")
#        record_count = delete_buttons.count()
#        print(f"Found {record_count} Work Experience record(s)")
#
#        if record_count == 0:
#            raise AssertionError
#
#        while delete_buttons.count() > 0:
#            remaining_records = delete_buttons.count()
#            print(f"Deleting Work Experience record ({remaining_records} remaining)")
#            delete_buttons.first.click()
#            shared_page.get_by_role("button",name="Yes, Delete").click()
#            shared_page.wait_for_load_state("networkidle")
#            time.sleep(5)
#            print(f"Remaining Work Experience records: {delete_buttons.count()}")
#
#        print("Successfully deleted all Work Experience records")
#    except AssertionError:
#        print("No Work Experience records found to delete - ending test cleanly.")
#        return
#
#    print("\nEnded test_MyInfoQualifications_WorkExperienceCleanup transaction")

def test_MyInfoQualifications_WorkExperienceCleanup(shared_page):
    print("\nStarting test_MyInfoQualifications_WorkExperienceCleanup transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is visible")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header is visible - will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item - will verify that the Qualification header is visible")
    expect(myinfo_page.qualifications_header).to_be_visible(timeout=25000)
    print("Waiting for work experience records to load...")
    try:
        work_experience_table = shared_page.locator(
            "//h6[text()='Work Experience']"
            "/ancestor::div[contains(@class,'orangehrm-action-header')]"
            "/parent::div"
            "/following-sibling::div[contains(@class,'orangehrm-container')][1]"
        )
        print("Will verify that the work experience table is visible")
        expect(work_experience_table).to_be_visible(timeout=20000)
        print("Verified that the work experience table is visible - will count the number of trash bin icons")
        shared_page.wait_for_load_state("networkidle")
        delete_buttons = work_experience_table.locator("button:has(i.bi-trash)")
        record_count = delete_buttons.count()
        print(f"Found {record_count} Work Experience record(s)")
        if record_count == 0:
            raise AssertionError
        select_all_checkbox = work_experience_table.locator(".oxd-table-header input[type='checkbox']")
        select_all_checkbox.check(force=True)
        print("Selected all Work Experience records")
        myinfo_page.click_qualifications_work_experience_delete_selected_button()
        print("Clicked bulk delete button")
        shared_page.get_by_role("button",name="Yes, Delete").click()
        print("Clicked on the Yes, Delete button - will confirm deletion")
        expect(delete_buttons).to_have_count(0,timeout=10000)
        print("Successfully deleted all Work Experience records")
    except AssertionError:
        print("No Work Experience records found to delete - ending test cleanly.")
        return
    print("\nEnded test_MyInfoQualifications_WorkExperienceCleanup transaction")

def test_MyInfoQualifications_SkillsCleanup(shared_page):
    print("\nStarting test_MyInfoQualifications_SkillsCleanup transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is visible")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header is visible - will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item - will verify that the Qualifications header is visible")
    expect(myinfo_page.qualifications_header).to_be_visible(timeout=25000)
    print("Waiting for work experience records to load...")
    try:
        skills_table = shared_page.locator(
            "//h6[text()='Skills']"
            "/ancestor::div[contains(@class,'orangehrm-action-header')]"
            "/parent::div"
            "/following-sibling::div[contains(@class,'orangehrm-container')][1]"
        )
        print("Will verify that the skills table is visible")
        expect(skills_table).to_be_visible(timeout=10000)
        print("Verified that the skills table is visible - will count the number of trash bin icons")
        shared_page.wait_for_load_state("networkidle")
        delete_buttons = skills_table.locator("button:has(i.bi-trash)")
        record_count = delete_buttons.count()
        print(f"Found {record_count} Work Experience record(s)")
        if record_count == 0:
            raise AssertionError
        select_all_checkbox = skills_table.locator(".oxd-table-header input[type='checkbox']")
        select_all_checkbox.check(force=True)
        print("Selected all Skill records - will click on the Delete Selected button")
        myinfo_page.delete_qualifications_skill_delete_selected_button()
        print("Clicked bulk delete button - will click on the Yes, Delete button")
        shared_page.get_by_role("button",name="Yes, Delete").click()
        print("Clicked on the Yes, Delete button - will confirm deletion")
        expect(delete_buttons).to_have_count(0,timeout=10000)
        print("Successfully deleted all Skill records")
    except AssertionError:
        print("No Skills records found to delete - ending test cleanly.")
        return
    print("\nEnded test_MyInfoQualifications_SkillsCleanup transaction")

def test_MyInfoQualifications_LanguageCleanup(shared_page):
    print("\nStarting test_MyInfoQualifications_LanguageCleanup transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is visible")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header is visible - will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item - will verify that the Qualifications header is visible")
    expect(myinfo_page.qualifications_header).to_be_visible(timeout=25000)
    print("Waiting for work experience records to load...")
    try:
        skills_table = shared_page.locator(
            "//h6[text()='Languages']"
            "/ancestor::div[contains(@class,'orangehrm-action-header')]"
            "/parent::div"
            "/following-sibling::div[contains(@class,'orangehrm-container')][1]"
        )
        print("Will verify that the skills table is visible")
        expect(skills_table).to_be_visible(timeout=10000)
        print("Verified that the skills table is visible - will count the number of trash bin icons")
        shared_page.wait_for_load_state("networkidle")
        delete_buttons = skills_table.locator("button:has(i.bi-trash)")
        record_count = delete_buttons.count()
        print(f"Found {record_count} Language record(s)")
        if record_count == 0:
            raise AssertionError
        select_all_checkbox = skills_table.locator(".oxd-table-header input[type='checkbox']")
        select_all_checkbox.check(force=True)
        print("Selected all Language records")
        myinfo_page.click_qualifications_licenses_delete_selected_button()
        print("Clicked bulk delete button - will click on the Yes, Delete confirmation button")
        shared_page.get_by_role("button",name="Yes, Delete").click()
        print("Clicked on the Yes, Delete button - will confirm deletion")
        expect(delete_buttons).to_have_count(0,timeout=10000)
        print("Successfully deleted all Language records")
    except AssertionError:
        print("No Language records found to delete - ending test cleanly.")
        return
    print("\nEnded test_MyInfoQualifications_LanguageCleanup transaction")

def test_MyInfoQualifications_LicenseCleanup(shared_page):
    print("\nStarting test_MyInfoQualifications_LicenseCleanup transaction")
    
    myinfo_page = MyInfoPage(shared_page)
    urls_page = URLsPage(shared_page)
    
    try:
        print("1st try - Will access the My Info section/page")
        myinfo_page.click_myinfo_menu()
        print("1st try - Clicked on the My Info menu item - will verify that the Personal Details header is visible")
        expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
        print("1st try - Verified that the Personal Details header is visible - will access the Qualifications submenu under My Info section/page")
        myinfo_page.click_qualifications_submenu()
        print("1st try - Clicked on the Qualifications submenu item - will verify that the Qualifications header is visible")
        expect(myinfo_page.qualifications_header).to_be_visible(timeout=25000)
    except:
        print("2nd try - Will access the My Info -> Qualifications page via URL")
        urls_page.go_to_myinfo_qualifications_page()
        print("2nd try - Accessed the My Info -> Qualifications page via URL - will verify that the Qualifications header is visible")
        expect(myinfo_page.qualifications_header).to_be_visible(timeout=25000)
        print("2nd try - Verified that the Qualifications header is visible")
    print("Verified that the Qualifications header is visible - waiting for license records to load...")
    try:
        license_table = shared_page.locator(
            "//h6[text()='License']"
            "/ancestor::div[contains(@class,'orangehrm-action-header')]"
            "/parent::div"
            "/following-sibling::div[contains(@class,'orangehrm-container')][1]"
        )
        print("Will verify that the license table is visibale")
        expect(license_table).to_be_visible(timeout=10000)
        print("Confirmed that the license table is visible - will count the number of trash bin icons")
        shared_page.wait_for_load_state("networkidle")
        delete_buttons = license_table.locator("button:has(i.bi-trash)")
        record_count = delete_buttons.count()
        print(f"Found {record_count} License record(s)")
        if record_count == 0:
            raise AssertionError
        select_all_checkbox = license_table.locator(".oxd-table-header input[type='checkbox']")
        select_all_checkbox.check(force=True)
        print("Selected all License records - will click on the Delete Selected button")
        myinfo_page.click_qualifications_languages_delete_selected_button()
        print("Clicked bulk delete button - will click on the Yes, Delete confirmation button")
        shared_page.get_by_role("button",name="Yes, Delete").click()
        print("Clicked on the Yes, Delete button - will confirm deletion")
        expect(delete_buttons).to_have_count(0,timeout=10000)
        print("Successfully deleted all Language records")
    except AssertionError:
        print("No Language records found to delete - ending test cleanly.")
        return
    print("\nEnded test_MyInfoQualifications_LicenseCleanup transaction")

#######################################################################################################################
# END OF BULK CLEANUP
#

def test_AccessMyInfoSection(shared_page):
    print("\nStarting test_AccessMyInfoSection transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is displayed")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header was displayed - will verity that the Attachments header is displayed")
    expect(myinfo_page.personal_details_attachments_header).to_be_visible(timeout=25000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoSection transaction")

def test_MyInfoChangeProfilePicture(shared_page):
    print("\nStarting test_MyInfoChangeProfilePicture transaction")

    test_data_profile_picture = "myinfo_profile_picture.jpg"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is displayed")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header was displayed - will now click on the picture")
    myinfo_page.click_myinfo_picture()
    print("Clicked on the profile picture - will verify we're on the Change Profile Picture screen")
    expect(myinfo_page.myinfo_change_picture_header).to_be_visible(timeout=35000)
    print("Verified that we're on the Change Profile Picture screen - will now click on the picture to upload a new picture")
    image_path = Path(__file__).parent / "resources" / test_data_profile_picture
    print(f"Uploading profile picture from: {image_path}")
    myinfo_page.upload_profile_picture(str(image_path))
    print("Uploaded picture - will now click on the Save button")
    myinfo_page.click_myinfo_upload_picture_save_button()
    print("Clicked on the save button - will verify that the Successfully updated messaged is displayed")
    expect(myinfo_page.myinfo_upload_picture_successfully_update_message).to_be_visible(timeout=35000)
    print("\nEnded test_MyInfoChangeProfilePicture transaction")

def test_MyInfoUpdatePersonalDetails(shared_page):
    print("\nStarting test_MyInfoUpdatePersonalDetails transaction")

    test_data_first_name = "John"
    test_data_middle_name = "Mike"
    test_data_last_name = "Doe"
    test_data_employee_id = "55555"
    test_data_other_id = "ABCXYZ"
    test_data_drivers_license = "B12345678"

    myinfo_page = MyInfoPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will access the My Info section/page")
        myinfo_page.click_myinfo_menu()
        print("1st try - Clicked on the My Info menu item")
        expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    except:
        print("2nd try - Will access the My Info page via URL")
        urls_page.go_to_myinfo_page()
        expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
        print("2nd try - Accessed the My Info page via URL")
    print("Verified that the Personal Details header was displayed - will click on the First Name field")
    myinfo_page.click_personal_details_firstname_field()
    print("Clicked on the First Name field - will enter the new first name value")
    myinfo_page.enter_personal_details_firstname_value(test_data_first_name)
    print(f"Entered new value for first name ({test_data_first_name}) - will click on the Middle Name field")
    myinfo_page.click_personal_details_middlename_field()
    print("Clicked on the Middle Name field - will enter the new middle name value")
    myinfo_page.enter_personal_details_middlename_value(test_data_middle_name)
    print(f"Entered new value for middle name ({test_data_middle_name}) - will click on the Last Name field")
    myinfo_page.click_personal_details_lastname_field()
    print("Clicked on the Last name field - will enter the new last name value")
    myinfo_page.enter_personal_details_lastname_value(test_data_last_name)
    print(f"Entered new value for last name ({test_data_last_name}) - will click on employee id field")
    myinfo_page.click_personal_details_employeeid_field()
    print("Clicked on the employee id field - will enter the new employee id value")
    myinfo_page.enter_personal_details_employeeid_value(test_data_employee_id)
    print(f"Entered new value for employeeId ({test_data_employee_id}) - will click on the Other Id field")
    myinfo_page.click_personal_details_otherid_field()
    print("Clicked on the other id field - will enter the new other id value")
    myinfo_page.enter_personal_details_otherid_value(test_data_other_id)
    print(f"Entered new value for otherId ({test_data_other_id})- will click on the Driver's License Number field")
    myinfo_page.click_personal_details_drivers_license_field()
    print("Clicked on the Driver's License Number field - will enter the new drivers license value")
    myinfo_page.enter_personal_details_drivers_license_value(test_data_drivers_license)
    print(f"Entered new value for License Number ({test_data_drivers_license}) - will click on Save button")
    myinfo_page.click_personal_details_save_button()
    print("Clicked on the Save button - will verify that the record was successfully updated")
    expect(myinfo_page.successfully_updated_message).to_be_visible(timeout=35000)
    print("\nEnded test_MyInfoUpdatePersonalDetails transaction")

def test_AccessMyInfoContactDetailsSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoContactDetailsSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Contact Details submenu under My Info section/page")
    myinfo_page.click_contact_details_submenu()
    print("Clicked on the Contact Details submenu item")
    expect(myinfo_page.contact_details_header).to_be_visible(timeout=25000)
    print("Verified that the Contact Details header was displayed - will verify that the Attachments header is displayed")
    expect(myinfo_page.personal_details_attachments_header).to_be_visible(timeout=25000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoContactDetailsSubmenu transaction")

def test_MyInfoUpdateContactDetails(shared_page):
    print("\nStarting test_MyInfoUpdateContactDetails transaction")

    test_data_contact_details_street1 = "123 Street Ave"
    test_data_contact_details_street2 = "Apt 456"
    test_data_contact_details_city = "San Jose"
    test_data_contact_details_state = "CA"
    test_data_contact_details_zip = "95112"
    test_data_contact_details_email = "test@test.com"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is displayed")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header was displayed - will click on Contact Details link")
    myinfo_page.click_contact_details_submenu()
    print("Clicked on the Contact Details submenu item - will verify that the Contact Details header is displayed")
    expect(myinfo_page.contact_details_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Contact Details page - will click on the Street1 value")
    myinfo_page.click_contact_details_street1_field()
    print("Clicked on the Street1 field - will enter new Street1 value")
    myinfo_page.enter_contact_details_street1_value(test_data_contact_details_street1)
    print(f"Entered new value for Street1 ({test_data_contact_details_street1}) - will click on the Street2 value")
    myinfo_page.click_contact_details_street2_field()
    print("Clicked on the Street2 field - will enter new Street2 value")
    myinfo_page.enter_contact_details_street2_value(test_data_contact_details_street2)
    print(f"Entered the new Street2 value ({test_data_contact_details_street2}) - will click on the City field")
    myinfo_page.click_contact_details_city_field()
    print("Clicked on the City field - will enter new City value")
    myinfo_page.enter_contact_details_city_value(test_data_contact_details_city)
    print(f"Entered new value for City ({test_data_contact_details_city}) - will click on the State field")
    myinfo_page.click_contact_details_state_field()
    print("Clicked on the State field - will enter new State value")
    myinfo_page.enter_contact_details_state_value(test_data_contact_details_state)
    print(f"Entered new value for State ({test_data_contact_details_state}) - will click on the Zip field")
    myinfo_page.click_contact_details_zipcode_field()
    print("Clicked on the Zip field - will enter new Zip value")
    myinfo_page.enter_contact_details_zipcode_value(test_data_contact_details_zip)
    print(f"Entered the zip code value ({test_data_contact_details_zip}) - will click on the Email field")
    myinfo_page.click_contact_details_work_email_field()
    print("Clicked on the Email field - will enter new Email value")
    myinfo_page.enter_contact_details_work_email_value(test_data_contact_details_email)
    print(f"Entered work email ({test_data_contact_details_email}) - will click on the Save button")
    myinfo_page.click_contact_details_save_button()
    print("Clicked on the Save button - will verify successfully updated message")
    expect(myinfo_page.successfully_updated_message).to_be_visible(timeout=35000)
    print("Verified that the contact was successfully updated")
    print("\nEnded test_MyInfoUpdateContactDetails transaction")

def test_AccessMyInfoEmergencyContactsSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoEmergencyContactsSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Emergency Contacts submenu under My Info section/page")
    myinfo_page.click_emergency_contacts_submenu()
    print("Clicked on the Emergency Contacts submenu item")
    expect(myinfo_page.emergency_contacts_header).to_be_visible(timeout=25000)
    print("Verified that the Assigned Emergency Contacts header was displayed")
    expect(myinfo_page.personal_details_attachments_header).to_be_visible(timeout=25000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoEmergencyContactsSubmenu transaction")

def test_MyInfoAddEmergencyContactsDetails(shared_page):
    print("\nStarting test_MyInfoAddEmergencyContactsDetails transaction")

    test_data_emergency_contact_name = "John Smith"
    test_data_emergency_contact_relationship = "Cousin"
    test_data_emergency_contact_home_phone = "111-222-3333"
    test_data_emergency_contact_mobile_phone = "777-666-5555"
    test_data_emergency_contact_work_phone = "999-888-7777"

    myinfo_page = MyInfoPage(shared_page)
    urls_page = URLsPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is displayed")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    try:
        print("1st try - Verified that the Personal Details header was displayed - will click on the Emergency Contacts link")
        myinfo_page.click_emergency_contacts_submenu()
        print("1st try - Clicked on the Emergency Contacts link - will verify that the Assigned Emergency Contacts header is displayed")
        expect(myinfo_page.emergency_contacts_header).to_be_visible(timeout=35000)
    except:
        print("2nd try - wiil acces the Emergency Contact Details page via URL")
        urls_page.go_to_myinfo_page()
        print("2nd try - accessed the Emergency Contact Details page via URL - will verify that the Emergency Contacts header is visible")
        expect(myinfo_page.emergency_contacts_header).to_be_visible(timeout=35000)
        print("2nd try - Accessed the Emergency Contact Details page")
    print("Verified that the Assigned Emergency Contacts header is displayed - will add new Emergency contact")
    myinfo_page.click_emergency_contacts_add_button()
    print("Clicked on the Add button - will verify that the Save Emergency Contact header is displayed")
    expect(myinfo_page.save_emergency_contact_header).to_be_visible(timeout=35000)
    print("Verified that the Save Emergency Contact header was displayed - will click on Name field")
    myinfo_page.click_emergency_contact_name_field()
    print("Clicked on the Name field - will eneter emergency contact name")
    myinfo_page.enter_emergency_contact_name_value(test_data_emergency_contact_name)
    print(f"Entered emergency contact name value ({test_data_emergency_contact_name}) - will click on Relationship field")
    myinfo_page.click_emergency_contact_relationship_field()
    print("Clicked on the Relationship field - will enter the value")
    myinfo_page.enter_emergency_contact_relationship_value(test_data_emergency_contact_relationship)
    print(f"Entered emergency contact relationship value ({test_data_emergency_contact_relationship}) - will click on the Home Telephone field")
    myinfo_page.click_emergency_contact_home_phone_field()
    print("Clicked on the Home Telephone field - will enter the Home Phone value")
    myinfo_page.enter_emergency_contact_home_phone_value(test_data_emergency_contact_home_phone)
    print(f"Entered emergency contact home phone value ({test_data_emergency_contact_home_phone}) - will click on the Mobile Phone field")
    myinfo_page.click_emergency_contact_mobile_phone_field()
    print("Clicked on the Mobile Phone field - will enter Mobile Phone value")
    myinfo_page.enter_emergency_contact_mobile_phone_value(test_data_emergency_contact_mobile_phone)
    print(f"Entered emergency contact mobile phone value ({test_data_emergency_contact_mobile_phone}) - will click on Work Phone field")
    myinfo_page.click_emergency_contact_work_phone_field()
    print("Clicked on the Work Phone field - will enter the Work Phone value")
    myinfo_page.enter_emergency_contact_work_phone_value(test_data_emergency_contact_work_phone)
    print(f"Entered work telephone value ({test_data_emergency_contact_work_phone}) - will click on the Save button")
    myinfo_page.click_emergency_contact_save_button()
    print("Clicked on the Save button - will verify successfully updated message")
    expect(myinfo_page.emergency_contact_successfully_saved_message).to_be_visible(timeout=35000)
    print("\nEnded test_MyInfoAddEmergencyContactsDetails transaction")

def test_MyInfoDeleteEmergencyContactsDetails(shared_page):
    print("\nStarting test_MyInfoDeleteEmergencyContactsDetails transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is displayed")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header was displayed - will click on the Emergency Contacts link")
    myinfo_page.click_emergency_contacts_submenu()
    print("Clicked on the Emergency Contacts link - will verify that the Assigned Emergency Contacts header is displayed")
    expect(myinfo_page.emergency_contacts_header).to_be_visible(timeout=35000)
    print("Verified that the Assigned Emergency Contacts header is displayed - will verify that there's 1 record found")
    expect(myinfo_page.emergency_contact_record_found).to_be_visible(timeout=35000)
    print("1 Record found header was found - will click on the Trash icon")
    myinfo_page.click_emergency_contact_trash_icon()
    print("Clicked on the trash icon - will now click on the Yes, Delete button")
    myinfo_page.click_emergency_contact_delete_button()
    print("Clicked on the Delete button - will verify that the Emergency Contact was successfully deleted")
    expect(myinfo_page.emergency_contact_successfully_deleted_message).to_be_visible(timeout=35000)
    print("The Emergency Contact was successfully deleted")
    print("\nEnded test_MyInfoDeleteEmergencyContactsDetails transaction")

def test_AccessMyInfoDependentsSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoDependentsSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Dependents submenu under My Info section/page")
    myinfo_page.click_dependents_submenu()
    print("Clicked on the Dependents submenu item - will verify that the Assigned Dependent heading is displayed")
    expect(myinfo_page.dependents_assigned_dependents_header).to_be_visible(timeout=25000)
    print("Verified that the Assigned Dependents header was displayed - will verify that the Attachments header is displayed")
    expect(myinfo_page.personal_details_attachments_header).to_be_visible(timeout=25000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoDependentsSubmenu transaction")

def test_MyInfoAddDependent(shared_page):
    print("\nStarting test_MyInfoAddDependent transaction")

    test_data_dependents_name = "Mehmet"
    test_data_dependents_birth_value1 = "11-11-1980"
    test_data_dependents_birth_value2 = "1980-11-11"
    test_data_dependents_birth_value3 = "1980-11-11"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is visible")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header is visible - will click on the Dependents submenu")
    myinfo_page.click_dependents_submenu()
    print("Clicked on the Dependents submenu item - will verify that the Assigned Dependents header is visible")
    expect(myinfo_page.dependents_assigned_dependents_header).to_be_visible(timeout=25000)
    print("Verified that the Assigned Dependents header was displayed - will click on the Add button")
    myinfo_page.click_dependents_add_dependents_button()
    print("Clicked on the Add button - will verify that we're on the Add Dependent page")
    expect(myinfo_page.dependents_add_dependent_header).to_be_visible(timeout=25000)
    print("We are on the Add Dependent page - will click on the Name field")
    myinfo_page.click_dependents_name_field()
    print("Clicked on the name field - will enter the Name")
    myinfo_page.enter_dependents_name_value(test_data_dependents_name)
    print(f"Entered the dependents name ({test_data_dependents_name}) - will now click on the Relationship dropdown")
    myinfo_page.click_dependents_relationship_field()
    print("Clicked on the Relationship dropdown - will now click on the Child option")
    myinfo_page.click_dependents_relationship_child_option()
    print("Selected the Child option on the relationship dropdown - will now enter the Date of Birth")
    try:
        print("Trying 1st method - dd-mm-yyyy")
        myinfo_page.click_dependents_date_of_birth_field("dd-mm-yyyy")
        myinfo_page.enter_dependents_date_of_birth_value1(test_data_dependents_birth_value1)
        print(f"Entered date of birth using 1st method ({test_data_dependents_birth_value1}) - will now click on the Save button")
    except:
        try:
            print("Trying 2nd method - yyyy-dd-mm")
            myinfo_page.click_dependents_date_of_birth_field("yyyy-dd-mm")
            myinfo_page.enter_dependents_date_of_birth_value2(test_data_dependents_birth_value2)
            print(f"Entered date of birth using 2nd method ({test_data_dependents_birth_value2}) - will now click on the Save button")
        except:
            print("Trying 3rd method - yyyy-mm-dd")
            myinfo_page.click_dependents_date_of_birth_field("yyyy-mm-dd")
            myinfo_page.enter_dependents_date_of_birth_value3(test_data_dependents_birth_value3)
            print(f"Entered date of birth using 3rd method ({test_data_dependents_birth_value3}) - will now click on the Save button")
    myinfo_page.click_dependents_save_button()
    print("Clicked on the Save button")
    expect(myinfo_page.dependents_successfully_saved_message).to_be_visible(timeout=35000)
    print("Verified that the Dependent was successfully saved")
    print("\nEnded test_MyInfoAddDependent transaction")

def test_MyInfoDeleteDependent(shared_page):
    print("\nStarting test_MyInfoDeleteDependent transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Dependents submenu under My Info section/page")
    myinfo_page.click_dependents_submenu()
    print("Clicked on the Dependents submenu item - will verify that the Assigned Dependents header is visible")
    expect(myinfo_page.dependents_assigned_dependents_header).to_be_visible(timeout=35000)
    print("We're on the Assigned Dependents page - will click on the Trash icon")
    myinfo_page.click_dependents_trash_icon()
    print("Clicked on the trash icon for the to be deleted record - will click on the Delete button")
    myinfo_page.click_dependents_delete_button()
    print("Clicked on the Delete button - will confirm that the record has been deleted")
    expect(myinfo_page.successfully_deleted_message).to_be_visible(timeout=35000)
    print("Verified that the Dependent was successfully deleted")
    print("\nEnded test_MyInfoDeleteDependent transaction")

def test_AccessMyInfoImmigrationSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoImmigrationSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Immigration submenu under My Info section/page")
    myinfo_page.click_immigration_submenu()
    print("Clicked on the Immigration submenu item - will verify that the Assigned Immigration Records header is visible")
    expect(myinfo_page.immigration_assigned_immigration_records_header).to_be_visible(timeout=35000)
    print("Verified that the Assigned Immigration Records header was displayed - will verify that the Attachments header is visible")
    expect(myinfo_page.personal_details_attachments_header).to_be_visible(timeout=25000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoImmigrationSubmenu transaction")

def test_MyInfoAddImmigrationDocument(shared_page):
    print("\nStarting test_AccessMyInfoImmigrationSubmenu transaction")

    test_data_immigration_number = "123456789"
    test_data_immigration_issued_date = "2026-01-01"
    test_data_immigration_expiry_date = "2030-06-06"
    test_data_immigration_status = "Pending"
    test_data_immigration_issued_by = "United States"
    test_data_immigration_eligible_review_date = "2028-06-06"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Immigration submenu under My Info section/page")
    myinfo_page.click_immigration_submenu()
    print("Clicked on the Immigration submenu item - will verfiy that the Assigned Immigration Records header is visible")
    expect(myinfo_page.immigration_assigned_immigration_records_header).to_be_visible(timeout=35000)
    print("Verified that the Assigned Immigration Records header was displayed - will now Add a new Immigration Record")
    myinfo_page.click_immigration_add_record_button()
    print("Clicked on the Add button - will verify that the Add Immigration sceeen is displayed")
    expect(myinfo_page.add_immigration_header).to_be_visible(timeout=35000)
    print("Add Immigration page is displayed - will select Passport radion button")
    myinfo_page.click_immigration_document_type_passport_radio_button()
    print("Clicked on the Passport radio button - will click on the Number field")
    myinfo_page.click_immigration_number_field()
    print("Clicked on the Number field - will enter number")
    myinfo_page.enter_immigration_number_value(test_data_immigration_number)
    print(f"Entered the immigration number ({test_data_immigration_number}) - will now click on the Issued Date field")
    myinfo_page.click_immigration_issued_date_field()
    print("Clicked on the Issued Date field - will enter the Issued Date value")
    myinfo_page.enter_immigration_issued_date_value(test_data_immigration_issued_date)
    print(f"Entered the immigration issued date value ({test_data_immigration_issued_date}) - will click on the Expiry Date field")
    myinfo_page.click_immigration_expiry_date_field()
    print("Clicked on the Expiry Date field - will enter the Expiry Date value")
    myinfo_page.enter_immigration_expiry_date_value(test_data_immigration_expiry_date)
    print(f"Entered the Expiry Date value ({test_data_immigration_expiry_date}) - will click on the Eligible status value")
    myinfo_page.click_immigration_eligible_status_field()
    print("Clicked on the Eligible Status field - will enter the Eligible Status value")
    myinfo_page.enter_immigration_eligible_status_value(test_data_immigration_status)
    print(f"Entered the eligible status value ({test_data_immigration_status}) - will select the Issued By value")
    myinfo_page.click_immigration_issued_by_dropdown()
    print("Clicked on the Issued By drop down - will select the Issued By value")
    myinfo_page.select_immigration_issued_by_value(test_data_immigration_issued_by)
    print(f"Selected the Immigration Issued By value ({test_data_immigration_issued_by}) - will select the Eligible review date")
    myinfo_page.enter_immigration_eligible_review_date_value(test_data_immigration_eligible_review_date)
    print(f"Entered the eligible review date value ({test_data_immigration_eligible_review_date}) - will click on Save button")
    myinfo_page.click_immigration_save_button()
    print("Clicked on the immigration save button - will verify Successful message")
    expect(myinfo_page.immigration_record_successfully_saved).to_be_visible(timeout=35000)
    print("Verified that the record successfully saved message was displayed")
    print("\nEnded test_AccessMyInfoImmigrationSubmenu transaction")

def test_MyInfoDeleteImmigrationDocument(shared_page):
    print("\nStarting test_MyInfoDeleteImmigrationDocument transaction")

    test_data_immigration_number = "123456789"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Immigration submenu under My Info section/page")
    myinfo_page.click_immigration_submenu()
    print("Clicked on the Immigration submenu item")
    expect(myinfo_page.immigration_assigned_immigration_records_header).to_be_visible(timeout=25000)
    print(f"Verified that the Assigned Immigration Records header was displayed - will now delete the record that was previously created ({test_data_immigration_number})")
    myinfo_page.delete_immigration_records_by_id(test_data_immigration_number)
    print(f"Verified that the Immigration document ({test_data_immigration_number}) was successfully deleted")
    print("\nEnded test_MyInfoDeleteImmigrationDocument transaction")

def test_AccessMyInfoJobSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoJobSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Job submenu under My Info section/page")
    myinfo_page.click_job_submenu()
    print("Clicked on the Job submenu item - will verify that the Job Details header is visible")
    expect(myinfo_page.myinfo_job_job_details_header).to_be_visible(timeout=35000)
    print("Verified that the Job Details header was displayed - will verify that the Attachments header is visible")
    expect(myinfo_page.personal_details_attachments_header).to_be_visible(timeout=25000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoJobSubmenu transaction")

def test_AccessMyInfoSalarySubmenu(shared_page):
    print("\nStarting test_AccessMyInfoSalarySubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will access the Salary submenu under My Info section/page")
        myinfo_page.click_salary_submenu()
        print("1st try - Clicked on the Salary submenu item")
        expect(myinfo_page.myinfo_salary_header).to_be_visible(timeout=35000)
    except:
        print("2nd try - Will access the Salary submenu via URL")
        urls_page.go_to_myinfo_salary_page()
        print("2nd try - Accessed the Salary submenu via URL")
        expect(myinfo_page.myinfo_salary_header).to_be_visible(timeout=35000)
    print("Verified that the Assigned Salary Components header was displayed - will verify Attachments header is visible")
    expect(myinfo_page.personal_details_attachments_header).to_be_visible(timeout=25000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoSalarySubmenu transaction")

def test_AccessMyInfoReportToSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoReportToSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Report-to submenu under My Info section/page")
    myinfo_page.click_report_to_submenu()
    print("Clicked on the Report-to submenu item - will verify that the Report to header is visible")
    expect(myinfo_page.myinfo_report_to_header).to_be_visible(timeout=35000)
    print("Verified that the Report to header was displayed - will verify that the Assigned Subordinates header is displayed")
    expect(myinfo_page.myinfo_report_to_assigned_subordinates_header).to_be_visible(timeout=35000)
    print("Verified that the Assigned Subordinates header was displayed - will verify that the Attachments header is displayed")
    expect(myinfo_page.personal_details_attachments_header).to_be_visible(timeout=25000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoReportToSubmenu transaction")

def test_AccessMyInfoQualificationsSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoQualificationsSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item - will verify that the Qualifications header is visible")
    expect(myinfo_page.qualifications_header).to_be_visible(timeout=35000)
    print("Verified that the Qualifications header was displayed - will verify that the Work Experience header is visible")
    expect(myinfo_page.qualifications_work_experience_header).to_be_visible(timeout=35000)
    print("Verified that the Work Experience header was displayed - will verify that the Education header is visible")
    expect(myinfo_page.myinfo_qualifications_education_header).to_be_visible(timeout=35000)
    print("Verified that the Education header was displayed - will verify that the Attachments header is visible")
    expect(myinfo_page.personal_details_attachments_header).to_be_visible(timeout=25000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoQualificationsSubmenu transaction")

def test_MyInfoAddQualificationsWorkExperience(shared_page):
    print("\nStarting test_MyInfoAddQualificationsWorkExperience transaction")

    test_data_work_experience_company = "TigerFly"
    test_data_work_experience_job_title = "CEO"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is visible")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=35000)
    print("Verified that the Personal Details header is visible - will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item - will verify that the Qualifications header is visible")
    expect(myinfo_page.qualifications_header).to_be_visible(timeout=35000)
    print("Verified that the Qualifications header is visible - will click on the Add button under Work Experience")
    myinfo_page.click_qualifications_work_experience_add_button()
    print("Clicked on the Add button - will verify that the Add Work Experience header is visible")
    expect(myinfo_page.qualifications_work_experience_add_work_experience_header).to_be_visible(timeout=35000)
    print("Verified that the Add Work Experience headr is visible - will click on the Company field")
    myinfo_page.click_qualifications_work_experience_company_field()
    print("Clicked on the Company field - will enter the Company value")
    myinfo_page.enter_qualifications_work_experience_company_value(test_data_work_experience_company)
    print(f"Entered the Company name ({test_data_work_experience_company}) - will now click on the Job Title")
    myinfo_page.click_qualifications_work_experience_job_title_field()
    print("Clicked on the Job Title field - will enter the Job Title value")
    myinfo_page.enter_qualifications_work_experience_job_title_value(test_data_work_experience_job_title)
    print(f"Entered the job title ({test_data_work_experience_job_title}) - will now click on the Save button")
    myinfo_page.click_qualifications_work_experience_save_button()
    print("Clicked on the Save button - will verify entry has been added")
    expect(myinfo_page.qualifications_work_experience_successfully_saved_message).to_be_visible(timeout=35000)
    print("Verified that the Work Experience successfully saved was displayed")
    print("\nEnded test_MyInfoAddQualificationsWorkExperience transaction")

''''
11/6 - Disabled as we're unable to delete Education entries

def test_MyInfoAddQualificationsEducation(shared_page):
    print("\nStarting test_MyInfoAddQualificationsEducation transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=20000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=20000)
    print("Will click on the Add button under Education")
    myinfo_page.click_qualifications_education_add_button()
    print("Clicked on the Add button for Education - will verify Add Education header")
    expect(myinfo_page.qualifications_add_education_header).to_be_visible(timeout=20000)
    print("Verified that the Add Education header was displayed - will select Level")
    myinfo_page.click_qualifications_add_education_level_dropdown()
    myinfo_page.select_qualifications_add_education_level_bachleor_degree_option()
    print("Bachleor degree level was selected - will enter Institute")
    myinfo_page.click_qualifications_add_education_institute_field()
    myinfo_page.enter_qualifications_add_education_institute_value()
    print("Entered the institute - will enter the major")
    myinfo_page.click_qualifications_add_education_major_field()
    myinfo_page.enter_qualifications_add_education_major_value()
    print("Entered the major - will enter the year")
    myinfo_page.click_qualifications_add_education_year_field()
    myinfo_page.enter_qualifications_add_education_year_value()
    print("Entered the year - will enter the GPA")
    myinfo_page.click_qualifications_add_education_gpa_field()
    myinfo_page.enter_qualifications_add_education_gpa_value()
    print("Entered the GPA - will enter the start date")
    myinfo_page.click_qualifications_add_education_start_date_field()
    myinfo_page.enter_qualifications_add_education_start_date_value()
    print("Entered the start date - will enter the end date")
    myinfo_page.click_qualifications_add_education_end_date_field()
    myinfo_page.enter_qualifications_add_education_end_date_value()
    print("Entered the end date - will click on the Add button")
    myinfo_page.click_qualifications_add_education_save_button()
    expect(myinfo_page.qualifications_education_successfully_saved_message).to_be_visible(timeout=20000)
    print("Verified that the Education successfully saved was displayed")
    print("\nEnded test_MyInfoAddQualificationsEducation transaction")
'''

def test_MyInfoAddQualificationsSkills(shared_page):
    print("\nStarting test_MyInfoAddQualificationsSkills transaction")

    test_data_qualifications_skill_name = "Content Creation"
    test_data_qualifications_years_of_experience = "5"
    test_data_qualifications_comments = "This is a test"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item - will verify that the Qualifications header is visible")
    expect(myinfo_page.qualifications_header).to_be_visible(timeout=35000)
    print("Verified that the Qualifications header is visible - will click on the Add button under Skills")
    myinfo_page.click_qualifications_skills_add_button()
    print("Clicked on the Add button for Skills - will verify Add Skill header")
    expect(myinfo_page.qualifications_add_skills_header).to_be_visible(timeout=35000)
    print("Verified that the Add Skills header was displayed - will click on the Skill dropdown")
    myinfo_page.click_qualifications_add_skill_skill_dropdown()
    print(f"Clicked on the Skill dropdown - will select the {test_data_qualifications_skill_name} option")
    myinfo_page.select_qualifications_add_skill_skill_dropdown_value(test_data_qualifications_skill_name)
    print(f"Selected the {test_data_qualifications_skill_name} option from the dropdown - will click on the Experience field")
    myinfo_page.click_qualifications_add_skill_years_of_experience_field()
    print("Clicked on the Experience field - will enter the years of experience")
    myinfo_page.enter_qualifications_add_skill_years_of_experience_value(test_data_qualifications_years_of_experience)
    print(f"Entered the years of experience value ({test_data_qualifications_years_of_experience}) - will click on the Comments field")
    myinfo_page.click_qualifications_add_skill_comments_field()
    print("Clicked on the Comments field - will enter the Comments value")
    myinfo_page.enter_qualifications_add_skill_comments_value(test_data_qualifications_comments)
    print(f"Entered comments ({test_data_qualifications_comments}) for the skill - will now click on the Save button")
    myinfo_page.click_qualifications_add_skill_save_button()
    print("Clicked on the Save button - will now verify that it was successfully added")
    expect(myinfo_page.qualifications_skill_successfully_saved_message).to_be_visible(timeout=35000)
    print("Verified that Skill successfully saved message was displayed")
    print("\nEnded test_MyInfoAddQualificationsSkills transaction")

def test_MyInfoAddQualificationsLanguage(shared_page):
    print("\nStarting test_MyInfoAddQualificationsLanguage transaction")

    test_data_language = "Spanish"
    test_data_fluency = "Writing"
    test_data_competency = "Mother Tongue"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is displayed")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header is displayed - will click on the Qualifications submenu")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item - will verify that the Qualifications header is displayed")
    expect(myinfo_page.qualifications_header).to_be_visible(timeout=35000)
    print("Verified that the Qualifications header is displayer - will click on the Add button under Languages")
    myinfo_page.click_qualifications_languages_add_button()
    print("Clicked on the Add button - will verify that the Add Languages header is displayed")
    expect(myinfo_page.qualifications_add_languages_header).to_be_visible(timeout=35000)
    print("Verified that the Add Languages header is displayed - will click on the Language dropdown")
    myinfo_page.click_qualifications_add_language_language_dropdown()
    print(f"Clicked on the Language dropdown - will select the {test_data_language} option")
    myinfo_page.select_qualifications_add_language_value(test_data_language)
    print(f"Selected the language ({test_data_language}) - will now click on the the Fluency dropdown")
    myinfo_page.click_qualifications_add_language_fluency_dropdown()
    print("Clicked on the Fluency dropdown - will select Writing option")
    myinfo_page.select_qualifications_add_language_fluency_value(test_data_fluency)
    print(f"Selected the language fluency ({test_data_fluency}) - will now click on the Competency dropdown")
    myinfo_page.click_qualifications_add_language_competency_dropdown()
    print(f"Clicked on the Competency dropdown - will select the {test_data_competency} option")
    myinfo_page.select_qualification_add_language_competency_value(test_data_competency)
    print(f"Selected the Competency ({test_data_competency}) - will now click on the Save button")
    myinfo_page.click_qualifications_add_language_save_button()
    print("Clicked on the Save button - will verify the language was successfully saved")
    expect(myinfo_page.qualifications_language_successfully_saved_message).to_be_visible(timeout=35000)
    print("Verified that the Language successfully saved message was displayed")
    print("\nEnded test_MyInfoAddQualificationsLanguage transaction")

def test_MyInfoAddQualificationsLicense(shared_page):
    print("\nStarting test_MyInfoAddQualificationsLicense transaction")

    test_data_license_type1 = "MCSE"
    test_data_license_type2 = "CCNA"
    test_data_license_number = "123456789"
    test_data_license_issued_date = "2024-01-01"
    test_data_license_expiry_date = "2030-12-12"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is visible")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header is visible - will click on the Qualifications submenu")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item - will verify that the Qualifications header is displayed")
    expect(myinfo_page.qualifications_header).to_be_visible(timeout=35000)
    print("Verified that the Qualifications header is visible - will click on the Add button under License")
    myinfo_page.click_qualifications_license_add_button()
    print("Clicked on the Add button - will verify that we're on the Add License page")
    expect(myinfo_page.qualifications_add_licenses_header).to_be_visible(timeout=35000)
    print("Clicked on the Add button for License - will enter License Type value")
    myinfo_page.click_qualifications_add_license_type_dropdown()
    try:
        print("1st try - will select license type")
        myinfo_page.select_qualifications_add_license_type(test_data_license_type1)
        print(f"1st try - selected {test_data_license_type1} as license type")
    except Exception as e:
        print(f"1st attempt failed: {e!r}")
        print("2nd try - will select alternative license type")
        myinfo_page.select_qualifications_add_license_type(test_data_license_type2)
        print(f"2nd try - Selected {test_data_license_type2} as license type")
    print("Selected the license type - will now click on the license number field")    
    myinfo_page.click_qualifications_add_license_license_number_field()
    print("Clicked on the license number field - will enter the license number value")
    myinfo_page.enter_qualifications_add_license_license_number_value(test_data_license_number)
    print(f"Entered the license number value ({test_data_license_number}) - will click on the Issued Date field")
    myinfo_page.click_qualifications_add_license_issued_date_field()
    print("Clicked on the Issued Date field - will enter the Issued Date value")
    myinfo_page.enter_qualifications_add_license_issued_date_value(test_data_license_issued_date)
    print(f"Entered the Issued Date ({test_data_license_issued_date}) - will now click on the Expiry Date field")
    myinfo_page.click_qualifications_add_license_expiry_date_field()
    print("Clicked on the Expiry Date field - will enter the Expiry Date value")
    myinfo_page.enter_qualifications_add_license_expiry_date_value(test_data_license_expiry_date)
    print("Entered the Expiry Date - will now click on the Save button")
    myinfo_page.click_qualifications_add_license_save_button()
    print("Clicked on the Save buttoni - will verify the license was successfully saved")
    expect(myinfo_page.qualifications_license_successfully_saved_message).to_be_visible(timeout=35000)
    print("Verified that the License successfully saved message was displayed")
    print("\nEnded test_MyInfoAddQualificationsLicense transaction")

def test_MyInfoDeleteQualificationsLicense(shared_page):
    print("\nStarting test_MyInfoDeleteQualificationsLicense transaction")

    test_data_license_name1 = "Microsoft Certified Systems Engineer (MCSE)"
    test_data_license_name2 = "Cisco Certified Network Associate (CCNA)"

    myinfo_page = MyInfoPage(shared_page)
    urls_page = URLsPage(shared_page)
    
    try:
        print("1st try - Will access the My Info section/page")
        myinfo_page.click_myinfo_menu()
        print("1st try - Clicked on the My Info menu item - will verify that the Personal Details header is displayed")
        expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
        print("1st try - Verified that the Personal Details header is displayed - will access the Qualifications submenu")
        myinfo_page.click_qualifications_submenu()
        print("1st try - Clicked on the Qualifications submenu item - will verify that the Qualifications header is displayed")
        expect(myinfo_page.qualifications_header).to_be_visible(timeout=25000)
    except:
        print("2nd try - Will directly access the My Info->Qualifications section/page via URL")
        urls_page.go_to_myinfo_qualifications_page()
        print("2nd try - Accessed the My Info->Qualifications page via URL - will verify that the Qualifications header is displayed")
        expect(myinfo_page.qualifications_header).to_be_visible(timeout=25000)

    print("Verified that the Qualifications header was displayed - will proceed with deletion of Licenses records")
    try:
        print(f"1st try - will attempt to delete {test_data_license_name1} entry")
        myinfo_page.delete_qualifications_by_license_name(test_data_license_name1)
        print(f"1st try - Deleted qualification ({test_data_license_name1}) - will verify successfully_deleted_message was displayed")
        expect(myinfo_page.successfully_deleted_message).to_be_visible(timeout=35000)
    except Exception as e:
        print(f"1st attempt failed: {e!r}")
        print(f"2nd try - will attempt to delete {test_data_license_name2} entry")
        myinfo_page.delete_qualifications_by_license_name(test_data_license_name2)
        print(f"2nd try - Deleted qualification ({test_data_license_name2}) - will verify successfully_deleted_message was displayed")
        expect(myinfo_page.successfully_deleted_message).to_be_visible(timeout=35000)
    print("Verified that license successfully deleted message was displayed")
    print("\nEnded test_MyInfoDeleteQualificationsLicense transaction")

def test_MyInfoDeleteQualificationsLanguage(shared_page):
    print("\nStarting test_MyInfoDeleteQualificationsLanguage transaction")

    test_data_language_name = "Spanish"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is visible")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header is displayed - will access the Qualifications submenu")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item - will verify that the Qualifications header is visible")
    expect(myinfo_page.qualifications_header).to_be_visible(timeout=25000)
    print("Verified that the Qualifications header was displayed - will proceed with deletion of Languages records")
    myinfo_page.delete_qualifications_by_language_name(test_data_language_name)
    print(f"Deleted qualification ({test_data_language_name}) - will verify successfully_deleted_message was displayed")
    expect(myinfo_page.qualifications_license_successfully_deleted_message).to_be_visible(timeout=35000)
    print("Verified that Skill successfully deleted message was displayed")
    print("\nEnded test_MyInfoDeleteQualificationsLanguage transaction")

def test_MyInfoDeleteQualificationsSkills(shared_page):
    print("\nStarting test_MyInfoDeleteQualificationsSkills transaction")

    test_data_skill_name = "Content Creation"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is displayed")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header is displayed - will access the Qualifications submenu")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item - will verify that the Qualifications header is visible")
    expect(myinfo_page.qualifications_header).to_be_visible(timeout=25000)
    print("Verified that the Qualifications header was displayed - will proceed with deletion of Skills records")
    myinfo_page.delete_qualifications_by_skill_name(test_data_skill_name)
    print(f"Deleted qualification ({test_data_skill_name}) - will verify successfully_deleted_message was displayed")
    expect(myinfo_page.successfully_deleted_message).to_be_visible(timeout=35000)
    print("Verified that Skill successfully deleted message was displayed")
    print("\nEnded test_MyInfoDeleteQualificationsSkills transaction")

def test_MyInfoDeleteQualificationsWorkExperience(shared_page):
    print("\nStarting test_MyInfoDeleteQualificationsWorkExperience transaction")

    test_data_work_experience_company = "TigerFly"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is displayed")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header is displayed - will access the Qualifications submenu")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item - will verify that the Qualifications header is displayed")
    expect(myinfo_page.qualifications_header).to_be_visible(timeout=25000)
    print("Verified that the Qualifications header is displayed - will proceed with the deletion of the company record")
    myinfo_page.delete_qualification_by_work_experience_company_name(test_data_work_experience_company)
    print(f"Deleted work experience ({test_data_work_experience_company}) - will verify that the deletion was successful message was displayed")
    print("\nEnded test_MyInfoDeleteQualificationsWorkExperience transaction")

def test_AccessMyInfoMembershipsSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoMembershipsSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Memberships submenu under My Info section/page")
    myinfo_page.click_memberships_submenu()
    print("Clicked on the Memberships submenu item")
    try:
        print("Verifying that the Assigned Memberships header was displayed")
        expect(myinfo_page.memberships_assigned_memberships_header).to_be_visible(timeout=35000)
        print("Verified that the Assigned Memberships header was displayed")
    except:
        print("2nd attempt - Verifying that the Assigned Memberships header was displayed")
        expect(myinfo_page.memberships_assigned_memberships_header).to_be_visible(timeout=35000)
        print("2nd attempt - Verified that the Assigned Memberships header was displayed")
    expect(myinfo_page.personal_details_attachments_header).to_be_visible(timeout=25000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoMembershipsSubmenu transaction")
    
def test_MyInfoAddMembership(shared_page):
    print("\nStarting test_MyInfoAddMembership transaction")

    test_data_membership_name = "ACCA"
    test_data_subscription_paid_by = "Company"
    test_data_subscription_amount = "500"

    myinfo_page = MyInfoPage(shared_page)
    urls_page = URLsPage(shared_page)

    try:
        print("1st try - Will access the My Info section/page")
        myinfo_page.click_myinfo_menu()
        print("1st try - Clicked on the My Info menu item - will verify that the Personal Details header is visible")
        expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
        print("1st try - Verified that the Personal Details header is visible - will access the Memberships submenu")
        myinfo_page.click_memberships_submenu()
        print("1st try - Clicked on the Memberships submenu item - will verify the Assigned Memberships header")
        expect(myinfo_page.memberships_assigned_memberships_header).to_be_visible(timeout=35000)
    except:
        print("2nd try - Will access the MyInfo->Memberships page via URL")
        urls_page.go_to_myinfo_memberships_page()
        print("2nd try - Accessed the MyInfo->Memberships page via URL - will verify the Assigned Memberships header")
        expect(myinfo_page.memberships_assigned_memberships_header).to_be_visible(timeout=35000)
    print("Assigned Memberships header was displayed - will click on the Add button")
    myinfo_page.click_memberships_add_membership_button()
    print("Clicked on the Add button - will verify that we're on the Add Membership page")
    expect(myinfo_page.memberships_add_membership_header).to_be_visible(timeout=35000)
    print("Verified that we're on the Add Membership page - will click on the Membership dropdown")
    myinfo_page.click_memberships_add_membership_dropdown()
    print("Clicked on the Membership dropdown - will select the membership value")
    myinfo_page.select_memberships_add_membership_dropdown_value(test_data_membership_name)
    print(f"Selected the membership ({test_data_membership_name}) - will click on the subscription paid by value dropdown")
    myinfo_page.click_memberships_add_membership_subscription_paid_by_dropdown()
    print(f"Clicked on the Subscription paid by value dropdown - will select the Company value")
    myinfo_page.select_memberships_add_membership_subscription_paid_by_dropdown_value(test_data_subscription_paid_by)
    print(f"Selected the subscription paid by value ({test_data_subscription_paid_by}) - will click on the subscription amount field")
    myinfo_page.click_memberships_add_membership_subscription_amount_field()
    print("Clicked on the Subscription amount field - will enter the Subscription amount")
    myinfo_page.enter_memberships_add_membership_subscription_amount_value(test_data_subscription_amount)
    print(f"Entered the subsciption amount ({test_data_subscription_amount}) - will click on the Currency dropdown")
    myinfo_page.click_memberships_add_membership_subscription_currency_dropdown()
    print("Clicked on the Curreny dropdown - will select the currency value")
    myinfo_page.select_memberships_add_membership_currency_dropdown_value("USD")
    print("Selected the USD value for the Currency - will now click on the Save button")
    myinfo_page.click_memberships_add_membership_save_button()
    print("Clicked on the Save button - will verify that the membership was successfully added")
    expect(myinfo_page.memberships_successfully_added_message).to_be_visible(timeout=35000)
    print("Verified that the Membership was successfully added")
    print("\nEnded test_MyInfoAddMembership transaction")

def test_MyInfoDeleteMembership(shared_page):
    print("\nStarting test_MyInfoDeleteMembership transaction")

    test_data_membership_name = "ACCA"

    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item - will verify that the Personal Details header is displayed")
    expect(myinfo_page.personal_details_personal_details_header).to_be_visible(timeout=25000)
    print("Verified that the Personal Details header was displayed - will access the Memberships")
    myinfo_page.click_memberships_submenu()
    print("Clicked on the Memberships submenu item - will verify the Assigned Memberships header")
    expect(myinfo_page.memberships_assigned_memberships_header).to_be_visible(timeout=35000)
    print("Assigned Memberships header was displayed - will proceed with deletion of Membership record")
    myinfo_page.delete_membership_by_name(test_data_membership_name)
    print(f"Deleted qualification ({test_data_membership_name}) - will verify successfully_deleted_message was displayed")
    expect(myinfo_page.successfully_deleted_message).to_be_visible(timeout=35000)
    print("Verified that Membership successfully deleted message was displayed")
    expect(myinfo_page.memberships_successfully_deleted_message).to_be_visible(timeout=35000)
    print("Verified that the Membership was successfully deleted")
    print("\nEnded test_MyInfoDeleteMembership transaction")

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
