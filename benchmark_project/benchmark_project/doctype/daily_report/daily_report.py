# Copyright (c) 2026, Emeron Infospace and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class DailyReport(Document):
	def validate(self):
		if not self.reported_by:
			self.reported_by = frappe.session.user
		if self.project and not self.company:
			self.company = frappe.db.get_value("Project", self.project, "company")
		self.validate_tasks_in_project()

	def task_names(self):
		"""Distinct tasks reported in the Work Details table."""
		return {row.task for row in self.work_details if row.task}

	def validate_tasks_in_project(self):
		names = self.task_names()
		if not names or not self.project:
			return
		task_projects = dict(
			frappe.get_all(
				"Task", filters={"name": ["in", list(names)]}, fields=["name", "project"], as_list=True
			)
		)
		wrong = sorted(t for t in names if task_projects.get(t) != self.project)
		if wrong:
			frappe.throw(
				_("These tasks do not belong to project {0}: {1}").format(
					frappe.bold(self.project), ", ".join(frappe.bold(t) for t in wrong)
				),
				title=_("Task not in project"),
			)


@frappe.whitelist()
def get_my_open_tasks(project):
	"""Open tasks of ``project`` assigned to (or created by) the current user."""
	user = frappe.session.user
	filters = {"project": project, "status": ["in", ["Open", "Working", "Pending Review", "Overdue"]]}
	assigned = frappe.get_list("Task", filters={**filters, "_assign": ["like", f'%"{user}"%']}, pluck="name")
	owned = frappe.get_list("Task", filters={**filters, "owner": user}, pluck="name")
	return sorted(set(assigned) | set(owned))
