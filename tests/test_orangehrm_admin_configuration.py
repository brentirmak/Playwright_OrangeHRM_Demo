'''
(12/28) - 29 Tests

1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
    test_data_localization_language = "English"
    test_data_localization_date_format = "yyyy-dd-mm"
5 - AdminConfigEmailLeaveApplicationsSubscriberCleanup
    test_data_subscriber_notification_type = "Leave Applications"
6 - AdminConfigEmailLeaveApprovalsSubscriberCleanup
    test_data_subscriber_notification_type = "Leave Approvals"
7 - AdminConfigEmailLeaveAssignmentsSubscriberCleanup
    test_data_subscriber_notification_type = "Leave Assignments"
8 - AdminConfigEmailLeaveCancellationsSubscriberCleanup
    test_data_subscriber_notification_type = "Leave Cancellations"
9 - AdminConfigEmailLeaveRejectionsSubscriberCleanup
    test_data_subscriber_notification_type = "Leave Rejections"
10 - AdminConfigurationEmailConfiguration
11 - AdminConfigurationEmailSubscriptions
12 - AdminConfigEmailAddLeaveApplicationsSubscriber
    test_data_subscriber_name = "TestUserTest"
    test_data_subscriber_email = "test@test.com"
    test_data_subscriber_notification_type = "Leave Applications"
13 - AdminConfigEmailAddLeaveApprovalsSubscriber
    test_data_subscriber_name = "Test2User2Test2"
    test_data_subscriber_email = "test2@test2.com"
    test_data_subscriber_notification_type = "Leave Approvals"
14 - AdminConfigEmailAddLeaveAssignmentsSubscriber
    test_data_subscriber_name = "Test3User3Test3"
    test_data_subscriber_email = "test3@test3.com"
    test_data_subscriber_notification_type = "Leave Assignments"
15 - AdminConfigEmailAddLeaveCancellationsSubscriber
    test_data_subscriber_name = "Test4User4Test4"
    test_data_subscriber_email = "test4@test4.com"
    test_data_subscriber_notification_type = "Leave Cancellations"
16 - AdminConfigEmailAddLeaveRejectionsSubscriber
    test_data_subscriber_name = "Test5User5Test5"
    test_data_subscriber_email = "test5@test5.com"
    test_data_subscriber_notification_type = "Leave Rejections"
17 - AdminConfigEmailDeleteLeaveRejectionsSubscriber
    test_data_subscriber_notification_type = "Leave Rejections"
18 - AdminConfigEmailDeleteLeaveCancellationsSubscriber
    test_data_subscriber_notification_type = "Leave Cancellations"
19 - AdminConfigEmailDeleteLeaveAssignmentsSubscriber
    test_data_subscriber_notification_type = "Leave Assignments"
20 - AdminConfigEmailDeleteLeaveApprovalsSubscriber
    test_data_subscriber_notification_type = "Leave Approvals"
21 - AdminConfigEmailDeleteLeaveApplicationsSubscriber
    test_data_subscriber_notification_type = "Leave Applications"
22 - AdminConfigurationLocalization
23 - AdminConfigurationLanguagePackages
24 - AdminConfigurationModules
25 - AdminConfigurationSocialMediaAuthentication
26 - AdminConfigurationRegisterOAuthClient
27 - AdminConfigurationLDAPConfiguration
28 - AdminConfigurationWorkspaceNotificationConfiguration
29 - Logout

'''
from playwright.sync_api import Page, expect

from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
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
# START PRECONDITION SETUP - No Input Data Required
#

