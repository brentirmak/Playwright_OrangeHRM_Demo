import time

class TimePage:

    def __init__(self, page):
        self.page = page
        #####################################################################################################################
        # Time (links/default header)
        #####################################################################################################################
        self.time_menu = page.locator("xpath=//span[@class='oxd-text oxd-text--span oxd-main-menu-item--name'][contains(.,'Time')]")
        self.time_timesheets_submenu = page.get_by_label("Topbar Menu").get_by_text("Timesheets")
        self.time_timesheets_my_timesheets_submenu = page.get_by_role("menuitem", name="My Timesheets")
        self.time_attendance_submenu = page.get_by_role("listitem").filter(has_text="Attendance")
        self.time_attendance_my_records_submenu = page.get_by_role("menuitem", name="My Records")
        self.time_attendance_punchin_punchout_submenu = page.get_by_role("menuitem", name="Punch In/Out")
        self.time_attendance_employee_records_submenu = page.get_by_role("menuitem", name="Employee Records")
        self.time_attendance_configuration_submenu = page.get_by_role("menuitem", name="Configuration")
        self.time_reports_submenu = page.get_by_role("listitem").filter(has_text="Reports")
        self.time_reports_project_reports_submenu = page.get_by_role("menuitem", name="Project Reports")
        self.time_reports_employee_reports_submenu = page.get_by_role("menuitem", name="Employee Reports")
        self.time_reports_attendance_summary_submenu = page.get_by_role("menuitem", name="Attendance Summary")
        self.time_project_info_submenu = page.get_by_role("listitem").filter(has_text="Project Info")
        self.time_project_info_customers_submenu = page.get_by_role("menuitem", name="Customers")
        self.time_project_info_projects_submenu = page.get_by_role("menuitem", name="Projects")
        self.time_default_employee_timesheets_header = page.locator("xpath=//h6[contains(.,'Select Employee')]")

        #####################################################################################################################
        # Timesheets
        #####################################################################################################################
        # My Timesheets
        self.time_timesheets_my_timesheet_header = page.locator("xpath=//h6[contains(.,'My Timesheet')]")
        # Employee Timesheets
        self.time_timesheets_employee_timesheets_header = page.locator("xpath=//h6[contains(.,'Select Employee')]")
        self.time_timesheets_employee_timesheets_view_button = page.locator("xpath=//button[@type='submit'][contains(.,'View')]")

        #####################################################################################################################
        # Attendance
        #####################################################################################################################
        # My Records
        self.time_attendance_my_records_my_attendance_records_header = page.locator("xpath=//h5[contains(.,'My Attendance Records')]")
        self.time_attendance_my_records_delete_all_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div[2]/div[3]/div/div[1]/div/div[1]/div/label/span/i")
        self.time_attendance_my_records_trash_icons = page.locator("//div[contains(@class, 'orangehrm-container')]//i[contains(@class,'oxd-icon bi-trash')]")
        self.time_attendance_my_records_delete_selected_button = page.locator("xpath=//button[@type='button'][contains(.,'Delete Selected')]")
        self.time_attendance_my_records_confirm_delete_button = page.locator("xpath=//button[@type='button'][contains(.,'Yes, Delete')]")
        self.time_attendance_my_records_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")
        # Punch In/Punch Out
        self.time_attendance_punchinpunchout_punchin_label = page.locator("xpath=//h6[@class='oxd-text oxd-text--h6 orangehrm-main-title'][contains(.,'Punch In')]")
        self.time_attendance_punchinpunchout_punchin_date_field = page.locator("xpath=//input[contains(@placeholder,'yyyy-dd-mm')]")
        self.time_attendance_punchinpunchout_punchin_time_field = page.locator("xpath=//input[@placeholder='hh:mm']")
        self.time_attendance_punchinpunchout_in_button = page.locator("xpath=//button[@type='submit'][contains(.,'In')]")
        self.time_attendance_punchinpunchout_punchout_label = page.locator("xpath=//h6[@class='oxd-text oxd-text--h6 orangehrm-main-title'][contains(.,'Punch Out')]")
        self.time_attendance_punchinpunchout_punchout_date_field = page.locator("xpath=//input[contains(@placeholder,'yyyy-dd-mm')]")
        self.time_attendance_punchinpunchout_punchout_time_field = page.locator("xpath=//input[@placeholder='hh:mm']")
        self.time_attendance_punchinpunchout_out_button = page.locator("xpath=//button[@type='submit'][contains(.,'Out')]")
        self.time_attendance_punchinpunchedout_punched_in_time_label = page.locator("xpath=//label[contains(.,'Punched in time')]")
        self.time_attendance_punchout_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")
        self.time_attendance_punchin_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")
        # Employee Records
        self.time_attendance_employee_attendance_records_header = page.locator("xpath=//h5[contains(.,'Employee Attendance Records')]")
        # Configuration
        self.time_attendance_configuration_header = page.locator("xpath=//h6[contains(.,'Attendance Configuration')]")

        #####################################################################################################################
        # Reports
        #####################################################################################################################
        # Project Reports
        self.time_reports_project_reports_header = page.locator("xpath=//h5[contains(.,'Project Report')]")
        # Employee Reports
        self.time_reports_employee_report_header = page.locator("xpath=//h5[contains(.,'Employee Report')]")
        # Attendance Summary
        self.time_reports_attendance_total_summary_report_header = page.locator("xpath=//h5[contains(.,'Attendance Total Summary Report')]")

        #####################################################################################################################
        # Project Info
        #####################################################################################################################
        # Customers
        self.time_project_info_customers_header = page.locator("xpath=//h6[contains(.,'Customers')]")
        self.time_project_info_customers_ACME_customer = page.locator("xpath=//div[@class='oxd-table-cell oxd-padding-cell'][contains(.,'ACME Ltd')]")
        self.time_project_info_customers_records_found = page.locator("xpath=//span[contains(.,'Record Found')] | //span[contains(.,'Records Found')]")
        self.time_project_info_customers_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.time_project_info_customers_add_customer_header = page.locator("xpath=//h6[contains(.,'Add Customer')]")
        self.time_project_info_customers_add_customer_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[2]/input")
        self.time_project_info_customers_add_customer_description_field = page.locator("xpath=//textarea[@placeholder='Type description here']")
        self.time_project_info_customers_add_customer_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.time_project_info_customers_add_customer_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")
        self.time_project_info_customers_delete_customer_confirmation_window_header = page.locator("xpath=//p[contains(.,'Are you Sure?')]")
        self.time_project_info_customers_delete_customer_confirm_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.time_project_info_customers_delete_customer_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")
        # Projects
        self.time_project_info_projects_header = page.locator("xpath=//h5[contains(.,'Projects')]")
        self.time_project_info_customers_records_found = page.locator("xpath=//span[contains(.,'Record Found')] | //span[contains(.,'Records Found')]")
        self.time_project_info_projects_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.time_project_info_projects_add_project_header = page.locator("xpath=//h6[contains(.,'Add Project')]")
        self.time_project_info_projects_add_project_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div[1]/div/div[2]/input")
        self.time_project_info_projects_add_project_customer_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div[2]/div/div[2]/div/div/input")
        self.time_project_info_projects_add_project_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.time_project_info_projects_add_project_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")
        self.time_project_info_projects_delete_project_confirmation_window_header = page.locator("xpath=//p[contains(.,'Are you Sure?')]")
        self.time_project_info_projects_delete_project_confirm_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.time_project_info_projects_delete_project_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")
        self.time_project_info_projects_edit_project_header = page.locator("xpath=//h6[contains(.,'Edit Project')]")

    def click_time_menu(self):
        self.time_menu.click()

    #####################################################################################################################
    # Time (navigation) functions

    def click_time_timesheets_submenu(self):
        self.time_timesheets_submenu.click()

    def click_time_timesheets_my_timesheets_submenu(self):
        self.time_timesheets_my_timesheets_submenu.click()

    def click_time_attendance_submenu(self):
        self.time_attendance_submenu.click()

    def click_time_attendance_my_records_submenu(self):
        self.time_attendance_my_records_submenu.click()

    def click_time_attendance_punchin_punchout_submenu(self):
        self.time_attendance_punchin_punchout_submenu.click()

    def click_time_attendance_employee_records_submenu(self):
        self.time_attendance_employee_records_submenu.click()

    def click_time_attendance_configuration_submenu(self):
        self.time_attendance_configuration_submenu.click()

    def click_time_reports_submenu(self):
        self.time_reports_submenu.click()

    def click_time_reports_project_reports_submenu(self):
        self.time_reports_project_reports_submenu.click()

    def click_time_reports_employee_reports_submenu(self):
        self.time_reports_employee_reports_submenu.click()

    def click_time_reports_attendance_summary_submenu(self):
        self.time_reports_attendance_summary_submenu.click()

    def click_time_project_info_submenu(self):
        self.time_project_info_submenu.click()

    def click_time_project_info_customers_submenu(self):
        self.time_project_info_customers_submenu.click()

    def click_time_project_info_projects_submenu(self):
        self.time_project_info_projects_submenu.click()

    #####################################################################################################################
    # My Records functions

    def click_time_attendance_my_records_delete_all_checkbox(self):
        self.time_attendance_my_records_delete_all_checkbox.click()

    def click_time_attendance_my_records_delete_selected_button(self):
        self.time_attendance_my_records_delete_selected_button.click(timeout=5000)

    def click_time_attendance_my_records_confirm_delete_button(self):
        self.time_attendance_my_records_confirm_delete_button.click(timeout=5000)

    #####################################################################################################################
    # Punch In/Punch Out functions

    def click_time_attendance_punchinpunchout_punchin_date_field(self):
        self.time_attendance_punchinpunchout_punchin_date_field.click()

    def enter_time_attendance_punchinpunchout_punchin_date_field_value(self, punchin_date):
        self.time_attendance_punchinpunchout_punchin_date_field.fill(punchin_date)

    def click_time_attendance_punchinpunchout_punchin_time_field(self):
        self.time_attendance_punchinpunchout_punchin_time_field.click()

    def enter_time_attendance_punchinpunchout_punchin_time_field_value(self, punchin_time):
        self.time_attendance_punchinpunchout_punchin_time_field.fill(punchin_time)

    def click_time_attendance_punchinpunchout_punchin_button(self):
        self.time_attendance_punchinpunchout_in_button.click()

    def click_time_attendance_punchinpunchout_punchout_date_field(self):
        self.time_attendance_punchinpunchout_punchout_date_field.click()

    def enter_time_attendance_punchinpunchout_punchout_date_field_value(self, punchout_date):
        self.time_attendance_punchinpunchout_punchout_date_field.fill(punchout_date)

    def click_time_attendance_punchinpunchout_punchout_time_field(self):
        self.time_attendance_punchinpunchout_punchout_time_field.click()

    def enter_time_attendance_punchinpunchout_punchout_time_field_value(self, punchout_time):
        self.time_attendance_punchinpunchout_punchout_time_field.fill(punchout_time)

    def click_time_attendance_punchinpunchout_punchout_button(self):
        self.time_attendance_punchinpunchout_out_button.click()

    #####################################################################################################################
    # Project Info functions
    # Customers
    def click_time_project_info_customers_add_button(self):
        self.time_project_info_customers_add_button.click()

    def click_time_project_info_customers_add_customer_name_field(self):
        self.time_project_info_customers_add_customer_name_field.click()

    def enter_time_project_info_customers_add_customer_name_value(self, customer_name):
        self.time_project_info_customers_add_customer_name_field.fill(customer_name)

    def click_time_project_info_customers_add_customer_description_field(self):
        self.time_project_info_customers_add_customer_description_field.click()

    def enter_time_project_info_customers_add_customer_description_value(self, customer_description):
        self.time_project_info_customers_add_customer_description_field.fill(customer_description)

    def click_time_project_info_customers_add_customer_save_button(self):
        self.time_project_info_customers_add_customer_save_button.click()

    def click_time_project_info_customers_trashbin_of_tobedeleted_item(self, customer_name):
        row = self.page.locator("div.oxd-table-card").filter(has_text=customer_name).first
        row.get_by_role("button").filter(has=self.page.locator("i.bi-trash")).click()
        self.page.wait_for_load_state("networkidle")

    def click_time_project_info_customers_delete_customer_confirm_button(self):
        self.time_project_info_customers_delete_customer_confirm_button.click()

    # Projects
    def click_time_project_info_projects_add_button(self):
        self.time_project_info_projects_add_button.click()

    def click_time_project_info_projects_add_project_name_field(self):
        self.time_project_info_projects_add_project_name_field.click()

    def enter_time_project_info_projects_add_project_name_value(self, project_name):
        self.time_project_info_projects_add_project_name_field.fill(project_name)

    def click_time_project_info_projects_add_customer_name_field(self):
        self.time_project_info_projects_add_project_customer_name_field.click()

    def enter_time_project_info_projects_add_customer_name_value(self, customer_name):
        if customer_name == "ACME":
            self.time_project_info_projects_add_project_customer_name_field.fill("ACME")
            time.sleep(1)
            self.page.locator("//span[contains(.,'ACME Ltd')]").first.click()

    def click_time_project_info_projects_add_project_save_button(self):
        self.time_project_info_projects_add_project_save_button.click()

    def click_time_project_info_projects_trashbin_of_tobedeleted_item(self, customer_name):
        row = self.page.locator("div.oxd-table-card").filter(has_text=customer_name).first
        row.get_by_role("button").filter(has=self.page.locator("i.bi-trash")).click()
        self.page.wait_for_load_state("networkidle")

    def click_time_project_info_projects_delete_project_confirm_button(self):
        self.time_project_info_projects_delete_project_confirm_button.click()