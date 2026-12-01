### Benchmark Project

Benchmark Project

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch develop
bench install-app benchmark_project
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/benchmark_project
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### CI

This app can use GitHub Actions for CI. The following workflows are configured:

- CI: Installs this app and runs unit tests on every push to `develop` branch.
- Linters: Runs [Frappe Semgrep Rules](https://github.com/frappe/semgrep-rules) and [pip-audit](https://pypi.org/project/pip-audit/) on every pull request.


### License

mit

### Dashboards

Three workspaces ship with the app, each topped by a live dashboard (a Custom HTML Block):

| Workspace | Block | Data endpoint |
|---|---|---|
| Accounting Dashboard | Accounting Overview | `benchmark_project.api.dashboard.get_accounting_dashboard` |
| Sales Dashboard | Sales Overview | `benchmark_project.api.dashboard.get_sales_dashboard` |
| Project Dashboard | Project Overview | `benchmark_project.api.dashboard.get_project_dashboard` |

Charts and styling live in `public/js/benchmark_dashboards.bundle.js` (built and minified by `bench build`), loaded on demand by the dashboard blocks (not on every desk page). Responses are cached per user for 2 minutes; the refresh button fetches fresh data. All queries go through `frappe.get_list`, so role and user permissions apply; a card the user can't read shows a "no access" state. After pulling, run `bench migrate` (syncs the workspaces and HTML-block fixtures) and `bench build --app benchmark_project`.

### Letter head

The app installs the **Benchmark Building Contracting** Letter Head (header and footer artwork in `public/images/letterhead/`) and uses it for every print format of every doctype:

- `benchmark_project/letterhead.py` (hooked as `pdf_body_html`) adds the header when a format ignores letter heads, repeats the footer on every PDF page, sets PDF margins for the artwork and prints a faint logo watermark. It only acts when this letter head is selected; "No Letterhead" or another letter head prints unchanged.
- The patch `set_benchmark_letter_head` (runs once on `bench migrate`) makes it the default and every Company's default letter head, turns on *Repeat Header and Footer* in Print Settings, and points existing documents that stored another letter head at it.

Replace the PNGs with higher-resolution artwork (same file names) for sharper printing.

### Notifications and Daily Reports

All notifications are bell notifications (Notification Log) with the unread count:

- **Task assigned:** Frappe notifies the assignee on every *Assign To*; the app adds the project, due date and priority to that notification.
- **Task completed:** the project's manager is notified.
- **Daily Report created:** the project's manager is notified.

The project's manager is the new *Project Manager* field on Project; if it is empty, all enabled users with the *Projects Manager* role are notified. Nobody is notified about their own action.

**Daily Report** (Supervisor, Projects User and Projects Manager): reported by, date, project, a Work Details table (task of the project, description, attachment; *Add my open tasks* fills it), plus a description and an attachment outside the table. The *Daily Report* shortcuts on the Project Dashboard and Benchmark workspaces show today's count.