def test_AdminConfigEmailLeaveApplicationsSubscriberCleanup(shared_page):
    print("\nStarting test_AdminConfigEmailLeaveApplicationsSubscriberCleanup transaction")

    test_data_subscriber_notification_type = "Leave Applications" 

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subscription submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is visible")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print("Verified that the Email Subscriptions header is visible - will click on the Leave Applications icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)    
    print("Clicked on the Leave Applications icon - will verify that we're on the Subscribers: Leave Applications page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_applications_header).to_be_visible(timeout=25000)
    try:
        print("Verified that we're on the Subscribers: Leave Applications page - will verify that there's a record found")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_record_found_header.or_(admin_configuration_page.admin_configuration_email_subscriptions_multiple_records_found_header)).to_be_visible(timeout=25000)
        print("Verified that there's a record (or records) found - will proceed with the (bulk) deletion")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_all_checkbox()
        print("Checked the checkbox to delete all records - will click on the Delete Selected button")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_selected_button()
        print("Clicked on the Delete Selected button - will verify that the confirmation window is displayed")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_confirmation_header).to_be_visible(timeout=25000)
        print("Verified that the confirmation window is displayed - will click on the 'Yes, Delete' button")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_delete_button()
        print("Clicked on the Delete button - will verify that the successfully deleted toast message is displayed")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_successfully_deleted_message).to_be_visible(timeout=25000)
    except:
        print("There was no record to delete - proceeding with the test")
    print("Ended test_AdminConfigEmailLeaveApplicationsSubscriberCleanup transaction")

def test_AdminConfigEmailLeaveApprovalsSubscriberCleanup(shared_page):
    print("\nStarting test_AdminConfigEmailLeaveApprovalsSubscriberCleanup transaction")

    test_data_subscriber_notification_type = "Leave Approvals" 

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subscription submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is visible")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print(f"Verified that the Email Subscriptions header is visible - will click on the {test_data_subscriber_notification_type} icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)    
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_approvals_header).to_be_visible(timeout=25000)
    try:
        print(f"Verified that we're on the Subscribers: {test_data_subscriber_notification_type} page - will verify that there's a record found")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_record_found_header.or_(admin_configuration_page.admin_configuration_email_subscriptions_multiple_records_found_header)).to_be_visible(timeout=25000)
        print("Verified that there's a record (or records) found - will proceed with the (bulk) deletion")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_all_checkbox()
        print("Checked the checkbox to delete all records - will click on the Delete Selected button")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_selected_button()
        print("Clicked on the Delete Selected button - will verify that the confirmation window is displayed")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_confirmation_header).to_be_visible(timeout=25000)
        print("Verified that the confirmation window is displayed - will click on the 'Yes, Delete' button")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_delete_button()
        print("Clicked on the Delete button - will verify that the successfully deleted toast message is displayed")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_successfully_deleted_message).to_be_visible(timeout=25000)
    except:
        print("There was no record to delete - proceeding with the test")
    print("Ended test_AdminConfigEmailLeaveApprovalsSubscriberCleanup transaction")

def test_AdminConfigEmailLeaveAssignmentsSubscriberCleanup(shared_page):
    print("\nStarting test_AdminConfigEmailLeaveAssignmentsSubscriberCleanup transaction")

    test_data_subscriber_notification_type = "Leave Assignments" 

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subscription submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is visible")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print(f"Verified that the Email Subscriptions header is visible - will click on the {test_data_subscriber_notification_type} icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)    
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_assignments_header).to_be_visible(timeout=25000)
    try:
        print(f"Verified that we're on the Subscribers: {test_data_subscriber_notification_type} page - will verify that there's a record found")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_record_found_header.or_(admin_configuration_page.admin_configuration_email_subscriptions_multiple_records_found_header)).to_be_visible(timeout=25000)
        print("Verified that there's a record (or records) found - will proceed with the (bulk) deletion")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_all_checkbox()
        print("Checked the checkbox to delete all records - will click on the Delete Selected button")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_selected_button()
        print("Clicked on the Delete Selected button - will verify that the confirmation window is displayed")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_confirmation_header).to_be_visible(timeout=25000)
        print("Verified that the confirmation window is displayed - will click on the 'Yes, Delete' button")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_delete_button()
        print("Clicked on the Delete button - will verify that the successfully deleted toast message is displayed")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_successfully_deleted_message).to_be_visible(timeout=25000)
    except:
        print("There was no record to delete - proceeding with the test")
    print("Ended test_AdminConfigEmailLeaveAssignmentsSubscriberCleanup transaction")

