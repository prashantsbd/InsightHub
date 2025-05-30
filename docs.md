# 📘 InsightHub Documentation 


# Accounts Module

## Overview

The `accounts` module handles user authentication and registration using Django's default `User` model. It supports:

- Standard registration/login via username and password.
- Social authentication using **Google** and **GitHub** via `django-allauth`.
- Dynamic access control to **private dashboards** shared via link or QR.

---

## 🔐 User Model

We use Django’s built-in `User` model from `django.contrib.auth.models`.

No custom fields are added to keep things simple and compatible with third-party packages like `allauth`.

---

## 🧠 Why OAuth + Signal Logic?

Imagine this scenario:
- Alice shares a **private dashboard** link with Bob (non-logged-in).
- Bob scans the QR and is taken to `/dashboard/123`, but he’s not allowed yet.
- Bob is redirected to **login** (or **register**).
- If Bob uses **Google/GitHub login**, OAuth redirects him to the dashboard — but by default, he won’t have access!

To fix this, we store the `dashboard_id` in the session and use a **signal** to grant access after login.

---

## ✅ Views

### `register_api(request)`

Registers a new user.

```python
@require_POST
def register_api(request):
    ...
```

**Key Steps:**
- Takes `fname`, `lname`, `username`, `email`, `password`, and optional `dashboard_id` in the POST body.
- Validates for unique username.
- Creates the user and logs them in.
- If `dashboard_id` is passed:
  - Adds the new user to `dashboard.allowed_users`.
  - Redirects them directly to the dashboard.

**Design Decision:**  
Allowing `dashboard_id` during registration supports seamless access to shared dashboards for first-time users.

---

### `login_api(request)`

Logs in a user.

```python
@require_POST
def login_api(request):
    ...
```

**Key Steps:**
- Authenticates using `username` and `password`.
- If valid:
  - Logs in the user.
  - If `dashboard_id` is passed, adds them to the dashboard’s allowed viewers.
  - Redirects accordingly.

**Design Decision:**  
Allows a user who receives a dashboard link to be added to it on login without manual intervention.

---

## 🔔 Signals

### `handle_dashboard_invite` in signals.py

```python
@receiver(user_logged_in)
def handle_dashboard_invite(sender, request, user, **kwargs):
    ...
```

**Trigger:**  
Runs after **OAuth login** using `django-allauth`.

**Logic:**
- Looks for a `dashboard_id` stored in `request.session`.
- Adds the user to `dashboard.allowed_users` if the dashboard exists.

**Why this is necessary:**  
OAuth logins do not hit your `login_api` or `register_api` views. This signal ensures that **even social logins** allow users to access the dashboard they were invited to.

---

## ⚙️ Settings

### Authentication Settings

```python
SOCIALACCOUNT_AUTO_SIGNUP = True
ACCOUNT_EMAIL_VERIFICATION = "none"
ACCOUNT_LOGIN_METHODS = {'username'}
ACCOUNT_SIGNUP_FIELDS = ['username*','email']
```

- **Auto signup** enables seamless registration using social login.
- **Email verification disabled** to simplify flow.
- **Username login only** ensures predictable auth logic.
- Signup fields are reduced to keep things user-friendly.

### Social Providers
These settings enable secure and production-ready Google and GitHub OAuth.

---

## 🧭 Flow Summary

```text
1. User receives a private dashboard link (e.g. via QR).
2. If not logged in, redirected to login/signup (with ?next=/dashboard/123).
3. On successful login (standard or social):
   - Signal checks for `dashboard_id` in session.
   - If found, adds the user to the `allowed_users` of that dashboard.
   - User is redirected to the dashboard they wanted to view.
```

---


## 📊 Dashboard

The Dashboard module allows users to create, view, share, and interact with dashboards containing visualized data. Each dashboard can be public or private and supports likes and QR code generation.

---

### 📦 Model: `Dashboard`

- `id`: UUID because it's longer and hard for other users to navigate.
- `user`: ForeignKey to the dashboard owner (`User`). Required.
- `title`: Dashboard title. Required.
- `description`: Optional text description.
- `is_public`: If `True`, the dashboard is accessible to everyone.
- `allowed_users`: Users who can access a private dashboard (ManyToMany).
- `likes`: Users who liked the dashboard (ManyToMany).
- `created_at` / `updated_at`: Timestamps for creation and update.

