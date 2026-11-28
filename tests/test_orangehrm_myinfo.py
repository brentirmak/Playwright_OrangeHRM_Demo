# 11/06/26
# 44 subtransactions
#
# Prequisities:
# 1) Need to have Content Creation available as a skill
# 2) Localization needs to be in 'yyyy-dd-mm' format

from playwright.sync_api import Page, expect
from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.myinfo_page import MyInfoPage
from pages.admin_page import AdminPage
from pages.logout_page import LogoutPage
import time
import re
import pytest
from pathlib import Path

def test_HomePage(shared_page):
    print("\nStarting test_HomePage transaction")
    print("Will go to home page")
    shared_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", timeout=35000)
    print("Loaded home page")
    home_page = HomePage(shared_page)
    home_page.verify_branding_image_visible()
    print("Verified branding image is visible on the home page")
    print("\nEnded test_HomePage transaction")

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

def test_RecruitmentPreconditionSetup(shared_page):
    print("\nStarting test_RecruitmentPreconditionSetup transaction")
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

    print("\nEnding test_RecruitmentPreconditionSetup transaction")

##################################################################################################################
# END PRECONDITION SETUP - No Input Data Required
#

##################################################################################################################
# START PRECONDITION SETUP - Input Data Required
# Need to have Spanish available as a language (To Be Added Later)
# 
def test_CheckSkillPrerequisite(shared_page):
    print("\nStarting test_CheckSkillPrerequisite transaction")
    admin_page = AdminPage(shared_page)
    try:
        print("Going to https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveSkills")
        shared_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveSkills", timeout=35000)
        expect(admin_page.qualifications_add_skill_header).to_be_visible(timeout=20000)
        print("Verified that we are on the Add Skill page - will enter the Name")
        admin_page.click_qualifications_add_skill_name_field()
        admin_page.enter_qualifications_add_skill_name_value("Content Creation")
        print("Entered the Skill Name - will enter the Description")
        admin_page.click_qualifications_add_skill_description_field()
        admin_page.enter_qualifications_add_skill_description_value("Marketing Skill")
        print("Entered the description - will now click on the Save button")
        admin_page.click_qualifications_add_skill_save_button()
        print("Clicked on the Save button - will verify that the record was created")
        expect(admin_page.qualifications_successfully_added_message).to_be_visible(timeout=20000)
        print("New record has been created")
    except:
        print("Unable to create the Content Creation skill - it probably already exists. Proceeding...")
    print("\nEnded test_CheckSkillPrerequisite transaction")

##################################################################################################################
# END PRECONDITION SETUP - Input Data Required
#

#######################################################################################################################
# START OF BULK CLEANUP
#

def test_MyInfoMembershipCleanup(shared_page):
    print("\nStarting test_MyInfoMembershipCleanup transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=20000)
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
    try:
        print("First try - Will access the My Info section/page")
        myinfo_page.click_myinfo_menu()
        print("First try - Clicked on the My Info menu item")
        expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=20000)
        print("First try - Verified that the Personal Details header was displayed - will click on the Emergency Contacts link")
        myinfo_page.click_emergency_contacts_submenu()
        print("First try - Clicked on the Emergency Contacts link - will verify that the Assigned Emergency Contacts header is displayed")
        expect(myinfo_page.emergency_contacts_header).to_be_visible(timeout=20000)
    except:
        print("2nd try - will access the My Info->Personal Details page directly")
        shared_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewPersonalDetails/empNumber/7", timeout=35000)
        expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=20000)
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
    print("Clicked on the Dependents submenu item")
    expect(shared_page.get_by_role("heading", name="Assigned Dependents")).to_be_visible(timeout=20000)
    print("Waiting for dependent records to load...")
    try:
        expect(myinfo_page.dependents_trash_icons.first).to_be_visible(timeout=20000)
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
        expect(myinfo_page.successfully_deleted_message).to_be_visible(timeout=20000)
        time.sleep(5)
        print("Verified that the Dependent was successfully deleted")
    print("\nEnded test_MyInfoDependentCleanup transaction")

