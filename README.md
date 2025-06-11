# Insight Hub

Insight Hub is a Django-based web application featuring authentication, social login (Google & GitHub), and admin dashboard features. This guide walks you through setting it up for local development on **macOS** or **Windows**, with notes for deployment on **Render**.

---

## 🚀 Features

- Django Admin Panel
- Social Authentication (Google, GitHub)
- Environment Variable Support via `.env`
- SQLite for local development
- Ready for Render Deployment

---

## 📦 Prerequisites

- Python 3.11.2 or higher
- `virtualenv` installed globally
- SQLite3 (default on macOS and comes with Python on Windows)
- Git

---

## 🛠️ Local Setup (macOS & Windows)

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/insight-hub.git
cd insight-hub
```

### 2. Create and activate virtual environment

#### macOS:

```bash 
python3 -m venv venv
source venv/bin/activate
```

#### Windows:

```bash 
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup .env file

#### macOS:

```bash 
cp .env.example .env
```

#### Windows:

```bash 
copy .env.example .env
```

Fill in values like 'GOOGLE_CLIENT_ID', 'GOOGLE_CLIENT_SECRET', 'GITHUB_CLIENT_ID' and 'GITHUB_CLIENT_SECRET'

### 5. Apply migrations

```bash 
python manage.py migrate
```
The `db.sqlite3` file (your local database) is automatically created when you run this cmd

### 6. Create a superuser

```bash 
python manage.py createsuperuser
```
Follow prompts for username, email, and password.

### 7. Run the development server

```bash
python manage.py runserver
```

---

### ⚙️ Django Admin Configuration

#### ➤ Add Site

1. Go to [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin)
2. Navigate to **Sites**
3. Edit or create a new site:
   - **Domain name**: `127.0.0.1:8000`
   - **Name**: `Local Dev`

---

#### ➤ Add Social Applications

1. Go to **Social Applications** in the Django admin
2. Add a new app for each provider:
   - **Provider**: Google / GitHub
   - **Name**: `Google Login`, `GitHub Login`
   - **Client ID & Secret Key**: from your developer console
   - **Sites**: Select the site you created (`Local Dev`)

---

### 📁 Create Media Directories

Run the following to create required folders:

#### macOS:

```bash 
mkdir -p media/csv_files media/qr_codes
```

#### Windows:

```bash 
mkdir media\csv_files media\qr_codes
```

---

### 🤝 Contribution

Feel free to fork and contribute via Pull Requests.