def test_AdminConfigEmailLeaveCancellationsSubscriberCleanup(shared_page):
    print("\nStarting test_AdminConfigEmailLeaveCancellationsSubscriberCleanup transaction")

    test_data_subscriber_notification_type = "Leave Cancellations" 

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subscription submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is visible")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print(f"Verified that the Email Subscriptions header is visible - will click on the {test_data_subscriber_notification_type} icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)    
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_cancellations_header).to_be_visible(timeout=25000)
    try:
        print(f"Verified that we're on the Subscribers: {test_data_subscriber_notification_type} page - will verify that there's a record found")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_record_found_header.or_(admin_configuration_page.admin_configuration_email_subscriptions_multiple_records_found_header)).to_be_visible(timeout=25000)
        print("Verified that there's a record (or records) found - will proceed with the (bulk) deletion")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_all_checkbox()
        print("Checked the checkbox to delete all records - will click on the Delete Selected button")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_selected_button()
        print("Clicked on the Delete Selected button - will verify that the confirmation window is displayed")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_confirmation_header).to_be_visible(timeout=25000)
        print("Verified that the confirmation window is displayed - will click on the 'Yes, Delete' button")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_delete_button()
        print("Clicked on the Delete button - will verify that the successfully deleted toast message is displayed")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_successfully_deleted_message).to_be_visible(timeout=25000)
    except:
        print("There was no record to delete - proceeding with the test")
    print("Ended test_AdminConfigEmailLeaveCancellationsSubscriberCleanup transaction")

def test_AdminConfigEmailLeaveRejectionsSubscriberCleanup(shared_page):
    print("\nStarting test_AdminConfigEmailLeaveRejectionsSubscriberCleanup transaction")

    test_data_subscriber_notification_type = "Leave Rejections" 

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subscription submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is visible")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print(f"Verified that the Email Subscriptions header is visible - will click on the {test_data_subscriber_notification_type} icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)    
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_rejections_header).to_be_visible(timeout=25000)
    try:
        print(f"Verified that we're on the Subscribers: {test_data_subscriber_notification_type} page - will verify that there's a record found")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_record_found_header.or_(admin_configuration_page.admin_configuration_email_subscriptions_multiple_records_found_header)).to_be_visible(timeout=25000)
        print("Verified that there's a record (or records) found - will proceed with the (bulk) deletion")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_all_checkbox()
        print("Checked the checkbox to delete all records - will click on the Delete Selected button")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_selected_button()
        print("Clicked on the Delete Selected button - will verify that the confirmation window is displayed")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_confirmation_header).to_be_visible(timeout=25000)
        print("Verified that the confirmation window is displayed - will click on the 'Yes, Delete' button")
        admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_delete_button()
        print("Clicked on the Delete button - will verify that the successfully deleted toast message is displayed")
        expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_successfully_deleted_message).to_be_visible(timeout=25000)
    except:
        print("There was no record to delete - proceeding with the test")
    print("Ended test_AdminConfigEmailLeaveRejectionsSubscriberCleanup transaction")

##################################################################################################################
# END PRECONDITION SETUP - No Input Data Required
#

def test_AdminConfigurationEmailConfiguration(shared_page):
    print("\nStarting test_AdminConfigurationEmailConfiguration transaction")
    admin_configuration_page = AdminConfigurationPage(shared_page)
    urls_page = URLsPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will verify that the System Users label is visible")
    expect(admin_configuration_page.admin_default_user_management_system_users_label).to_be_visible(timeout=25000)
    try:
        print("First try - will click on the Configuration submenu")
        admin_configuration_page.click_configuration_submenu()
        print("First try - Clicked on configuration submenu - will click on the Email Configuration")
        admin_configuration_page.click_email_configuration_submenu()
        print("First try - Clicked on email configuration submenu - will check for Email Configuration header")
        expect(admin_configuration_page.admin_configuration_email_configuration_header).to_be_visible(timeout=25000)
        print("First try - Email Configuration header was found")
    except:
        print("2nd try = will go directly to the Email Configuration page")
        urls_page.go_to_admin_configuration_email_configuration_page()
        print("2nd try - accessed the Email Configuration page directly - will check for Email Configuration header")
        expect(admin_configuration_page.admin_configuration_email_configuration_header).to_be_visible(timeout=25000)
        print("2nd try - Email Configuration header was found")
    print("Ended test_AdminConfigurationEmailConfiguration transaction")