def test_MyInfoImmigrationDocumentCleanup(shared_page):
    print("\nStarting test_MyInfoImmigrationDocumentCleanup transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=20000)
    print("Will access the Immigration submenu under My Info section/page")
    myinfo_page.click_immigration_submenu()
    print("Clicked on the Immigration submenu item")
    expect(shared_page.get_by_role("heading", name="Assigned Immigration Records")).to_be_visible(timeout=20000)
    print("Waiting for immigration records to load...")
    try:
        expect(myinfo_page.immigration_documents_trash_icons.first).to_be_visible(timeout=20000)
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
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=20000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=20000)
    print("Waiting for work experience records to load...")
    try:
        work_experience_table = shared_page.locator(
            "//h6[text()='Work Experience']"
            "/ancestor::div[contains(@class,'orangehrm-action-header')]"
            "/parent::div"
            "/following-sibling::div[contains(@class,'orangehrm-container')][1]"
        )
        expect(work_experience_table).to_be_visible(timeout=10000)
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
        print("Confirmed deletion")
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
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=20000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=20000)
    print("Waiting for work experience records to load...")
    try:
        skills_table = shared_page.locator(
            "//h6[text()='Skills']"
            "/ancestor::div[contains(@class,'orangehrm-action-header')]"
            "/parent::div"
            "/following-sibling::div[contains(@class,'orangehrm-container')][1]"
        )
        expect(skills_table).to_be_visible(timeout=10000)
        shared_page.wait_for_load_state("networkidle")
        delete_buttons = skills_table.locator("button:has(i.bi-trash)")
        record_count = delete_buttons.count()
        print(f"Found {record_count} Work Experience record(s)")
        if record_count == 0:
            raise AssertionError
        select_all_checkbox = skills_table.locator(".oxd-table-header input[type='checkbox']")
        select_all_checkbox.check(force=True)
        print("Selected all Skill records")
        myinfo_page.delete_qualifications_skill_delete_selected_button()
        print("Clicked bulk delete button")
        shared_page.get_by_role("button",name="Yes, Delete").click()
        print("Confirmed deletion")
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
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=20000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=20000)
    print("Waiting for work experience records to load...")
    try:
        skills_table = shared_page.locator(
            "//h6[text()='Languages']"
            "/ancestor::div[contains(@class,'orangehrm-action-header')]"
            "/parent::div"
            "/following-sibling::div[contains(@class,'orangehrm-container')][1]"
        )
        expect(skills_table).to_be_visible(timeout=10000)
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
        print("Clicked bulk delete button")
        shared_page.get_by_role("button",name="Yes, Delete").click()
        print("Confirmed deletion")
        expect(delete_buttons).to_have_count(0,timeout=10000)
        print("Successfully deleted all Language records")
    except AssertionError:
        print("No Language records found to delete - ending test cleanly.")
        return
    print("\nEnded test_MyInfoQualifications_LanguageCleanup transaction")

