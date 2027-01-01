class URLsPage:

    def __init__(self, page):
        self.page = page

    ##############################################################################################################
    # Admin
    def go_to_admin_configuration_modules_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewModules", timeout=35000)

    def go_to_admin_configuration_localization_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/localization", timeout=35000)

    def go_to_admin_configuration_email_configuration_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/listMailConfiguration", timeout=35000)

    def go_to_admin_qualifications_add_skill_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveSkills", timeout=35000)

    def go_to_admin_add_job_title_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveJobTitle", timeout=35000)

    def go_to_admin_employment_status_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/employmentStatus", timeout=35000)

    def go_to_admin_add_employment_status_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveEmploymentStatus", timeout=35000)

    def go_to_admin_job_titles_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewJobTitleList", timeout=35000)

    def go_to_admin_configuration_pay_grades_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewPayGrades", timeout=35000)

    def go_to_admin_job_categories_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/jobCategory", timeout=35000)

    def go_to_admin_work_shifts_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/workShift", timeout=35000)

    def go_to_admin_organization_locations_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewLocations", timeout=35000)

    def go_to_admin_user_management_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers", timeout=35000)

    def go_to_admin_qualifications_education_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewEducation", timeout=35000)

    def go_to_admin_qualifications_memberships_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/membership", timeout=35000)

    def go_to_admin_qualifications_languages_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewLanguages", timeout=35000)
    ##############################################################################################################

    # PIM
    def go_to_pim_add_employee_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/addEmployee", timeout=35000)

    def go_to_pim_employee_information_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList", timeout=35000)

    # Recruitment
    def go_to_recruitment_vacancies_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/recruitment/viewJobVacancy", timeout=35000)

    # My Info
    def go_to_myinfo_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewPersonalDetails/empNumber/7", timeout=35000)

    def go_to_myinfo_salary_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewSalaryList/empNumber/7", timeout=35000)

    def go_to_myinfo_qualifications_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewQualifications/empNumber/7", timeout=35000)
    
    def go_to_myinfo_memberships_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewMemberships/empNumber/7", timeout=35000)

    # Performance
    def go_to_performance_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/performance/searchEvaluatePerformanceReview", timeout=35000)

    # Time
    def go_to_time_employee_timesheet_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/time/viewEmployeeTimesheet", timeout=35000)

    def go_to_time_project_info_customers_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/time/viewCustomers", timeout=35000)
    ##############################################################################################################
    # Claim
    def go_to_claim_configuration_events_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/claim/viewEvents", timeout=35000)

    def go_to_claim_employee_claims_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/claim/viewAssignClaim", timeout=35000)
    ##############################################################################################################

    # Buzz
    def go_to_buzz_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/buzz/viewBuzz", timeout=35000)

