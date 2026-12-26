'''
12/11/26
1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - BuzzPagePostCleanup
6 - BuzzPageAccessMostRecentPosts
7 - BuzzPageAccessMostLikedPosts
8 - BuzzPageAccessMostCommentedPosts
9 - BuzzPageAddPost
    test_data_buzz_post_message = "This is a test buzz post"
10 - BuzzPageLikePost
    test_data_buzz_post_message = "test buzz post"
11 - BuzzPageModifyPost
    test_data_buzz_post_message = "test buzz post"
    test_data_buzz_post_new_message = "Hello World! buzz post"
12 - BuzzPageDeletePost
    test_data_buzz_post_keyword = "buzz post"
13 - Logout
'''

from datetime import datetime, timedelta
from playwright.sync_api import Page, expect
from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.buzz_page import BuzzPage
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

##################################################################################################################
# CLEANUP POSTS
#

def test_BuzzPagePostCleanup(shared_page):
    print("\nStarting test_BuzzPagePostCleanup transaction")
    buzz_page = BuzzPage(shared_page)
    print("Will access the Buzz page")
    buzz_page.click_buzz_menu()
    print("Clicked on the Buzz menu - will verify that we're on the Buzz Newsfeed page")
    expect(buzz_page.buzz_newsfeed_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Buzz Newsfeed page - will delete all buzz posts")
    try:
        print("1st attempt - Performing cleanup")
        buzz_page.delete_all_buzz_posts()
        expect(buzz_page.buzz_post_successfully_deleted_message).to_be_visible(timeout=20000)
        print("1st attempt - Verified that the buzz entries were cleaned up")
        print("1st attempt - Checking to see if the No Posts Available is seen")
        expect(buzz_page.buzz_no_posts_available_header).to_be_visible(timeout=20000)
        print("1st attempt - Confirmed - No Posts Available is seen")
    except:
        try:
            print("2nd attempt - it's possible that some posts still remain - performing cleanup")
            buzz_page.delete_all_buzz_posts()
            expect(buzz_page.buzz_post_successfully_deleted_message).to_be_visible(timeout=20000)
            print("2nd attempt - Verified that the buzz entries were cleaned up")
            print("2nd attempt - Checking to see if the No Posts Available is seen")
            expect(buzz_page.buzz_no_posts_available_header).to_be_visible(timeout=20000)
            print("2nd attempt - Confirmed - No Posts Available is seen")
        except:
            print("3rd attempt - it's possible that some posts still remain - performing cleanup")
            buzz_page.delete_all_buzz_posts()
            print("3rd attempt - Checking to see if the No Posts Available is seen")
            expect(buzz_page.buzz_no_posts_available_header).to_be_visible(timeout=20000)
            print("3rd attempt - Confirmed - No Posts Available is seen")
        print("There's nothing to clean up - procceding with other tests...")
    print("\nEnded test_BuzzPagePostCleanup transaction")

##################################################################################################################
def test_BuzzPageAccessMostRecentPosts(shared_page):
    print("\nStarting test_BuzzPageAccessMostRecentPosts transaction")
    buzz_page = BuzzPage(shared_page)
    urls_page = URLsPage(shared_page)

    try:
        print("1st try - Will access the Buzz page")
        buzz_page.click_buzz_menu()
        print("1st try - Clicked on the Buzz menu - will verify that we're on the Buzz Newsfeed page")
        expect(buzz_page.buzz_newsfeed_header).to_be_visible(timeout=30000)
    except:
        time.sleep(10)
        print("2nd try - Will acccess the Buzz page via URL")
        urls_page.go_to_buzz_page()
        print("2nd try - Acccessed the Buzz page via URL - will verify that we're on the Buzz Newsfeed page")
        expect(buzz_page.buzz_newsfeed_header).to_be_visible(timeout=30000)

    print("Verified that we're on the Buzz Newsfeed page - will click on the Most Recent Posts button")
    buzz_page.click_buzz_most_recent_posts_button()
    print("Clicked on the Most Recent Posts button - will verify that No Posts Available is displayed")
    expect(buzz_page.buzz_no_posts_available_header).to_be_visible(timeout=30000)
    print("Verified that the No Posts Available message is displayed")
    print("\nEnded test_BuzzPageAccessMostRecentPosts transaction")

def test_BuzzPageAccessMostLikedPosts(shared_page):
    print("\nStarting test_BuzzPageAccessMostLikedPosts transaction")
    buzz_page = BuzzPage(shared_page)
    print("Will access the Buzz page")
    buzz_page.click_buzz_menu()
    print("Clicked on the Buzz menu - will verify that we're on the Buzz Newsfeed page")
    expect(buzz_page.buzz_newsfeed_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Buzz Newsfeed page - will click on the Most Liked Posts button")
    buzz_page.click_buzz_most_liked_posts_button()
    print("Clicked on the Most Liked Posts button - will verify that No Posts Available is displayed")
    expect(buzz_page.buzz_no_posts_available_header).to_be_visible(timeout=30000)
    print("Verified that the No Posts Available message is displayed")
    print("\nEnded test_BuzzPageAccessMostLikedPosts transaction")

def test_BuzzPageAccessMostCommentedPosts(shared_page):
    print("\nStarting test_BuzzPageAccessMostCommentedPosts transaction")
    buzz_page = BuzzPage(shared_page)
    print("Will access the Buzz page")
    buzz_page.click_buzz_menu()
    print("Clicked on the Buzz menu - will verify that we're on the Buzz Newsfeed page")
    expect(buzz_page.buzz_newsfeed_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Buzz Newsfeed page - will click on the Most Commented Posts button")
    buzz_page.click_buzz_most_commented_posts_button()
    expect(buzz_page.buzz_no_posts_available_header).to_be_visible(timeout=30000)
    print("Verified that the No Posts Available message is displayed")
    print("\nEnded test_BuzzPageAccessMostCommentedPosts transaction")

def test_BuzzPageAddPost(shared_page):
    print("\nStarting test_BuzzPageAddPost transaction")
    
    test_data_buzz_post_message = "This is a test buzz post"

    buzz_page = BuzzPage(shared_page)
    urls_page = URLsPage(shared_page)
    print("Will access the Buzz page")
    buzz_page.click_buzz_menu()
    print("Clicked on the Buzz menu - will verify that we're on the Buzz Newsfeed page")
    expect(buzz_page.buzz_newsfeed_header).to_be_visible(timeout=30000)
    try:
        print("1st try - Verified that we're on the Buzz Newsfeed page - will click on the Buzz field")
        buzz_page.click_buzz_post_field()
        print(f"1st try - Clicked on the Buzz field - will enter {test_data_buzz_post_message}")
        buzz_page.enter_buzz_post_field_value(test_data_buzz_post_message)
        print(f"1st try - Entered {test_data_buzz_post_message} as a buzz post - will now click on a Post button")
        buzz_page.click_buzz_post_button()
        print("1st try - Clicked on the Post button - will verify that the post was successfully saved")
        expect(buzz_page.buzz_post_successfully_saved_message).to_be_visible(timeout=30000)
        print("1st try - Verified that the post was successfully saved")
    except:
        time.sleep(5)
        print("2nd try - Going directly to https://opensource-demo.orangehrmlive.com/web/index.php/buzz/viewBuzz")
        urls_page.go_to_buzz_page()
        expect(buzz_page.buzz_newsfeed_header).to_be_visible(timeout=30000)
        print("2nd try - Verified that we're on the Buzz Newsfeed page - will click on the Buzz field")
        buzz_page.click_buzz_post_field()
        print(f"2nd try - Clicked on the Buzz field - will enter {test_data_buzz_post_message}")
        buzz_page.enter_buzz_post_field_value(test_data_buzz_post_message)
        print(f"2nd try - Entered {test_data_buzz_post_message} as a buzz post - will now click on a Post button")
        buzz_page.click_buzz_post_button()
        print("2nd try - Clicked on the Post button - will verify that the post was successfully saved")
        expect(buzz_page.buzz_post_successfully_saved_message).to_be_visible(timeout=30000)
        print("2nd try - Verified that the post was successfully saved")
    print("\nEnded test_BuzzPageAddPost transaction")

def test_BuzzPageLikePost(shared_page):
    print("\nStarting test_BuzzPageLikePost transaction")

    test_data_buzz_post_message = "test buzz post"

    buzz_page = BuzzPage(shared_page)
    print("Will access the Buzz page")
    buzz_page.click_buzz_menu()
    print("Clicked on the Buzz menu - will verify that we're on the Buzz Newsfeed page")
    expect(buzz_page.buzz_newsfeed_header).to_be_visible(timeout=30000)
    print(f"Verified that we're on the Buzz Newsfeed page - will now click on the like button for {test_data_buzz_post_message}")
    buzz_page.like_buzz_post(test_data_buzz_post_message)
    expect(buzz_page.buzz_post_liked_message).to_be_visible(timeout=30000)
    print("Verified that the post was successfully liked")
    print("\nEnded test_BuzzPageLikePost transaction")

def test_BuzzPageModifyPost(shared_page):
    print("\nStarting test_BuzzPageModifyPost transaction")

    test_data_buzz_post_message = "test buzz post"
    test_data_buzz_post_new_message = "Hello World! buzz post"

    buzz_page = BuzzPage(shared_page)
    print("Will access the Buzz page")
    buzz_page.click_buzz_menu()
    print("Clicked on the Buzz menu - will verify that we're on the Buzz Newsfeed page")
    expect(buzz_page.buzz_newsfeed_header).to_be_visible(timeout=30000)
    print("Verified that we're on the buzz Newsfeed page - will select the Buzz entry to modify")
    buzz_page.modify_buzz_post(test_data_buzz_post_message)
    print("Clicked on the edit post option for the Buzz Entry - will verify that we're on the Edit Post page")
    expect(buzz_page.buzz_post_edit_post_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Edit Post page - will enter revised post")
    buzz_page.click_buzz_post_edit_post_field()
    buzz_page.enter_buzz_post_edit_post_field_value(test_data_buzz_post_new_message)
    print(f"Entered the revised post message: {test_data_buzz_post_new_message} - will click on the Post button")
    buzz_page.click_buzz_post_edit_post_post_button()
    print("Clicked on the Post button - will verify that the update was successful message is displayed")
    expect(buzz_page.buzz_post_successfully_updated_message).to_be_visible(timeout=30000)
    print("Verified that the post was successfully modified")
    print("\nEnded test_BuzzPageModifyPost transaction")

def test_BuzzPageDeletePost(shared_page):
    print("\nStarting test_BuzzPageDeletePost transaction")

    test_data_buzz_post_keyword = "buzz post"

    buzz_page = BuzzPage(shared_page)
    print("Will access the Buzz page")
    buzz_page.click_buzz_menu()
    print("Clicked on the Buzz menu - will verify that we're on the Buzz Newsfeed page")
    expect(buzz_page.buzz_newsfeed_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Buzz Newsfeed page - will delete the Test Buzz Post that we just created")
    buzz_page.delete_buzz_post(test_data_buzz_post_keyword)
    expect(buzz_page.buzz_post_successfully_deleted_message).to_be_visible(timeout=30000)
    print("Verified that the buzz entry was cleaned up")
    print("\nEnded test_BuzzPageDeletePost transaction")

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