**Helper Methods:**
- `__str__()`: Returns the dashboard title.
- `number_of_likes()`: Returns the number of likes as a string. If `0`, returns empty string.

---

### ➕ Create Dashboard (`POST /create_dashboard/`)

- **Access**: Authenticated users only.
- **Payload**: `title`, `description` (optional), `is_public`.
- **Process**:
  - Creates a `Dashboard` object.
  - Generates a QR code pointing to the dashboard URL.
  - Returns a JSON response with success status and redirect URL.

---

### ❤️ Like/Unlike Dashboard (`POST /like_dashboard/`)

- **Access**: Authenticated users only.
- **Payload**: `dashboard_id`
- **Behavior**:
  - If already liked, removes the like.
  - If not liked, adds the like.
- **Response**:
  - `new_number_of_likes`
  - `is_liked` (bool)

---

### 👁️ View Dashboard (`GET /dashboard/<id>/`)

- **Public Dashboard**:
  - Anyone can view.
- **Private Dashboard**:
  - Only owner or users in `allowed_users` can view.
  - If unauthenticated:
    - User is redirected to login.
    - `dashboard_id` is stored in session for post-login access.

- **Context Variables**:
  - `dashboard`: The `Dashboard` object.
  - `combined`: List of charts and their data (`zip(chart_objs, chart_data)`).
  - `is_liked`: Whether the logged-in user has liked the dashboard.

---

### 🖨️ QR Code Generator

- Generates a PNG QR code with the full dashboard URL.
- Saved at: `MEDIA_ROOT/qr_codes/dashboard_<uuid>.png`

---

### 🔗 Post-login Signal

- On successful login, if `dashboard_id` was stored in session:
  - The logged-in user is added to `allowed_users` of that dashboard.
  - Useful for private dashboards shared via link before authentication.

---
## 📈 Charts & 📂 CSV Uploads

Charts represent data visualizations linked to a dashboard. Each chart uses a CSV file as a data source and supports common chart types (line, bar, pie). Users upload CSVs, configure chart fields, and render charts accordingly.

---

### 📦 Model: `Chart`

- **Fields**:
  - `dashboard`: ForeignKey to parent `Dashboard`.
  - `chart_type`: One of `line`, `bar`, or `pie`.
  - `title`: Title of the chart.
  - `description`: Optional text.
  - `x_column`, `y_column`: Column names from CSV used as chart axes.
  - `operation`: Optional aggregation operation (e.g., `sum`, `mean`).

- **Methods**:
  - `get_chart_data()`: Reads linked CSV and generates data using `chart_function_map`.
  - `get_chart_options()`: Returns list of all and numeric columns from CSV for frontend use.

---

### 📦 Model: `CSVFile`

- **Fields**:
  - `chart`: One-to-one link to `Chart`.
  - `file_path`: Actual uploaded `.csv` file.
  - `uploaded_at`: Timestamp.

- **Upload Path**: Stored under `csv_files/` with a unique UUID-based filename.

---

### 📤 Upload CSV (Analyze Only)

**Endpoint**: `POST /upload_csv/`  
**Access**: Authenticated users only  
**Payload**: `main_file` (must be a `.csv`)  
**Process**:
  - Validates file type.
  - Saves to temporary location.
  - Analyzes:
    - Column types
    - Sample values
    - Numeric stats (min, max, mean)
    - Detects datetimes
  - Deletes temp file.
  
**Response**: JSON with structure:
```json
{
  "success": true,
    "numeric": ["column1", "column2"],
  "data": {
    "columns": {
      "column_name": {
     .....
```

---

### ➕ Create Chart (`POST /create_chart/<dashboard_id>/`)

- **Access**: Dashboard owner only.
- **Payload**: FormData with:
  - `main_file`: `.csv` file
  - `title`, `description`
  - `chart_type`: `"line"`, `"bar"`, `"pie"`
  - `x_column`, `y_column`, `operation` (optional)
  
- **Process**:
  - Validates dashboard ownership.
  - Creates a `Chart` instance.
  - Uploads and links the CSV file.
  - Redirects to the dashboard on success.

---

### 🧠 Chart Rendering Logic

- Backend chart generation uses:
  - `chart_function_map`: A dict mapping chart types to rendering functions.
  - For pie charts: only `x_column` is required.
  - For line/bar: both `x_column` and `y_column` are needed, optionally with an `operation`.