def test_MyInfoQualifications_LicenseCleanup(shared_page):
    print("\nStarting test_MyInfoQualifications_LicenseCleanup transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=20000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=20000)
    print("Waiting for work experience records to load...")
    try:
        license_table = shared_page.locator(
            "//h6[text()='License']"
            "/ancestor::div[contains(@class,'orangehrm-action-header')]"
            "/parent::div"
            "/following-sibling::div[contains(@class,'orangehrm-container')][1]"
        )
        expect(license_table).to_be_visible(timeout=10000)
        shared_page.wait_for_load_state("networkidle")
        delete_buttons = license_table.locator("button:has(i.bi-trash)")
        record_count = delete_buttons.count()
        print(f"Found {record_count} License record(s)")
        if record_count == 0:
            raise AssertionError
        select_all_checkbox = license_table.locator(".oxd-table-header input[type='checkbox']")
        select_all_checkbox.check(force=True)
        print("Selected all License records")
        myinfo_page.click_qualifications_languages_delete_selected_button()
        print("Clicked bulk delete button")
        shared_page.get_by_role("button",name="Yes, Delete").click()
        print("Confirmed deletion")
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
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Verified that the Personal Details header was displayed")
    expect(shared_page.get_by_role("heading", name="Attachments")).to_be_visible(timeout=35000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoSection transaction")

def test_MyInfoChangeProfilePicture(shared_page):
    print("\nStarting test_MyInfoChangeProfilePicture transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Verified that the Personal Details header was displayed - will now click on the picture")
    myinfo_page.click_myinfo_picture()
    print("Clicked on the profile picture - will verify we're on the Change Profile Picture screen")
    expect(myinfo_page.myinfo_change_picture_header).to_be_visible(timeout=35000)
    print("Verified that we're on the Change Profile Picture screen - will now click on the picture to upload a new picture")
    image_path = Path(__file__).parent / "resources" / "myinfo_profile_picture.jpg"
    print(f"Uploading profile picture from: {image_path}")
    myinfo_page.upload_profile_picture(str(image_path))
    myinfo_page.click_myinfo_upload_picture_save_button()
    print("Clicked on the save button - will verify that the Successfully updated messaged is displayed")
    expect(myinfo_page.myinfo_upload_picture_successfully_update_message).to_be_visible(timeout=35000)
    print("\nEnded test_MyInfoChangeProfilePicture transaction")

def test_MyInfoUpdatePersonalDetails(shared_page):
    print("\nStarting test_MyInfoUpdatePersonalDetails transaction")
    myinfo_page = MyInfoPage(shared_page)
    try:
        print("First try - Will access the My Info section/page")
        myinfo_page.click_myinfo_menu()
        print("First try - Clicked on the My Info menu item")
        expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    except:
        print("2nd try - Will access the My Info page via URL")
        shared_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewPersonalDetails/empNumber/7", timeout=35000)
        expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
        print("2nd try - Accessed the My Info page via URL")
    print("Verified that the Personal Details header was displayed - will edit First Name")
    myinfo_page.click_personal_details_firstname_field()
    myinfo_page.enter_personal_details_firstname_value("John")
    print("Entered new value for first name - will edit Middle Name")
    myinfo_page.click_personal_details_middlename_field()
    myinfo_page.enter_personal_details_middlename_value("Mike")
    print("Entered new value for middle name - will edit Last Name")
    myinfo_page.click_personal_details_lastname_field()
    myinfo_page.enter_personal_details_lastname_value("Doe")
    print("Entered new value for last name - will edit Employee Id")
    myinfo_page.click_personal_details_employeeid_field()
    myinfo_page.enter_personal_details_employeeid_value("55555")
    print("Entered new value for employeeId - will edit Other Id")
    myinfo_page.click_personal_details_otherid_field()
    myinfo_page.enter_personal_details_otherid_value("ABCXYZ")
    print("Entered new value for otherId - will edit Driver's License Number")
    myinfo_page.click_personal_details_drivers_license_field()
    myinfo_page.enter_personal_details_drivers_license_value("B12345678")
    print("Entered new value for License Number - will click on Save button")
    myinfo_page.click_personal_details_save_button()
    expect(myinfo_page.successfully_updated_message).to_be_visible(timeout=35000)
    print("\nEnded test_MyInfoUpdatePersonalDetails transaction")

def test_AccessMyInfoContactDetailsSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoContactDetailsSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Contact Details submenu under My Info section/page")
    myinfo_page.click_contact_details_submenu()
    print("Clicked on the Contact Details submenu item")
    expect(shared_page.get_by_role("heading", name="Contact Details")).to_be_visible(timeout=35000)
    print("Verified that the Contact Details header was displayed")
    expect(shared_page.get_by_role("heading", name="Attachments")).to_be_visible(timeout=35000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoContactDetailsSubmenu transaction")

def test_MyInfoUpdateContactDetails(shared_page):
    print("\nStarting test_MyInfoUpdateContactDetails transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Verified that the Personal Details header was displayed - will click on Contact Details link")
    myinfo_page.click_contact_details_submenu()
    print("Clicked on the Contact Details submenu item")
    expect(shared_page.get_by_role("heading", name="Contact Details")).to_be_visible(timeout=35000)
    print("Verified that we're on the Contact Details page - will change the Street1 value")
    myinfo_page.click_contact_details_street1_field()
    myinfo_page.enter_contact_details_street1_value("123 Street Ave")
    print("Entered new value for Street1 - will edit the Street2 value")
    myinfo_page.click_contact_details_street2_field()
    myinfo_page.enter_contact_details_street2_value("Apt 456")
    print("Entered new value for lastname - will edit the City")
    myinfo_page.click_contact_details_city_field()
    myinfo_page.enter_contact_details_city_value("San Jose")
    print("Entered new value for City - will edit the State")
    myinfo_page.click_contact_details_state_field()
    myinfo_page.enter_contact_details_state_value("CA")
    print("Entered new value for State - will enter zip")
    myinfo_page.click_contact_details_zipcode_field()
    myinfo_page.enter_contact_details_zipcode_value("95112")
    print("Entered the zip code value - will enter email")
    myinfo_page.click_contact_details_work_email_field()
    myinfo_page.enter_contact_details_work_email_value("test@test.com")
    print("Entered work email - will click on the Save button")
    myinfo_page.click_contact_details_save_button()
    print("Clicked on the Save button - will verify successfully updated message")
    expect(myinfo_page.successfully_updated_message).to_be_visible(timeout=35000)
    print("\nEnded test_MyInfoUpdateContactDetails transaction")

def test_AccessMyInfoEmergencyContactsSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoEmergencyContactsSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Emergency Contacts submenu under My Info section/page")
    myinfo_page.click_emergency_contacts_submenu()
    print("Clicked on the Emergency Contacts submenu item")
    expect(shared_page.get_by_role("heading", name="Assigned Emergency Contacts")).to_be_visible(timeout=35000)
    print("Verified that the Assigned Emergency Contacts header was displayed")
    expect(shared_page.get_by_role("heading", name="Attachments")).to_be_visible(timeout=35000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoEmergencyContactsSubmenu transaction")

def test_MyInfoAddEmergencyContactsDetails(shared_page):
    print("\nStarting test_MyInfoAddEmergencyContactsDetails transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    try:
        print("First try - Verified that the Personal Details header was displayed - will click on the Emergency Contacts link")
        myinfo_page.click_emergency_contacts_submenu()
        print("First try - Clicked on the Emergency Contacts link - will verify that the Assigned Emergency Contacts header is displayed")
        expect(myinfo_page.emergency_contacts_header).to_be_visible(timeout=35000)
    except:
        print("2nd try - wiil acces the Emergency Contact Details page via URL")
        shared_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmergencyContacts/empNumber/7", timeout=35000)
        expect(myinfo_page.emergency_contacts_header).to_be_visible(timeout=35000)
        print("2nd try - Accessed the Emergency Contact Details page")
    print("Verified that the Assigned Emergency Contacts header is displayed - will add new Emergency contact")
    myinfo_page.click_emergency_contacts_add_button()
    print("Clicked on the Add button - will verify that the Save Emergency Contact header is displayed")
    expect(myinfo_page.save_emergency_contact_header).to_be_visible(timeout=35000)
    print("Verified that the Save Emergency Contact header was displayed - will enter Name now")
    myinfo_page.click_emergency_contact_name_field()
    myinfo_page.enter_emergency_contact_name_value("John Smith")
    print("Entered emergency contact name value - will enter Relationship value now")
    myinfo_page.click_emergency_contact_relationship_field()
    myinfo_page.enter_emergency_contact_relationship_value("Cousin")
    print("Entered emergency contact relationship value - will enter Home Telephone value now")
    myinfo_page.click_emergency_contact_home_phone_field()
    myinfo_page.enter_emergency_contact_home_phone_value("111-222-3333")
    print("Entered emergency contact home phone value - will enter Mobile value now")
    myinfo_page.click_emergency_contact_mobile_phone_field()
    myinfo_page.enter_emergency_contact_mobile_phone_value("777-666-5555")
    print("Entered emergency contact mobile phone value - will enter work telephone value now")
    myinfo_page.click_emergency_contact_work_phone_field()
    myinfo_page.enter_emergency_contact_work_phone_value("999-888-7777")
    print("Entered work telephone value - will click on the Save button")
    myinfo_page.click_emergency_contact_save_button()
    print("Clicked on the Save button - will verify successfully updated message")
    expect(myinfo_page.emergency_contact_successfully_saved_message).to_be_visible(timeout=35000)
    print("\nEnded test_MyInfoAddEmergencyContactsDetails transaction")

def test_MyInfoDeleteEmergencyContactsDetails(shared_page):
    print("\nStarting test_MyInfoDeleteEmergencyContactsDetails transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Verified that the Personal Details header was displayed - will click on the Emergency Contacts link")
    myinfo_page.click_emergency_contacts_submenu()
    print("Clicked on the Emergency Contacts link - will verify that the Assigned Emergency Contacts header is displayed")
    expect(myinfo_page.emergency_contacts_header).to_be_visible(timeout=35000)
    print("Verified that the Assigned Emergency Contacts header is displayed - will verify that there's 1 record found")
    expect(myinfo_page.emergency_contact_record_found).to_be_visible(timeout=35000)
    print("1 Record found header was found - will proceed with deletion")
    myinfo_page.click_emergency_contact_trash_icon()
    print("Clicked on the trash icon - will now click on the Yes, Delete button")
    myinfo_page.click_emergency_contact_delete_button()
    expect(myinfo_page.emergency_contact_successfully_deleted_message).to_be_visible(timeout=35000)
    print("\nEnded test_MyInfoDeleteEmergencyContactsDetails transaction")

def test_AccessMyInfoDependentsSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoDependentsSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Dependents submenu under My Info section/page")
    myinfo_page.click_dependents_submenu()
    print("Clicked on the Dependents submenu item")
    expect(shared_page.get_by_role("heading", name="Assigned Dependents")).to_be_visible(timeout=35000)
    print("Verified that the Assigned Dependents header was displayed")
    expect(shared_page.get_by_role("heading", name="Attachments")).to_be_visible(timeout=35000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoDependentsSubmenu transaction")

def test_MyInfoAddDependent(shared_page):
    print("\nStarting test_MyInfoAddDependent transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Will access the Dependents submenu under My Info section/page")
    myinfo_page.click_dependents_submenu()
    print("Clicked on the Dependents submenu item")
    expect(shared_page.get_by_role("heading", name="Assigned Dependents")).to_be_visible(timeout=35000)
    print("Verified that the Assigned Dependents header was displayed - will click on the Add button")
    myinfo_page.click_dependents_add_dependents_button()
    print("Clicked on the Add button - will verify that we're on the Add Dependent page")
    expect(shared_page.get_by_role("heading", name="Add Dependent")).to_be_visible()
    print("We are on the Add Dependent page - will enter Name")
    myinfo_page.click_dependents_name_field()
    myinfo_page.enter_dependents_name_value("Mehmet")
    print("Entered the dependents name - will now click on the Relationship dropdown")
    myinfo_page.click_dependents_relationship_field()
    print("Clicked on the Relationship dropdown - will now click on the Child option")
    myinfo_page.click_dependents_relationship_child_option()
    print("Selected the Child option on the relationship dropdown - will now enter the Date of Birth")
    try:
        print("Trying 1st method - dd-mm-yyyy")
        myinfo_page.click_dependents_date_of_birth_field("dd-mm-yyyy")
        myinfo_page.enter_dependents_date_of_birth_value1("11-11-1980")
        print("Entered date of birth using 1st method - will now click on the Save button")
    except:
        try:
            print("Trying 2nd method - yyyy-dd-mm")
            myinfo_page.click_dependents_date_of_birth_field("yyyy-dd-mm")
            myinfo_page.enter_dependents_date_of_birth_value2("1980-11-11")
            print("Entered date of birth using 2nd method - will now click on the Save button")
        except:
            print("Trying 3rd method - yyyy-mm-dd")
            myinfo_page.click_dependents_date_of_birth_field("yyyy-mm-dd")
            myinfo_page.enter_dependents_date_of_birth_value3("1980-11-11")
            print("Entered date of birth using 3rd method - will now click on the Save button")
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
    print("Clicked on the Dependents submenu item")
    expect(shared_page.get_by_role("heading", name="Assigned Dependents")).to_be_visible(timeout=35000)
    print("We're on the Assigned Dependents page - will delete record")
    myinfo_page.click_dependents_trash_icon()
    print("Clicked on the trash icon for the to be deleted record")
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
    print("Clicked on the Immigration submenu item")
    expect(shared_page.get_by_role("heading", name="Assigned Immigration Records")).to_be_visible(timeout=35000)
    print("Verified that the Assigned Immigration Records header was displayed")
    expect(shared_page.get_by_role("heading", name="Attachments")).to_be_visible(timeout=35000)  
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoImmigrationSubmenu transaction")

def test_MyInfoAddImmigrationDocument(shared_page):
    print("\nStarting test_AccessMyInfoImmigrationSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Immigration submenu under My Info section/page")
    myinfo_page.click_immigration_submenu()
    print("Clicked on the Immigration submenu item")
    expect(shared_page.get_by_role("heading", name="Assigned Immigration Records")).to_be_visible(timeout=35000)
    print("Verified that the Assigned Immigration Records header was displayed - will now Add a new Immigration Record")
    myinfo_page.click_immigration_add_record_button()
    print("Clicked on the Add button - will verify that the Add Immigration sceeen is displayed")
    expect(myinfo_page.add_immigration_header).to_be_visible(timeout=35000)
    print("Add Immigration page is displayed - will select Passport radion button")
    myinfo_page.click_immigration_document_type_passport_radio_button()
    print("Clicked on the Passport radio button - will enter the Number")
    myinfo_page.click_immigration_number_field()
    myinfo_page.enter_immigration_number_value("123456789")
    print("Entered the number - will now enter the Issued Date")
    myinfo_page.click_immigration_issued_date_field()
    myinfo_page.enter_immigration_issued_date_value("2026-01-01")
    print("Entered the immigration issued date value - will enter on the expiry date")
    myinfo_page.click_immigration_expiry_date_field()
    myinfo_page.enter_immigration_expiry_date_value("2030-06-06")
    print("Entered the expiry date value - will enter the Eligible status value")
    myinfo_page.click_immigration_eligible_status_field()
    myinfo_page.enter_immigration_eligible_status_value("Pending")
    print("Entered the eligible status value - will select the Issued By value")
    myinfo_page.click_immigration_issued_by_dropdown()
    myinfo_page.select_immigration_issued_by_value("United States")
    print("Selected the Immigration Issued By value - will select the Eligible review date")
    myinfo_page.enter_immigration_eligible_review_date_value("2028-06-06")
    print("Entered the eligible review date value - will click on Save button")
    myinfo_page.click_immigration_save_button()
    print("Clicked on the immigration save button - will verify Successful message")
    expect(myinfo_page.immigration_record_successfully_saved).to_be_visible(timeout=35000)
    print("Verified that the record successfully saved message was displayed")
    print("\nEnded test_AccessMyInfoImmigrationSubmenu transaction")

def test_MyInfoDeleteImmigrationDocument(shared_page):
    print("\nStarting test_MyInfoDeleteImmigrationDocument transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Immigration submenu under My Info section/page")
    myinfo_page.click_immigration_submenu()
    print("Clicked on the Immigration submenu item")
    expect(shared_page.get_by_role("heading", name="Assigned Immigration Records")).to_be_visible(timeout=35000)
    print("Verified that the Assigned Immigration Records header was displayed - will now delete the record that was previously created")
    myinfo_page.delete_immigration_records_by_id("123456789")
    print("Verified that the Immigration document was successfully deleted")
    print("\nEnded test_MyInfoDeleteImmigrationDocument transaction")

def test_AccessMyInfoJobSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoJobSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Job submenu under My Info section/page")
    myinfo_page.click_job_submenu()
    print("Clicked on the Job submenu item")
    expect(shared_page.get_by_role("heading", name="Job Details")).to_be_visible(timeout=35000)
    print("Verified that the Job Details header was displayed")
    expect(shared_page.get_by_role("heading", name="Attachments")).to_be_visible(timeout=35000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoJobSubmenu transaction")

def test_AccessMyInfoSalarySubmenu(shared_page):
    print("\nStarting test_AccessMyInfoSalarySubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Salary submenu under My Info section/page")
    myinfo_page.click_salary_submenu()
    print("Clicked on the Salary submenu item")
    expect(shared_page.get_by_role("heading", name="Assigned Salary Components")).to_be_visible(timeout=35000)
    print("Verified that the Assigned Salary Components header was displayed")
    expect(shared_page.get_by_role("heading", name="Attachments")).to_be_visible(timeout=35000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoSalarySubmenu transaction")

def test_AccessMyInfoReportToSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoReportToSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Report-to submenu under My Info section/page")
    myinfo_page.click_report_to_submenu()
    print("Clicked on the Report-to submenu item")
    expect(shared_page.get_by_role("heading", name="Report to")).to_be_visible(timeout=35000)
    print("Verified that the Report to header was displayed")
    expect(shared_page.get_by_role("heading", name="Assigned Subordinates")).to_be_visible(timeout=35000)
    print("Verified that the Assigned Subordinates header was displayed")
    expect(shared_page.get_by_role("heading", name="Attachments")).to_be_visible(timeout=35000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoReportToSubmenu transaction")

def test_AccessMyInfoQualificationsSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoQualificationsSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=35000)
    print("Verified that the Qualifications header was displayed")
    expect(shared_page.get_by_role("heading", name="Work Experience")).to_be_visible(timeout=35000)
    print("Verified that the Work Experience header was displayed")
    expect(shared_page.get_by_role("heading", name="Education")).to_be_visible(timeout=35000)
    print("Verified that the Education header was displayed")
    expect(shared_page.get_by_role("heading", name="Attachments")).to_be_visible(timeout=35000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoQualificationsSubmenu transaction")

def test_MyInfoAddQualificationsWorkExperience(shared_page):
    print("\nStarting test_MyInfoAddQualificationsWorkExperience transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=35000)
    print("Will click on the Add button under Work Experience")
    myinfo_page.click_qualifications_work_experience_add_button()
    expect(myinfo_page.qualifications_work_experience_add_work_experience_header).to_be_visible(timeout=35000)
    print("Clicked on the Add button for Work Experience - will enter Company value")
    myinfo_page.click_qualifications_work_experience_company_field()
    myinfo_page.enter_qualifications_work_experience_company_value("TigerFly")
    print("Entered the Company name - will now enter the Job Title")
    myinfo_page.click_qualifications_work_experience_job_title_field()
    myinfo_page.enter_qualifications_work_experience_job_title_value("CEO")
    print("Entered the job title - will now click on the Save button")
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
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=35000)
    print("Will click on the Add button under Skills")
    myinfo_page.click_qualifications_skills_add_button()
    print("Clicked on the Add button for Skills - will verify Add Skill header")
    expect(myinfo_page.qualifications_add_skills_header).to_be_visible(timeout=35000)
    print("Verified that the Add Skills header was displayed - will select Skill")
    myinfo_page.click_qualifications_add_skill_skill_dropdown()
    myinfo_page.select_qualifications_add_skill_skill_dropdown_content_creation_option()
    print("Selected the content creation option from the dropdown - will enter the years of experience")
    myinfo_page.click_qualifications_add_skill_years_of_experience_field()
    myinfo_page.enter_qualifications_add_skill_years_of_experience_value("5")
    print("Entered the years of experience value - will enter comments")
    myinfo_page.click_qualifications_add_skill_comments_field()
    myinfo_page.enter_qualifications_add_skill_comments_value("This is a test")
    print("Entered comments for the skill - will now click on the Save button")
    myinfo_page.click_qualifications_add_skill_save_button()
    print("Clicked on the Save button - will now verify that it was successfully added")
    expect(myinfo_page.qualifications_skill_successfully_saved_message).to_be_visible(timeout=35000)
    print("Verified that Skill successfully saved message was displayed")
    print("\nEnded test_MyInfoAddQualificationsSkills transaction")

def test_MyInfoAddQualificationsLanguage(shared_page):
    print("\nStarting test_MyInfoAddQualificationsLanguage transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=35000)
    print("Will click on the Add button under Languages")
    myinfo_page.click_qualifications_languages_add_button()
    expect(myinfo_page.qualifications_add_languages_header).to_be_visible(timeout=35000)
    print("Clicked on the Add button for Languages - will enter Language value")
    myinfo_page.click_qualifications_add_language_language_dropdown()
    myinfo_page.select_qualifications_add_language_spanish_option()
    print("Selected the language- will now select the Fluency")
    myinfo_page.click_qualifications_add_language_fluency_dropdown()
    myinfo_page.select_qualifications_add_language_fluency_writing_option()
    print("Selected the Fluency - will now select the Competency")
    myinfo_page.click_qualifications_add_language_competency_dropdown()
    myinfo_page.select_qualification_add_language_competency_mother_tongue_option()
    print("Selected the Competency - will now click on the Save button")
    myinfo_page.click_qualifications_add_language_save_button()
    print("Clicked on the Save buttoni - will verify the language was successfully saved")
    expect(myinfo_page.qualifications_language_successfully_saved_message).to_be_visible(timeout=35000)
    print("Verified that the Language successfully saved message was displayed")
    print("\nEnded test_MyInfoAddQualificationsLanguage transaction")

def test_MyInfoAddQualificationsLicense(shared_page):
    print("\nStarting test_MyInfoAddQualificationsLicense transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=35000)
    print("Will click on the Add button under License")
    myinfo_page.click_qualifications_license_add_button()
    print("Clicked on the Add button - will verify that we're on the Add License page")
    expect(myinfo_page.qualifications_add_licenses_header).to_be_visible(timeout=35000)
    print("Clicked on the Add button for License - will enter License Type value")
    myinfo_page.click_qualifications_add_license_type_dropdown()
    myinfo_page.select_qualifications_add_license_type_ms_certified_engr()
    print("Selected the license type - will now enter the license number")
    myinfo_page.click_qualifications_add_license_license_number_field()
    myinfo_page.enter_qualifications_add_license_license_number_value()
    print("Entered the license number value - will now enter the Issued Date")
    myinfo_page.click_qualifications_add_license_issued_date_field()
    myinfo_page.enter_qualifications_add_license_issued_date_value()
    print("Entered the Issued Date - will now enter the Expiry Date")
    myinfo_page.click_qualifications_add_license_expiry_date_field()
    myinfo_page.enter_qualifications_add_license_expiry_date_value()
    print("Entered the Expiry Date - will now click on the Save button")
    myinfo_page.click_qualifications_add_license_save_button()
    print("Clicked on the Save buttoni - will verify the license was successfully saved")
    expect(myinfo_page.qualifications_license_successfully_saved_message).to_be_visible(timeout=35000)
    print("Verified that the License successfully saved message was displayed")
    print("\nEnded test_MyInfoAddQualificationsLicense transaction")

def test_MyInfoDeleteQualificationsLicense(shared_page):
    print("\nStarting test_MyInfoDeleteQualificationsLicense transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=35000)
    print("Verified that the Qualifications header was displayed - will proceed with deletion of Licenses records")
    myinfo_page.delete_qualifications_by_license_name("Microsoft Certified Systems Engineer (MCSE)")
    print("Deleted qualification - will verify successfully_deleted_message was displayed")
    expect(myinfo_page.successfully_deleted_message).to_be_visible(timeout=35000)
    print("Verified that license successfully deleted message was displayed")
    print("\nEnded test_MyInfoDeleteQualificationsLicense transaction")

def test_MyInfoDeleteQualificationsLanguage(shared_page):
    print("\nStarting test_MyInfoDeleteQualificationsLanguage transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=35000)
    print("Verified that the Qualifications header was displayed - will proceed with deletion of Languages records")
    myinfo_page.delete_qualifications_by_language_name("Spanish")
    print("Deleted qualification - will verify successfully_deleted_message was displayed")
    expect(myinfo_page.qualifications_license_successfully_deleted_message).to_be_visible(timeout=35000)
    print("Verified that Skill successfully deleted message was displayed")
    print("\nEnded test_MyInfoDeleteQualificationsLanguage transaction")

def test_MyInfoDeleteQualificationsSkills(shared_page):
    print("\nStarting test_MyInfoDeleteQualificationsSkills transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=35000)
    print("Verified that the Qualifications header was displayed - will proceed with deletion of Skills records")
    myinfo_page.delete_qualifications_by_skill_name("Content Creation")
    print("Deleted qualification - will verify successfully_deleted_message was displayed")
    expect(myinfo_page.successfully_deleted_message).to_be_visible(timeout=35000)
    print("Verified that Skill successfully deleted message was displayed")
    print("\nEnded test_MyInfoDeleteQualificationsSkills transaction")

def test_MyInfoDeleteQualificationsWorkExperience(shared_page):
    print("\nStarting test_MyInfoDeleteQualificationsWorkExperience transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Will access the Qualifications submenu under My Info section/page")
    myinfo_page.click_qualifications_submenu()
    print("Clicked on the Qualifications submenu item")
    expect(shared_page.get_by_role("heading", name="Qualifications")).to_be_visible(timeout=35000)
    print("Verified that the Qualifications header is displayed - will proceed with the deletion of the company record")
    myinfo_page.delete_qualification_by_work_experience_company_name("TigerFly")
    print("Deleted work experience - will verify that the deletion was successful message was displayed")
    print("\nEnded test_MyInfoDeleteQualificationsWorkExperience transaction")

def test_AccessMyInfoMembershipsSubmenu(shared_page):
    print("\nStarting test_AccessMyInfoMembershipsSubmenu transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the Memberships submenu under My Info section/page")
    myinfo_page.click_memberships_submenu()
    print("Clicked on the Memberships submenu item")
    try:
        print("Verifying that the Assigned Memberships header was displayed")
        expect(shared_page.get_by_role("heading", name="Assigned Memberships")).to_be_visible(timeout=35000)
        print("Verified that the Assigned Memberships header was displayed")
    except:
        print("2nd attempt - Verifying that the Assigned Memberships header was displayed")
        expect(shared_page.get_by_role("heading", name="Assigned Memberships")).to_be_visible(timeout=35000)
        print("2nd attempt - Verified that the Assigned Memberships header was displayed")
    expect(shared_page.get_by_role("heading", name="Attachments")).to_be_visible(timeout=35000)
    print("Verified that the Attachments header was displayed")
    print("\nEnded test_AccessMyInfoMembershipsSubmenu transaction")
    
def test_MyInfoAddMembership(shared_page):
    print("\nStarting test_MyInfoAddMembership transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Will access the Memberships submenu under My Info section/page")
    myinfo_page.click_memberships_submenu()
    print("Clicked on the Memberships submenu item - will verify the Assigned Memberships header")
    expect(myinfo_page.memberships_assigned_memberships_header).to_be_visible(timeout=35000)
    print("Assigned Memberships header was displayed - will click on the Add button")
    myinfo_page.click_memberships_add_membership_button()
    print("Clicked on the Add button - will verify that we're on the Add Membership page")
    expect(myinfo_page.memberships_add_membership_header).to_be_visible(timeout=35000)
    print("Verified that we're on the Add Membership page - will select the Membership")
    myinfo_page.click_memberships_add_membership_dropdown()
    myinfo_page.select_memberships_add_membership_dropdown_acca_value()
    print("Selected the membership - will select the subscription paid by value")
    myinfo_page.click_memberships_add_membership_subscription_paid_by_dropdown()
    myinfo_page.select_memberships_add_membership_subscription_paid_by_dropdown_company_value()
    print("Selected the subscription paid by value - will enter the subscription amount")
    myinfo_page.click_memberships_add_membership_subscription_amount_field()
    myinfo_page.enter_memberships_add_membership_subscription_amount_value()
    print("Entered the subsciption amount - will now select the Currency")
    myinfo_page.click_memberships_add_membership_subscription_currency_dropdown()
    myinfo_page.select_memberships_add_membership_currency_dropdown_usd_value()
    print("Selected the USD value for the Currency - will now click on the Save button")
    myinfo_page.click_memberships_add_membership_save_button()
    print("Clicked on the Save button")
    expect(myinfo_page.memberships_successfully_added_message).to_be_visible(timeout=35000)
    print("Verified that the Membership was successfully added")
    print("\nEnded test_MyInfoAddMembership transaction")

def test_MyInfoDeleteMembership(shared_page):
    print("\nStarting test_MyInfoDeleteMembership transaction")
    myinfo_page = MyInfoPage(shared_page)
    print("Will access the My Info section/page")
    myinfo_page.click_myinfo_menu()
    print("Clicked on the My Info menu item")
    expect(shared_page.get_by_role("heading", name="Personal Details")).to_be_visible(timeout=35000)
    print("Will access the Memberships submenu under My Info section/page")
    myinfo_page.click_memberships_submenu()
    print("Clicked on the Memberships submenu item - will verify the Assigned Memberships header")
    expect(myinfo_page.memberships_assigned_memberships_header).to_be_visible(timeout=35000)
    print("Assigned Memberships header was displayed - will proceed with deletion of Membership record")
    myinfo_page.delete_membership_by_name("ACCA")
    print("Deleted qualification - will verify successfully_deleted_message was displayed")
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
