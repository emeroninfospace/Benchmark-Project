import frappe


def execute():
	"""Daily Report no longer has the "Tasks Worked On" multi-select.

	Tasks selected there that have no Work Details row yet are copied into Work
	Details (description = task subject) so nothing is lost; then the old child
	doctype "Daily Report Task" and its table are removed.
	"""
	if frappe.db.table_exists("Daily Report Task"):
		rows = frappe.db.sql(
			"""
			select drt.parent, drt.task
			from `tabDaily Report Task` drt
			where drt.parenttype = 'Daily Report' and ifnull(drt.task, '') != ''
				and not exists (
					select 1 from `tabDaily Report Item` dri
					where dri.parent = drt.parent and dri.parenttype = 'Daily Report' and dri.task = drt.task
				)
			order by drt.parent, drt.idx
			""",
			as_dict=True,
		)
		for row in rows:
			idx = (
				frappe.db.sql(
					"select max(idx) from `tabDaily Report Item` where parent = %s and parenttype = 'Daily Report'",
					row.parent,
				)[0][0]
				or 0
			)
			subject = frappe.db.get_value("Task", row.task, "subject") or row.task
			frappe.get_doc(
				{
					"doctype": "Daily Report Item",
					"parent": row.parent,
					"parenttype": "Daily Report",
					"parentfield": "work_details",
					"idx": idx + 1,
					"task": row.task,
					"description": subject,
				}
			).db_insert()

	if frappe.db.exists("DocType", "Daily Report Task"):
		frappe.delete_doc("DocType", "Daily Report Task", force=True, ignore_missing=True)
