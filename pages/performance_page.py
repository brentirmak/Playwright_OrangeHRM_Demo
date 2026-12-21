import re, time

class PerformancePage:

    def __init__(self, page):
        
        self.page = page
        
        ########################################################################################################################################
        # Performance - Menu/Tab Options
        ########################################################################################################################################
        self.performance_menu = page.locator("xpath=//span[@class='oxd-text oxd-text--span oxd-main-menu-item--name'][contains(.,'Performance')]")
        self.performance_configure_submenu = page.locator("//span[@class='oxd-topbar-body-nav-tab-item'][contains(.,'Configure')]")
        self.performance_configure_kpis_submenu = page.get_by_role("listitem").filter(has_text=re.compile(r"^KPIs$"))
        self.performance_configure_trackers_submenu = page.get_by_role("menuitem", name="Trackers")
        self.performance_manage_reviews_submenu = page.locator("xpath=//span[@class='oxd-topbar-body-nav-tab-item'][contains(.,'Manage Reviews')]")
        self.performance_manage_reviews_manage_reviews_submenu = page.locator("xpath=//a[contains(.,'Manage Reviews')]")
        self.performance_manage_reviews_myreviews_submenu = page.locator("xpath=//a[contains(.,'My Reviews')]")
        self.performance_manage_reviews_employee_reviews_submenu = page.get_by_role("menuitem", name="Employee Reviews")
        self.performance_my_trackers_submenu = page.locator("//a[@class='oxd-topbar-body-nav-tab-item'][contains(.,'My Trackers')]")
        self.performance_employee_trackers_submenu = page.get_by_role("link", name="Employee Trackers")

        ########################################################################################################################################
        # Performance - Configure
        ########################################################################################################################################
        # KPIs - Search identifiers
        self.performance_configure_kpis_key_performance_indicators_for_job_title_header = page.locator("xpath=//h5[contains(.,'Key Performance Indicators for Job Title')]")
        self.performance_configure_kpis_key_performance_indicators_header = page.get_by_role("heading", name="Key Performance Indicators")
        self.performance_configure_kpis_job_title_dropdown = page.get_by_text("-- Select --")
        self.performance_configure_kpis_job_title_software_engineer_option = page.get_by_role("listbox").get_by_text("Software Engineer")
        self.performance_configure_kpis_job_title_search_button = page.get_by_role("button", name="Search")
        self.performance_configure_kpis_job_title_record_found_header = page.get_by_text(re.compile(r"\(\d+\)\s+Records?\s+Found"))
        self.performance_configure_kpis_job_title_software_engineer_result = page.get_by_text("Software Engineer").nth(1)
        
        # KPIs - Add identifiers
        self.performance_configure_kpis_add_button = page.locator("xpath=//button[contains(.,'Add')]")
        self.performance_configure_kpis_add_kpi_header = page.locator("xpath=//p[contains(.,'Add Key Performance Indicator')]")
        self.performance_configure_kpis_add_kpi_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[1]/div/div[2]/input")
        self.performance_configure_kpis_add_kpi_job_title_dropdown = page.locator("xpath=//i[contains(@class,'oxd-icon bi-caret-down-fill oxd-select-text--arrow')]")
        self.performance_configure_kpis_add_kpi_job_title_software_engineer_option = page.locator("xpath=//span[contains(.,'Software Engineer')]")
        self.performance_configure_kpis_add_kpi_job_title_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.performance_configure_kpis_add_kpi_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")

        # KPIs - Delete identifiers
        self.performance_configure_kpis_delete_kpi_confirm_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.performance_configure_kpis_delete_kpi_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

        # Trackers - Search identifiers
        self.performance_configure_trackers_performance_header = page.locator("xpath=//h5[@class='oxd-text oxd-text--h5 oxd-table-filter-title'][contains(.,'Performance Trackers')]")
        self.performance_configure_trackers_performance_employee_performance_trackers_header = page.get_by_role("heading", name="Employee Performance Trackers")
        self.performance_configure_trackers_performance_tracker_employee_name_field = page.locator("xpath=//input[@placeholder='Type for hints...']")
        self.performance_configure_trackers_performance_tracker_search_button = page.get_by_role("button", name="Search")
        self.performance_configure_trackers_performance_tracker_record_found_header = page.get_by_text(re.compile(r"\(\d+\)\s+Records?\s+Found"))
        self.performance_configure_trackers_employee_trackers_link = page.get_by_role("link", name="Employee Trackers")

        # Trackers - Add identifiers
        self.performance_configure_trackers_performance_tracker_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.performance_configure_trackers_add_performance_tracker_header = page.locator("xpath=//h6[contains(.,'Add Performance Tracker')]")
        self.performance_configure_trackers_add_performance_tracker_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div/div/div[2]/input")
        self.performance_configure_trackers_add_performance_tracker_employee_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[1]/div/div[2]/div/div/input")
        self.performance_configure_trackers_add_performance_tracker_reviewers_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[2]/div/div[2]/div/div[1]/input")
        self.performance_configure_trackers_add_performance_tracker_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.performance_configure_trackers_add_performance_tracker_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")

        # Trackers - Delete identifiers
        self.performance_configure_trackers_delete_performance_tracker_confirm_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.performance_configure_trackers_delete_performance_tracker_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

        ########################################################################################################################################
        # Performance - Manage Reviews
        ########################################################################################################################################
        # Manage Reviews - Search
        self.performance_manage_reviews_employee_reviews_header = page.locator("xpath=//h5[contains(.,'Employee Reviews')]")
        self.performance_manage_reviews_manage_reviews_header = page.locator("xpath=//h5[contains(.,'Manage Performance Reviews')]")
        self.performance_manage_reviews_my_reviews_header = page.locator("xpath=//h6[contains(.,'My Reviews')]")
        self.performance_manage_reviews_manage_reviews_employee_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[1]/div[1]/div/div[2]/div/div/input")
        self.performance_manage_reviews_manage_reviews_search_button = page.locator("xpath=//button[contains(.,'Search')]")

        # Manage Reviews - Add
        self.performance_manage_reviews_manage_reviews_add_button = page.locator("xpath=//button[contains(.,'Add')]")
        self.performance_manage_reviews_manage_reviews_add_review_header = page.locator("xpath=//h6[contains(.,'Add Review')]")
        self.performance_manage_reviews_manage_reviews_add_review_employee_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div/div/div[2]/div/div/input")
        self.performance_manage_reviews_manage_reviews_add_review_supervisor_reviewer_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div/div/div[2]/div/div/input")
        self.performance_manage_reviews_manage_reviews_add_review_period_start_date_field = page.locator("xpath=(//input[@placeholder='dd-mm-yyyy'])[1]")
        self.performance_manage_reviews_manage_reviews_add_review_period_start_end_field = page.locator("xpath=(//input[@placeholder='dd-mm-yyyy'])[2]")
        self.performance_manage_reviews_manage_reviews_add_review_period_due_date_field = page.locator("xpath=(//input[@placeholder='dd-mm-yyyy'])[3]")
        self.performance_manage_reviews_manage_reviews_add_review_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.performance_manage_reviews_employee_reviews_header = page.locator("xpath=//h5[contains(.,'Employee Reviews')]")

        ########################################################################################################################################
        # Performance - My Trackers
        ########################################################################################################################################

        # My Performance Trackers
        self.performance_my_trackers_my_performance_trackers_header = page.locator("xpath=//h6[contains(.,'My Performance Trackers')]")
        
    ########################################################################################################################################
    # Performance - Menu/Tab Options Methods
    ########################################################################################################################################
    def click_performance_menu(self):
        self.performance_menu.click()

    def click_performance_configure_submenu(self):
        self.performance_configure_submenu.click()

    def click_performance_configure_kpis_submenu(self):
        self.performance_configure_kpis_submenu.click()

    def click_performance_configure_trackers_submenu(self):
        self.performance_configure_trackers_submenu.click()

    def click_performance_manage_reviews_submenu(self):
        self.performance_manage_reviews_submenu.click()

    def click_performance_manage_reviews_manage_reviews_submenu(self):
        self.performance_manage_reviews_manage_reviews_submenu.click()

    def click_performance_manage_reviews_myreviews_submenu(self):
        self.performance_manage_reviews_myreviews_submenu.click()

    def click_performance_manage_reviews_employee_reviews_submenu(self):
        self.performance_manage_reviews_employee_reviews_submenu.click()

    def click_performance_my_trackers_submenu(self):
        self.performance_my_trackers_submenu.click()

    def click_performance_employee_trackers_submenu(self):
        self.performance_employee_trackers_submenu.click()

    ########################################################################################################################################
    # Performance - Configure Trackers section/page Methods
    ########################################################################################################################################
    # Search
    def click_performance_configure_trackers_performance_tracker_employee_name_field(self):
        self.performance_configure_trackers_performance_tracker_employee_name_field.click()

    def enter_performance_configure_trackers_performance_tracker_employee_name_field_value(self, employee_name):
        self.performance_configure_trackers_performance_tracker_employee_name_field.fill(employee_name)

    def click_performance_configure_trackers_performance_tracker_search_button(self):
        self.performance_configure_trackers_performance_tracker_search_button.click()

    def click_performance_configure_trackers_employee_trackers_link(self):
        self.performance_configure_trackers_employee_trackers_link.click()

    # Add
    def click_performance_configure_trackers_performance_tracker_add_button(self):
        self.performance_configure_trackers_performance_tracker_add_button.click()

    def click_performance_configure_trackers_add_performance_tracker_name_field(self):
        self.performance_configure_trackers_add_performance_tracker_name_field.click()

    def enter_performance_configure_trackers_add_performance_tracker_name_value(self, tracker_name):
        self.performance_configure_trackers_add_performance_tracker_name_field.fill(tracker_name)

    def click_performance_configure_trackers_add_performance_tracker_employee_name_field(self):
        self.performance_configure_trackers_add_performance_tracker_employee_name_field.click()

    def select_performance_configure_trackers_add_performance_tracker_employee_name_field_value(self, employee_name):
        self.performance_configure_trackers_add_performance_tracker_employee_name_field.fill(employee_name)
        time.sleep(1)
        self.page.locator("//span[contains(.,'Charles  Carter')]").first.click()

    def click_performance_configure_trackers_add_performance_tracker_reviewers_field(self):
        self.performance_configure_trackers_add_performance_tracker_reviewers_field.click()

    def select_performance_configure_trackers_add_performance_tracker_reviewers_field_value(self, reviewer_name):
        self.performance_configure_trackers_add_performance_tracker_reviewers_field.fill(reviewer_name)
        time.sleep(1)
        self.page.locator("//span[contains(.,'Peter Mac Anderson')]").first.click()

    def click_performance_configure_trackers_add_performance_tracker_save_button(self):
        self.performance_configure_trackers_add_performance_tracker_save_button.click()

    # Delete
    def click_performance_tracker_trashbin_of_tobedeleted_item(self, tracker_name):
        row = self.page.locator("div.oxd-table-card").filter(has_text=tracker_name)
        row.get_by_role("button").filter(has=self.page.locator("i.bi-trash")).click()
        self.page.wait_for_load_state("networkidle")

    def click_performance_tracker_delete_tracker_confirm_button(self):
        self.performance_configure_trackers_delete_performance_tracker_confirm_button.click()

    ########################################################################################################################################
    # Performance - Configure KPI section/page Methods
    ########################################################################################################################################
    # Search
    def click_performance_configure_kpis_job_title_dropdown(self):
        self.performance_configure_kpis_job_title_dropdown.click()

    def select_performance_configure_kpis_job_title_option(self, job_title):
        if job_title == "Software Engineer":
            self.performance_configure_kpis_job_title_software_engineer_option.click()

    def click_performance_configure_kpis_job_title_search_button(self):
        self.performance_configure_kpis_job_title_search_button.click()

    # Add
    def click_performance_configure_kpis_add_button(self):
        self.performance_configure_kpis_add_button.click()

    def click_performance_configure_kpis_add_kpi_name_field(self):
        self.performance_configure_kpis_add_kpi_name_field.click()

    def enter_performance_configure_kpis_add_kpi_name_field_value(self, kpi_name):
        self.performance_configure_kpis_add_kpi_name_field.fill(kpi_name)

    def click_performance_configure_kpis_add_kpi_job_title_dropdown(self):
        self.performance_configure_kpis_add_kpi_job_title_dropdown.click()

    def select_performance_configure_kpis_add_kpi_job_title_value(self, job_title):
        if job_title == "Software Engineer":
            self.performance_configure_kpis_add_kpi_job_title_software_engineer_option.click()

    def click_performance_configure_kpis_add_kpi_job_title_save_button(self):
        self.performance_configure_kpis_add_kpi_job_title_save_button.click()

    # Delete
    def click_kpi_trashbin_of_tobedeleted_item(self, kpi_name):
        row = self.page.locator("div.oxd-table-card").filter(has_text=kpi_name)
        row.get_by_role("button").filter(has=self.page.locator("i.bi-trash")).click()
        self.page.wait_for_load_state("networkidle")

    def click_kpi_delete_kpi_confirm_button(self):
        self.performance_configure_kpis_delete_kpi_confirm_button.click()





