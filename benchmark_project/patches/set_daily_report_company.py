import frappe


def execute():
	"""Fill Daily Report.company from its project (the field is new and indexed)."""
	frappe.db.sql(
		"""
		update `tabDaily Report` dr
		join `tabProject` p on p.name = dr.project
		set dr.company = p.company
		where ifnull(dr.company, '') = ''
		"""
	)