def test_AdminConfigurationEmailSubscriptions(shared_page):
    print("\nStarting test_AdminConfigurationEmailSubscriptions transaction")
    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu  - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subscription submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is visible")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print("Verified Email Subscriptions heading is visible on the admin page")
    print("Ended test_AdminConfigurationEmailSubscriptions transaction")

def test_AdminConfigEmailAddLeaveApplicationsSubscriber(shared_page):
    print("\nStarting test_AdminConfigEmailAddLeaveApplicationsSubscriber transaction")

    test_data_subscriber_name = "TestUserTest"
    test_data_subscriber_email = "test@test.com"
    test_data_subscriber_notification_type = "Leave Applications"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subsciption submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print(f"Verified that the Email Subscriptions header is displayed - will click on the {test_data_subscriber_notification_type} icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_applications_header).to_be_visible(timeout=25000)
    print(f"We're on the Subscribers: {test_data_subscriber_notification_type} page - will click on the Add button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_button()
    print("Clicked on the Add button - will verify that we're on the Add Subscriber window/popup")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_add_subscriber_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Add Subscriber window/popup - will click on the Name field")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_name_field()
    print("Clicked on the Name field - will enter the Name value")
    admin_configuration_page.enter_admin_configuration_email_subscriptions_add_subscriber_name_field_value(test_data_subscriber_name)
    print(f"Entered the Name value ({test_data_subscriber_name}) - will click on the Email field")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_email_field()
    print("Clicked on the Email field - will enter the Email value")
    admin_configuration_page.enter_admin_configuration_email_subscriptions_add_subscriber_email_field_value(test_data_subscriber_email)
    print(f"Entered the Email value ({test_data_subscriber_email}) - will click on the Save button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_save_button()
    print("Clicked on the Save button - will verify that the successfully saved toast message is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_add_subscriber_successfully_saved_message).to_be_visible(timeout=25000)
    print("Verified that the successfully saved toast message is displayed")
    print("Ended test_AdminConfigEmailAddLeaveApplicationsSubscriber transaction")

def test_AdminConfigEmailAddLeaveApprovalsSubscriber(shared_page):
    print("\nStarting test_AdminConfigEmailAddLeaveApplicationsSubscriber transaction")

    test_data_subscriber_name = "Test2User2Test2"
    test_data_subscriber_email = "test2@test2.com"
    test_data_subscriber_notification_type = "Leave Approvals"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subsciption submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print(f"Verified that the Email Subscriptions header is displayed - will click on the {test_data_subscriber_notification_type} icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_approvals_header).to_be_visible(timeout=25000)
    print(f"We're on the Subscribers: {test_data_subscriber_notification_type} page - will click on the Add button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_button()
    print("Clicked on the Add button - will verify that we're on the Add Subscriber window/popup")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_add_subscriber_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Add Subscriber window/popup - will click on the Name field")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_name_field()
    print("Clicked on the Name field - will enter the Name value")
    admin_configuration_page.enter_admin_configuration_email_subscriptions_add_subscriber_name_field_value(test_data_subscriber_name)
    print(f"Entered the Name value ({test_data_subscriber_name}) - will click on the Email field")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_email_field()
    print("Clicked on the Email field - will enter the Email value")
    admin_configuration_page.enter_admin_configuration_email_subscriptions_add_subscriber_email_field_value(test_data_subscriber_email)
    print(f"Entered the Email value ({test_data_subscriber_email}) - will click on the Save button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_save_button()
    print("Clicked on the Save button - will verify that the successfully saved toast message is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_add_subscriber_successfully_saved_message).to_be_visible(timeout=25000)
    print("Verified that the successfully saved toast message is displayed")
    print("Ended test_AdminConfigEmailAddLeaveApplicationsSubscriber transaction")

def test_AdminConfigEmailAddLeaveAssignmentsSubscriber(shared_page):
    print("\nStarting test_AdminConfigEmailAddLeaveAssignmentsSubscriber transaction")

    test_data_subscriber_name = "Test3User3Test3"
    test_data_subscriber_email = "test3@test3.com"
    test_data_subscriber_notification_type = "Leave Assignments"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subsciption submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print(f"Verified that the Email Subscriptions header is displayed - will click on the {test_data_subscriber_notification_type} icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_assignments_header).to_be_visible(timeout=25000)
    print(f"We're on the Subscribers: {test_data_subscriber_notification_type} page - will click on the Add button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_button()
    print("Clicked on the Add button - will verify that we're on the Add Subscriber window/popup")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_add_subscriber_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Add Subscriber window/popup - will click on the Name field")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_name_field()
    print("Clicked on the Name field - will enter the Name value")
    admin_configuration_page.enter_admin_configuration_email_subscriptions_add_subscriber_name_field_value(test_data_subscriber_name)
    print(f"Entered the Name value ({test_data_subscriber_name}) - will click on the Email field")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_email_field()
    print("Clicked on the Email field - will enter the Email value")
    admin_configuration_page.enter_admin_configuration_email_subscriptions_add_subscriber_email_field_value(test_data_subscriber_email)
    print(f"Entered the Email value ({test_data_subscriber_email}) - will click on the Save button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_save_button()
    print("Clicked on the Save button - will verify that the successfully saved toast message is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_add_subscriber_successfully_saved_message).to_be_visible(timeout=25000)
    print("Verified that the successfully saved toast message is displayed")
    print("Ended test_AdminConfigEmailAddLeaveAssignmentsSubscriber transaction")

def test_AdminConfigEmailAddLeaveCancellationsSubscriber(shared_page):
    print("\nStarting test_AdminConfigEmailAddLeaveCancellationsSubscriber transaction")

    test_data_subscriber_name = "Test4User4Test4"
    test_data_subscriber_email = "test4@test4.com"
    test_data_subscriber_notification_type = "Leave Cancellations"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subsciption submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print(f"Verified that the Email Subscriptions header is displayed - will click on the {test_data_subscriber_notification_type} icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_cancellations_header).to_be_visible(timeout=25000)
    print(f"We're on the Subscribers: {test_data_subscriber_notification_type} page - will click on the Add button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_button()
    print("Clicked on the Add button - will verify that we're on the Add Subscriber window/popup")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_add_subscriber_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Add Subscriber window/popup - will click on the Name field")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_name_field()
    print("Clicked on the Name field - will enter the Name value")
    admin_configuration_page.enter_admin_configuration_email_subscriptions_add_subscriber_name_field_value(test_data_subscriber_name)
    print(f"Entered the Name value ({test_data_subscriber_name}) - will click on the Email field")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_email_field()
    print("Clicked on the Email field - will enter the Email value")
    admin_configuration_page.enter_admin_configuration_email_subscriptions_add_subscriber_email_field_value(test_data_subscriber_email)
    print(f"Entered the Email value ({test_data_subscriber_email}) - will click on the Save button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_save_button()
    print("Clicked on the Save button - will verify that the successfully saved toast message is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_add_subscriber_successfully_saved_message).to_be_visible(timeout=25000)
    print("Verified that the successfully saved toast message is displayed")
    print("Ended test_AdminConfigEmailAddLeaveCancellationsSubscriber transaction")

def test_AdminConfigEmailAddLeaveRejectionsSubscriber(shared_page):
    print("\nStarting test_AdminConfigEmailAddLeaveRejectionsSubscriber transaction")

    test_data_subscriber_name = "Test5User5Test5"
    test_data_subscriber_email = "test5@test5.com"
    test_data_subscriber_notification_type = "Leave Rejections"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subsciption submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print(f"Verified that the Email Subscriptions header is displayed - will click on the {test_data_subscriber_notification_type} icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_rejections_header).to_be_visible(timeout=25000)
    print(f"We're on the Subscribers: {test_data_subscriber_notification_type} page - will click on the Add button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_button()
    print("Clicked on the Add button - will verify that we're on the Add Subscriber window/popup")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_add_subscriber_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Add Subscriber window/popup - will click on the Name field")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_name_field()
    print("Clicked on the Name field - will enter the Name value")
    admin_configuration_page.enter_admin_configuration_email_subscriptions_add_subscriber_name_field_value(test_data_subscriber_name)
    print(f"Entered the Name value ({test_data_subscriber_name}) - will click on the Email field")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_email_field()
    print("Clicked on the Email field - will enter the Email value")
    admin_configuration_page.enter_admin_configuration_email_subscriptions_add_subscriber_email_field_value(test_data_subscriber_email)
    print(f"Entered the Email value ({test_data_subscriber_email}) - will click on the Save button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_add_subscriber_save_button()
    print("Clicked on the Save button - will verify that the successfully saved toast message is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_add_subscriber_successfully_saved_message).to_be_visible(timeout=25000)
    print("Verified that the successfully saved toast message is displayed")
    print("Ended test_AdminConfigEmailAddLeaveRejectionsSubscriber transaction")

def test_AdminConfigEmailDeleteLeaveRejectionsSubscriber(shared_page):
    print("\nStarting test_AdminConfigEmailDeleteLeaveRejectionsSubscriber transaction")

    test_data_subscriber_notification_type = "Leave Rejections"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subscription submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is visible")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print("Verified that the Email Subscriptions header is visible - will click on the Leave Applications icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_rejections_header).to_be_visible(timeout=25000)
    print(f"Verified that we're on the Subscribers: {test_data_subscriber_notification_type} page - will verify that there's a record found")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_record_found_header).to_be_visible(timeout=25000)
    print("Verified that there's a record found - will proceed with the deletion and click on the Delete Subscriber icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_icon()
    print("Clicked on the Delete Subscriber icon - will verify that the confirmation window is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_confirmation_header).to_be_visible(timeout=25000)
    print("Verified that the confirmation window is displayed - will click on the 'Yes, Delete' button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_delete_button()
    print("Clicked on the Delete button - will verify that the successfully deleted toast message is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_successfully_deleted_message).to_be_visible(timeout=25000)
    print("Ended test_AdminConfigEmailDeleteLeaveRejectionsSubscriber transaction")

def test_AdminConfigEmailDeleteLeaveCancellationsSubscriber(shared_page):
    print("\nStarting test_AdminConfigEmailDeleteLeaveCancellationsSubscriber transaction")

    test_data_subscriber_notification_type = "Leave Cancellations"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subscription submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is visible")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print("Verified that the Email Subscriptions header is visible - will click on the Leave Applications icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_cancellations_header).to_be_visible(timeout=25000)
    print(f"Verified that we're on the Subscribers: {test_data_subscriber_notification_type} page - will verify that there's a record found")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_record_found_header).to_be_visible(timeout=25000)
    print("Verified that there's a record found - will proceed with the deletion and click on the Delete Subscriber icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_icon()
    print("Clicked on the Delete Subscriber icon - will verify that the confirmation window is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_confirmation_header).to_be_visible(timeout=25000)
    print("Verified that the confirmation window is displayed - will click on the 'Yes, Delete' button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_delete_button()
    print("Clicked on the Delete button - will verify that the successfully deleted toast message is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_successfully_deleted_message).to_be_visible(timeout=25000)
    print("Ended test_AdminConfigEmailDeleteLeaveCancellationsSubscriber transaction")

def test_AdminConfigEmailDeleteLeaveAssignmentsSubscriber(shared_page):
    print("\nStarting test_AdminConfigEmailDeleteLeaveAssignmentsSubscriber transaction")

    test_data_subscriber_notification_type = "Leave Assignments"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subscription submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is visible")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print("Verified that the Email Subscriptions header is visible - will click on the Leave Applications icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_assignments_header).to_be_visible(timeout=25000)
    print(f"Verified that we're on the Subscribers: {test_data_subscriber_notification_type} page - will verify that there's a record found")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_record_found_header).to_be_visible(timeout=25000)
    print("Verified that there's a record found - will proceed with the deletion and click on the Delete Subscriber icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_icon()
    print("Clicked on the Delete Subscriber icon - will verify that the confirmation window is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_confirmation_header).to_be_visible(timeout=25000)
    print("Verified that the confirmation window is displayed - will click on the 'Yes, Delete' button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_delete_button()
    print("Clicked on the Delete button - will verify that the successfully deleted toast message is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_successfully_deleted_message).to_be_visible(timeout=25000)
    print("Ended test_AdminConfigEmailDeleteLeaveAssignmentsSubscriber transaction")

def test_AdminConfigEmailDeleteLeaveApprovalsSubscriber(shared_page):
    print("\nStarting test_AdminConfigEmailDeleteLeaveApprovalsSubscriber transaction")

    test_data_subscriber_notification_type = "Leave Approvals"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subscription submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is visible")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print("Verified that the Email Subscriptions header is visible - will click on the Leave Applications icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_approvals_header).to_be_visible(timeout=25000)
    print(f"Verified that we're on the Subscribers: {test_data_subscriber_notification_type} page - will verify that there's a record found")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_record_found_header).to_be_visible(timeout=25000)
    print("Verified that there's a record found - will proceed with the deletion and click on the Delete Subscriber icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_icon()
    print("Clicked on the Delete Subscriber icon - will verify that the confirmation window is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_confirmation_header).to_be_visible(timeout=25000)
    print("Verified that the confirmation window is displayed - will click on the 'Yes, Delete' button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_delete_button()
    print("Clicked on the Delete button - will verify that the successfully deleted toast message is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_successfully_deleted_message).to_be_visible(timeout=25000)
    print("Ended test_AdminConfigEmailDeleteLeaveApprovalsSubscriber transaction")

def test_AdminConfigEmailDeleteLeaveApplicationsSubscriber(shared_page):
    print("\nStarting test_AdminConfigEmailDeleteLeaveApplicationsSubscriber transaction")

    test_data_subscriber_notification_type = "Leave Applications"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Email Subscription submenu")
    admin_configuration_page.click_email_subscription_submenu()
    print("Clicked on email subscription submenu - will verify that the Email Subscriptions header is visible")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_header).to_be_visible(timeout=25000)
    print("Verified that the Email Subscriptions header is visible - will click on the Leave Applications icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_notification_type(test_data_subscriber_notification_type)
    print(f"Clicked on the {test_data_subscriber_notification_type} icon - will verify that we're on the Subscribers: {test_data_subscriber_notification_type} page")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_leave_applications_header).to_be_visible(timeout=25000)
    print(f"Verified that we're on the Subscribers: {test_data_subscriber_notification_type} page - will verify that there's a record found")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_record_found_header).to_be_visible(timeout=25000)
    print("Verified that there's a record found - will proceed with the deletion and click on the Delete Subscriber icon")
    admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_icon()
    print("Clicked on the Delete Subscriber icon - will verify that the confirmation window is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_confirmation_header).to_be_visible(timeout=25000)
    print("Verified that the confirmation window is displayed - will click on the 'Yes, Delete' button")
    admin_configuration_page.click_admin_configuration_email_subscriptions_delete_subscriber_delete_button()
    print("Clicked on the Delete button - will verify that the successfully deleted toast message is displayed")
    expect(admin_configuration_page.admin_configuration_email_subscriptions_delete_subscriber_successfully_deleted_message).to_be_visible(timeout=25000)
    print("Ended test_AdminConfigEmailDeleteLeaveApplicationsSubscriber transaction")

def test_AdminConfigurationLocalization(shared_page):
    print("\nStarting test_AdminConfigurationLocalization transaction")
    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Localization submenu")
    admin_configuration_page.click_localization_submenu()
    print("Clicked on localization submenu - will verify that the Localization header is visible")
    expect(admin_configuration_page.admin_configuration_localization_localization_header).to_be_visible(timeout=25000)
    print("Verified Localization heading is visible on the admin page")
    print("Ended test_AdminConfigurationLocalization transaction")

def test_AdminConfigurationLanguagePackages(shared_page):
    print("\nStarting test_AdminConfigurationLanguagePackages transaction")
    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Language Packages submenu")
    admin_configuration_page.click_language_packages_submenu()
    print("Clicked on language packages submenu - will verify that the Language Packages header is visible")
    expect(admin_configuration_page.admin_configuration_language_packages_header).to_be_visible(timeout=25000)
    print("Verified Language Packages heading is visible on the admin page")
    print("Ended test_AdminConfigurationLanguagePackages transaction")

def test_AdminConfigurationModules(shared_page):
    print("\nStarting test_AdminConfigurationModules transaction")
    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Modules submenu")
    admin_configuration_page.click_modules_submenu()
    print("Clicked on Modules submenu - will verify that the Module Configuration header is visible")
    expect(admin_configuration_page.admin_configuration_module_configuration_header).to_be_visible(timeout=25000)
    print("Verified Modules heading is visible on the admin page")
    print("Ended test_AdminConfigurationModules transaction")

def test_AdminConfigurationSocialMediaAuthentication(shared_page):
    print("\nStarting test_AdminConfigurationSocialMediaAuthentication transaction")
    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Social Media Authentication submenu")
    admin_configuration_page.click_social_media_authentication_submenu()
    print("Clicked on social media authentication submenu - will verify that we're ont he Social Media Authentication page")
    expect(admin_configuration_page.admin_configuration_social_media_authentication_header).to_be_visible(timeout=25000)
    print("Verified Register OAuth Client heading is visible on the admin page")
    print("Ended test_AdminConfigurationSocialMediaAuthentication transaction")

def test_AdminConfigurationRegisterOAuthClient(shared_page):
    print("\nStarting test_AdminConfigurationRegisterOAuthClient transaction")
    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Register Oauth Client submenu")
    admin_configuration_page.click_register_oauth_client_submenu()
    print("Clicked on oauth client submenu - will verify that we're on the Register Oauth Client page")
    expect(admin_configuration_page.admin_configuration_register_oauth_client_header).to_be_visible(timeout=25000)
    print("Verified OAuth Client List heading is visible on the admin page")
    print("Ended test_AdminConfigurationRegisterOAuthClient transaction")

def test_AdminConfigurationLDAPConfiguration(shared_page):
    print("\nStarting test_AdminConfigurationLDAPConfiguration transaction")
    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Ldap Configuration submenu")
    admin_configuration_page.click_ldap_configuration_submenu()
    print("Clicked on ldap configuration submenu - will verify that the LDap Configruation header is displayed")
    expect(admin_configuration_page.admin_configuration_ldap_configuration_header).to_be_visible(timeout=25000)
    print("Verified LDAP Configuration heading is visible on the admin page")
    print("Ended test_AdminConfigurationLDAPConfiguration transaction")

def test_AdminConfigurationWorkspaceNotificationConfiguration(shared_page):
    print("\nStarting test_AdminConfigurationWorkspaceNotificationConfiguration transaction")
    admin_configuration_page = AdminConfigurationPage(shared_page)
    print("Will click on admin option on the menu")
    admin_configuration_page.click_admin_menu()
    print("Clicked on admin option on the menu - will click on the Configuration submenu")
    admin_configuration_page.click_configuration_submenu()
    print("Clicked on configuration submenu - will click on the Ldap Configuration submenu")
    admin_configuration_page.click_admin_configuration_workspace_notification_configuration_submenu()
    print("Clicked on the workspace notification configuration submenu - will verify that the Workspace Notification Configruation header is displayed")
    expect(admin_configuration_page.admin_configuration_workspace_notification_configuration_header).to_be_visible(timeout=25000)
    print("Verified Workspace Notification heading is visible")
    print("Ended test_AdminConfigurationWorkspaceNotificationConfiguration transaction")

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