---


## Chart Data Generation Functions -utils/chart_utils.py

This section explains the internal functions responsible for preparing data for charts before rendering. The functions take a pandas DataFrame and chart parameters, then return structured data ready for frontend chart libraries.

---

### 1. `_stringify_counts(counts, x_column, chart_type)`

```python
def _stringify_counts(counts, x_column, chart_type):
    return {
        "labels": [str(label) for label in counts.index.tolist()],
.....
````

* **Purpose:**
  Converts a pandas Series (typically result of grouping or value counts) into a dictionary format usable by chart rendering components.

* **Parameters:**

  * `counts`: pandas Series where the index is the label and values are the counts or aggregated values.
  * `x_column`: The name of the column represented on the x-axis or the label of the data.
  * `chart_type`: String indicating chart type (e.g., `"line"`, `"bar"`, `"pie"`).

* **Returns:**
  A dictionary with:

  * `"labels"`: List of labels as strings.
  * `"data"`: List of numeric data corresponding to each label.
  * `"type"`: Chart type passed in.
  * `"column"`: The label for the data column (could be e.g., `"Count"`, `"Total sales"`, etc.).

---

### 2. `generate_grouped_chart(df, x_column, chart_type, y_column=None, operation="sum")`

```python
def generate_grouped_chart(df, x_column, chart_type, y_column=None, operation="sum"):
    if y_column != "None" and y_column != "" and y_column is not None:
.....
```

* **Purpose:**
  Generates data for line, bar, or scatter charts by grouping the DataFrame on `x_column` and aggregating `y_column` using the specified operation.

* **Parameters:**

  * `df`: pandas DataFrame containing the raw data.
  * `x_column`: Column to group by (usually categories or time).
  * `chart_type`: Chart type string (`"line"`, `"bar"`, `"scatter"`).
  * `y_column`: (Optional) Column to aggregate. If `None` or empty, will count occurrences instead.
  * `operation`: Aggregation operation, `"sum"` (default) or `"avg"` for average.

* **Logic:**

  * If `y_column` exists and is valid:

    * Groups data by `x_column`.
    * Aggregates `y_column` by sum or average.
    * Sets label prefix (`"Total "` or `"Average "`).
  * Otherwise, counts how many times each unique value of `x_column` appears.

* **Returns:**
  Calls `_stringify_counts` to return the data as a dictionary.

---

### 3. `generate_pie_chart(df, x_column, y_column=None)`

```python
def generate_pie_chart(df, x_column, y_column=None):
    counts = df[x_column].value_counts()
    return _stringify_counts(counts, "Count", "pie")
```

* **Purpose:**
  Generates data for pie charts by counting occurrences of each unique value in `x_column`.

* **Parameters:**

  * `df`: pandas DataFrame.
  * `x_column`: Column to count values for.
  * `y_column`: Ignored for pie charts.

* **Returns:**
  A dictionary with labels and counts formatted for pie chart rendering.

---

### 4. `chart_function_map`

```python
chart_function_map = {
    "line": lambda df, x, y=None, op="sum": generate_grouped_chart(df, x, "line", y, op),
    "bar": lambda df, x, y=None, op="sum": generate_grouped_chart(df, x, "bar", y, op),
    "scatter": lambda df, x, y=None, op="sum": generate_grouped_chart(df, x, "scatter", y, op),
    "pie": generate_pie_chart,  # Pie chart does not require y_column or operation
}
```

* **Purpose:**
  Maps chart type strings to the appropriate data generation function.

* **Usage:**
  Called like:

  ```python
  chart_data = chart_function_map[chart_type](df, x_column, y_column, operation)
  ```

* **Note:**

  * For `"pie"`, only `df` and `x_column` are used.
  * For others, `y_column` and `operation` are optionally passed.

---

### Summary

* These functions transform raw CSV data loaded into pandas DataFrames into structured, labeled datasets.
* They abstract aggregation and counting logic specific to chart types.
* Output dictionaries contain keys `"labels"`, `"data"`, `"type"`, and `"column"`, standardized for frontend chart rendering.
* `chart_function_map` enables easy extension for new chart types by plugging in new functions.

---

### Why is only Numeric Data Used for `y_column` in Charts?

In the chart generation logic, the `y_column` is intended to represent quantitative values that can be aggregated or measured, such as sums or averages. These operations **only make sense on numeric data**.

Here’s why:

- **Aggregation (Sum/Average) Requires Numeric Values:**  
  Operations like `sum()` and `mean()` work only on numeric columns. If the column contains strings or categorical data, these operations are undefined or meaningless.

- **Charts Visualize Quantitative Relationships:**  
  For charts like line, bar, or scatter plots, the y-axis typically shows a numeric measure — e.g., sales amount, count, temperature, etc. Using non-numeric data here would break the visualization logic.

- **Value Counting for Categorical Data is Done on X-axis:**  
  If there’s no valid numeric `y_column`, the logic defaults to counting occurrences of categories in the `x_column` (which can be categorical/non-numeric). This still produces meaningful data (frequencies) for charts like bar or pie charts.

---

**In short:**  
Only numeric columns can be aggregated meaningfully for `y_column` in charts. Non-numeric data cannot be summed or averaged, so we restrict `y_column` to numeric types to keep the chart data valid and consistent.

If you need to use non-numeric data, the current logic treats it as categorical counts on the x-axis instead.

---

## Chart Rendering with Chart.js in the Template

This section of the template is responsible for displaying each chart using **Chart.js**, a popular JavaScript charting library. Here’s a detailed breakdown of how it works:

---

#### Loop Through Charts

```django
{% for chart, data in combined %}
````

