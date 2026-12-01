// Copyright (c) 2026, Emeron Infospace and contributors
// For license information, please see license.txt

const DR_OPEN_TASK_STATUSES = ["Open", "Working", "Pending Review", "Overdue", "Completed"];

function dr_task_query(frm) {
	return {
		filters: {
			project: frm.doc.project || "__none__",
			status: ["in", DR_OPEN_TASK_STATUSES],
		},
	};
}

frappe.ui.form.on("Daily Report", {
	setup(frm) {
		// Tasks are limited to the selected project.
		// "tasks" is a Table MultiSelect (no grid): its query is set on the field itself.
		frm.set_query("tasks", () => dr_task_query(frm));
		// "work_details" is a normal child table: query on its "task" column.
		frm.set_query("task", "work_details", () => dr_task_query(frm));
	},

	refresh(frm) {
		if (frm.doc.docstatus === 0 && frm.doc.project) {
			frm.add_custom_button(__("Add my open tasks"), () => add_my_open_tasks(frm));
			frm.add_custom_button(__("Add work rows for selected tasks"), () => add_work_rows(frm));
		}
		if (!frm.doc.project) {
			frm.set_intro(__("Choose a project first; tasks are limited to that project."), "blue");
		} else {
			frm.set_intro("");
		}
	},

	project(frm) {
		const stale = (frm.doc.tasks || []).length || (frm.doc.work_details || []).some((r) => r.task);
		if (stale) {
			frm.clear_table("tasks");
			(frm.doc.work_details || []).forEach((r) => (r.task = null));
			frm.refresh_field("tasks");
			frm.refresh_field("work_details");
			frappe.show_alert({ message: __("Tasks cleared for the new project"), indicator: "orange" });
		}
		frm.trigger("refresh");
	},
});

function add_my_open_tasks(frm) {
	frappe
		.xcall("benchmark_project.benchmark_project.doctype.daily_report.daily_report.get_my_open_tasks", {
			project: frm.doc.project,
		})
		.then((tasks) => {
			const have = new Set((frm.doc.tasks || []).map((r) => r.task));
			const added = (tasks || []).filter((t) => !have.has(t));
			added.forEach((task) => frm.add_child("tasks", { task }));
			frm.refresh_field("tasks");
			frappe.show_alert({
				message: added.length ? __("{0} task(s) added", [added.length]) : __("No more open tasks assigned to you"),
				indicator: added.length ? "green" : "blue",
			});
		});
}

function add_work_rows(frm) {
	const described = new Set((frm.doc.work_details || []).map((r) => r.task).filter(Boolean));
	const todo = (frm.doc.tasks || []).map((r) => r.task).filter((t) => t && !described.has(t));
	todo.forEach((task) => frm.add_child("work_details", { task }));
	frm.refresh_field("work_details");
	frappe.show_alert({
		message: todo.length ? __("{0} row(s) added. Fill in the description for each.", [todo.length]) : __("Every selected task already has a row"),
		indicator: todo.length ? "green" : "blue",
	});
}
