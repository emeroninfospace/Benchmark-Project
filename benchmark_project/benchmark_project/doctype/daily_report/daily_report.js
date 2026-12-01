// Copyright (c) 2026, Emeron Infospace and contributors
// For license information, please see license.txt

const DR_TASK_STATUSES = ["Open", "Working", "Pending Review", "Overdue", "Completed"];

frappe.ui.form.on("Daily Report", {
	setup(frm) {
		// Work Details tasks are limited to the selected project.
		frm.set_query("task", "work_details", () => ({
			filters: {
				project: frm.doc.project || "__none__",
				status: ["in", DR_TASK_STATUSES],
			},
		}));
	},

	refresh(frm) {
		if (frm.doc.docstatus === 0 && frm.doc.project) {
			frm.add_custom_button(__("Add my open tasks"), () => add_my_open_tasks(frm));
		}
		frm.set_intro(frm.doc.project ? "" : __("Choose a project first; tasks are limited to that project."), "blue");
	},

	project(frm) {
		if ((frm.doc.work_details || []).some((r) => r.task)) {
			(frm.doc.work_details || []).forEach((r) => (r.task = null));
			frm.refresh_field("work_details");
			frappe.show_alert({ message: __("Tasks cleared for the new project"), indicator: "orange" });
		}
		frm.trigger("refresh");
	},
});

/** Add a Work Details row for each of my open tasks in the project that has no row yet. */
function add_my_open_tasks(frm) {
	frappe
		.xcall("benchmark_project.benchmark_project.doctype.daily_report.daily_report.get_my_open_tasks", {
			project: frm.doc.project,
		})
		.then((tasks) => {
			const have = new Set((frm.doc.work_details || []).map((r) => r.task).filter(Boolean));
			const added = (tasks || []).filter((t) => !have.has(t));
			added.forEach((task) => frm.add_child("work_details", { task }));
			frm.refresh_field("work_details");
			frappe.show_alert({
				message: added.length
					? __("{0} row(s) added. Fill in the description for each.", [added.length])
					: __("No more open tasks assigned to you"),
				indicator: added.length ? "green" : "blue",
			});
		});
}