* The template loops over a list called `combined`, which contains pairs of `chart` objects and their corresponding preprocessed `data`.
* Each iteration renders one chart block.

---

#### Chart Container Structure

* Each chart is wrapped inside a flex container with styling and spacing for a clean UI.
* The top section shows the chart title and, if the logged-in user owns the dashboard, buttons to edit or delete the chart.

---

#### Chart Canvas Element

```html
<canvas id="chart{{ forloop.counter }}"></canvas>
```

* A unique `<canvas>` element is created for each chart, using the loop counter to generate a unique `id`.
* This canvas is where Chart.js draws the chart.

---

#### Chart.js Initialization Script

```js
<script>
  const ctx{{ forloop.counter }} = document.getElementById("chart{{ forloop.counter }}").getContext("2d");
  new Chart(ctx{{ forloop.counter }}, {
    type: "{{ data.data.type }}",
    data: {
      labels: {{ data.data.labels|safe }},
      datasets: [{
        label: "{{ data.data.column }}",
        data: {{ data.data.data|safe }},
     ........
```

* **Context Retrieval:** The script gets the canvas context for the current chart using its unique ID.
* **Chart Creation:** A new Chart instance is created with the following key options:

  * `type`: The chart type (line, bar, pie, etc.) dynamically set from the backend data.
  * `data`:

    * `labels`: An array of labels for the x-axis or pie slices, directly injected from Django context.
    * `datasets`: An array with one dataset object:

      * `label`: The name of the data column displayed in the chart legend/tooltips.
      * `data`: The numeric data points corresponding to the labels.
      * `backgroundColor` and `borderColor`: Predefined colors for chart elements to give consistent styling.
      * `borderWidth`: Thickness of chart borders.

---

## Architecture
```
User logs in
   ↓
User creates Dashboard
   ↓
Dashboard is sharable
   └──> Sharing Logic (visibility control: owner, public, etc.)
   ↓
User creates multiple Charts inside a Dashboard
   ↓
User uploads CSV file (linked one-to-one with Chart model)
   └──> CSV model <—— one-to-one ——> Chart model
   ↓
Backend reads CSV
   ↓
Backend extracts:
   ├── all columns (for x-column choices)
   └── numeric columns only (for y-column choices)
   ↓
Frontend form updates dynamically
   └── Two select fields shown:
       ├── x-column (required)
       └── y-column (optional, numeric only)
            └── with aggregation option: SUM / AVERAGE
   ↓
User submits chart creation form
   ↓
Chart model saved in database
   ↓
User is redirected to Dashboard view
   ↓
Backend processes CSV again:
   └── Converts to pandas DataFrame
       ├── If y-col is empty → counts x-col values
       └── If y-col is given → groups by x-col, then SUM or AVERAGE of y-col
   ↓
Backend returns:
   ├── labels (x values)
   ├── data (y values)
   └── chart_type (e.g. bar, pie, line)
   ↓
Frontend dashboard page
   └── Jinja loop through all charts in dashboard
        └── Injects Chart.js code:
            ├── chart type
            ├── labels
            └── data

```
