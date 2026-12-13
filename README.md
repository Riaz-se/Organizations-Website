# Alokito Pombaish Social Organization — Django Website

A responsive Django full-stack website with admin-managed content, Activities, Projects, Gallery, Committee, News, Contact, and Donation / CSR submission. The uploaded organization logo is included as the website logo and favicon.

## Requirements
- Windows 10/11
- Python 3.10 or newer (recommended: Python 3.12 or 3.13)
- Internet connection for installing packages and loading Bootstrap / Google Fonts CDN assets

## Quick setup (Windows)
1. Extract this ZIP to a normal folder (do not run it from inside the ZIP).
2. Open the extracted `alokito_pombaish_project` folder.
3. Double-click `setup_windows.bat`. It creates `myvenv`, installs requirements, creates the `organization` migration, and applies migrations.
4. When it finishes, open Command Prompt in this folder and run:

```bat
myvenv\Scripts\activate
python manage.py createsuperuser
python manage.py runserver
```

5. Open `http://127.0.0.1:8000/` for the website and `http://127.0.0.1:8000/admin/` for the admin panel.

### Manual setup (alternative)
```bat
py -m venv myvenv
myvenv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations organization
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Admin setup
Log in to `/admin/`, then create the Website Settings record and enter the organization's actual phone, email, address, social links, bKash/Nagad receiving numbers, and bank details. Add Activities, Projects, Gallery Items, Committee Members, and News Posts. In Committee Members, choose one of the three separate groups: Advisor, Executive Member, or Committee Member. Upload photos from the admin forms. Keep only one Website Settings record.

## Donation / CSR payment flow
The website supports two contribution types: Donation and CSR; payment methods: bKash, Nagad, and Bank Transfer. A visitor submits the amount and payment/reference information. The record is saved as **Pending verification**. An administrator verifies or rejects it in Django Admin. A PDF receipt is available only after verification.

**Payment limitation:** This is a manual payment-claim and verification workflow. It does not itself transfer money or automatically verify bKash/Nagad payments. Automatic payment requires an approved merchant account, gateway/API integration, credentials, webhook verification, and production testing. Never collect PIN, OTP, or wallet passwords.

## Deployment checklist
Before hosting publicly: set a strong `DJANGO_SECRET_KEY`; set `DJANGO_DEBUG=False`; set `DJANGO_ALLOWED_HOSTS` to your domain; configure HTTPS; use PostgreSQL for production; configure persistent media storage and static-file collection; configure backups; run `python manage.py check --deploy`; create a strong admin password; and test every page, form, upload, donation verification, and receipt download on the hosting server.

The included SQLite database is for local development only. Do not use it as the production database for a busy public website.

## Admin and visual refresh

The Django Admin now uses a responsive branded stylesheet at `static/admin/css/custom_admin.css` and the custom admin header template at `templates/admin/base_site.html`. The public website styling has additional responsive spacing, card hover states, focus states, subtle motion, and mobile refinements in `static/css/style.css`.

After replacing/updating static files on a deployed server, run `python manage.py collectstatic` and restart the application. During local development, restart `runserver` and hard-refresh the browser (Ctrl+F5) if cached CSS remains visible. No database migration is required for these visual/admin usability changes.
