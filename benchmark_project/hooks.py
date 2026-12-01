app_name = "benchmark_project"
app_title = "Benchmark Project"
app_publisher = "Emeron Infospace"
app_description = "Benchmark Project"
app_email = "info@emeron.io"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "benchmark_project",
# 		"logo": "/assets/benchmark_project/logo.png",
# 		"title": "Benchmark Project",
# 		"route": "/benchmark_project",
# 		"has_permission": "benchmark_project.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/benchmark_project/css/benchmark_project.css"
# app_include_js = "/assets/benchmark_project/js/benchmark_project.js"

# include js, css files in header of web template
# web_include_css = "/assets/benchmark_project/css/benchmark_project.css"
# web_include_js = "/assets/benchmark_project/js/benchmark_project.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "benchmark_project/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {"Quotation" : "public/js/quotation.js",
              "Project": "public/js/project.js",
              "Material Request": "public/js/material_request.js",
              "Task": "public/js/task.js",
              "Lead": "public/js/lead.js"
              }

override_doctype_class = {
    "Quotation": "benchmark_project.events.quotation.CustomQuotation"
}

doctype_list_js = {
    'Project': 'public/js/project_list.js',
    'Lead': 'public/js/lead_list.js'
}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "benchmark_project/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "benchmark_project.utils.jinja_methods",
# 	"filters": "benchmark_project.utils.jinja_filters"
# }

# Installation
# ------------

after_install="benchmark_project.setup.after_install"
before_uninstall="benchmark_project.setup.before_uninstall"

# Uninstallation
# ------------

# before_uninstall = "benchmark_project.uninstall.before_uninstall"
# after_uninstall = "benchmark_project.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "benchmark_project.utils.before_app_install"
# after_app_install = "benchmark_project.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "benchmark_project.utils.before_app_uninstall"
# after_app_uninstall = "benchmark_project.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "benchmark_project.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

permission_query_conditions = {
    "Task": "benchmark_project.benchmark_project.permissions.task_permission.get_permission_query_conditions"
}

# has_permission = {
#     "Task": "benchmark_project.benchmark_project.permissions.task_permission.has_permission"
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }
doc_events = {
    "Sales Invoice": {
        "on_submit": "benchmark_project.events.sales_invoice.on_submit",
        "on_cancel": "benchmark_project.events.sales_invoice.on_cancel"
    },
    "Task": {
        "on_update": [
            "benchmark_project.events.task.update_parent_task_progress",
            "benchmark_project.notifications.on_task_update"
        ]
    },
    "Daily Report": {
        "after_insert": "benchmark_project.notifications.on_daily_report_insert"
    },
    "Notification Log": {
        "before_insert": "benchmark_project.notifications.enrich_assignment"
    },
    "Site Visit": {
        "on_submit": "benchmark_project.events.lead.on_site_visit_submit"
    },
    "Bill of Quantity": {
        "on_submit": "benchmark_project.events.lead.on_boq_submit"
    },
}

app_include_js = [
    "/assets/benchmark_project/js/project_calendar.js",
    "/assets/benchmark_project/js/workspace_supervisor.js"
]

# Apply the Benchmark letter head (header, footer on every page, PDF margins,
# watermark) to every print format of every doctype.
pdf_body_html = ["benchmark_project.letterhead.pdf_body_html"]

fixtures = [
    {
        "dt": "Custom HTML Block",
        "filters": [
            ["name", "in", [
                "Task Dashboard",
                "Accounting Overview",
                "Sales Overview",
                "Project Overview"
            ]]
        ]
    },
    {
        "dt": "Letter Head",
        "filters": [["name", "in", ["Benchmark Building Contracting"]]]
    }
]


# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"benchmark_project.tasks.all"
# 	],
# 	"daily": [
# 		"benchmark_project.tasks.daily"
# 	],
# 	"hourly": [
# 		"benchmark_project.tasks.hourly"
# 	],
# 	"weekly": [
# 		"benchmark_project.tasks.weekly"
# 	],
# 	"monthly": [
# 		"benchmark_project.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "benchmark_project.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "benchmark_project.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
override_doctype_dashboards = {
	"Quotation": "benchmark_project.events.quotation_dashboard.get_dashboard_data"
}

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["benchmark_project.utils.before_request"]
# after_request = ["benchmark_project.utils.after_request"]

# Job Events
# ----------
# before_job = ["benchmark_project.utils.before_job"]
# after_job = ["benchmark_project.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"benchmark_project.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

