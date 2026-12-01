# Copyright (c) 2026, Emeron Infospace and contributors
# For license information, please see license.txt

"""System notifications for projects, tasks and daily reports.

All notifications are Frappe Notification Logs, so they appear under the bell
icon with the unread count, update live, and link to the document.

* Task assigned   -> Frappe already notifies the assignee on every "Assign To";
                     ``enrich_assignment`` adds the project and due date to it
                     (adding a second notification would duplicate it).
* Task completed  -> the project's manager(s).
* Daily Report    -> the project's manager(s) when a report is created.

"Project manager" is the Project's *Project Manager* field; when that is empty,
every enabled user with the Projects Manager role is notified. Nobody is
notified about their own action.
"""

import frappe
from frappe import _
from frappe.utils import cstr, escape_html, formatdate, get_fullname

PROJECT_MANAGER_ROLE = "Projects Manager"


# --------------------------------------------------------------------------- #
# Recipients and sending
# --------------------------------------------------------------------------- #


def project_managers(project=None):
	"""Users to notify for a project: its Project Manager, else the Projects Manager role."""
	if project and frappe.get_meta("Project").has_field("custom_project_manager"):
		manager = frappe.db.get_value("Project", project, "custom_project_manager")
		if manager and frappe.db.get_value("User", manager, "enabled"):
			return [manager]

	role_users = frappe.get_all(
		"Has Role",
		filters={"role": PROJECT_MANAGER_ROLE, "parenttype": "User"},
		pluck="parent",
	)
	if not role_users:
		return []
	return frappe.get_all(
		"User",
		filters={"name": ["in", list(set(role_users))], "enabled": 1, "user_type": "System User"},
		pluck="name",
	)


def notify(users, doctype, name, subject, message=None, from_user=None):
	"""Create bell notifications (Notification Log, type Alert) for ``users``."""
	from frappe.desk.doctype.notification_log.notification_log import enqueue_create_notification

	from_user = from_user or frappe.session.user
	users = sorted({u for u in users or [] if u and u not in (from_user, "Guest", "Administrator")})
	if not users:
		return []
	enqueue_create_notification(
		users,
		{
			"type": "Alert",
			"document_type": doctype,
			"document_name": name,
			"subject": subject,
			"email_content": message or subject,
			"from_user": from_user,
		},
	)
	return users


def _b(text):
	return f"<b>{escape_html(cstr(text))}</b>"


def _project_label(project):
	if not project:
		return ""
	title = frappe.db.get_value("Project", project, "project_name") or project
	return title if title == project else f"{title} ({project})"


# --------------------------------------------------------------------------- #
# Task assigned: enrich Frappe's own assignment notification
# --------------------------------------------------------------------------- #


def enrich_assignment(doc, method=None):
	"""Notification Log before_insert: add project and due date to task assignments."""
	if doc.type != "Assignment" or doc.document_type != "Task" or not doc.document_name:
		return
	task = frappe.db.get_value(
		"Task", doc.document_name, ["subject", "project", "exp_end_date", "priority"], as_dict=True
	)
	if not task:
		return
	details = []
	if task.project:
		details.append(_("Project: {0}").format(_b(_project_label(task.project))))
	if task.exp_end_date:
		details.append(_("Due: {0}").format(_b(formatdate(task.exp_end_date))))
	if task.priority:
		details.append(_("Priority: {0}").format(_b(_(task.priority))))
	if details and " · ".join(details) not in cstr(doc.subject):
		doc.subject = f"{cstr(doc.subject)} · " + " · ".join(details)


# --------------------------------------------------------------------------- #
# Task completed
# --------------------------------------------------------------------------- #


def _became_completed(doc):
	if doc.status != "Completed":
		return False
	if hasattr(doc, "has_value_changed"):
		return doc.has_value_changed("status")
	before = doc.get_doc_before_save()
	return not before or before.status != "Completed"


def on_task_update(doc, method=None):
	"""Task on_update: tell the project manager(s) when a task is completed."""
	if not _became_completed(doc):
		return
	actor = frappe.session.user
	subject = _("{0} completed task {1}").format(_b(get_fullname(actor)), _b(doc.subject or doc.name))
	if doc.project:
		subject += " " + _("in project {0}").format(_b(_project_label(doc.project)))
	notify(project_managers(doc.project), "Task", doc.name, subject, from_user=actor)


# --------------------------------------------------------------------------- #
# Daily Report created
# --------------------------------------------------------------------------- #


def on_daily_report_insert(doc, method=None):
	"""Daily Report after_insert: tell the project manager(s) a report was submitted."""
	actor = frappe.session.user
	reporter = doc.get("reported_by") or actor
	subject = _("{0} submitted daily report {1} for {2}").format(
		_b(get_fullname(reporter)),
		_b(doc.name),
		_b(formatdate(doc.get("report_date"))),
	)
	if doc.get("project"):
		subject += " " + _("on project {0}").format(_b(_project_label(doc.project)))
	tasks = len({row.task for row in (doc.get("work_details") or []) if row.get("task")})
	if tasks:
		subject += " " + _("({0} tasks)").format(tasks)
	notify(project_managers(doc.get("project")), "Daily Report", doc.name, subject, from_user=actor)
