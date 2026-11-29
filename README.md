# Bewakoof Store — Django Mini Project

**Student name:** ____________________  
**Roll number / section:** ____________________

> An independent academic project inspired by the general shopping layout and category flow of Bewakoof.com. It is not the official Bewakoof website and is not affiliated with Bewakoof. Original text and locally created illustration are used.

## Project objective
Build a connected, multi-page fashion storefront with Django templates, URL routing, static styling, validated forms and real Django authentication.

## Features
- Home page with promotional hero, category links and featured styles.
- Product catalogue with category filters and product search.
- Product detail pages linked from cards, related products and an in-session shopping bag.
- Offers and About pages.
- Django signup/login/logout using Django's password hashing and session authentication.
- Server-side required-field, password match and password-strength validation via Django forms; CSRF protection on POST forms.
- Shared responsive header and footer across pages.
- Product examples are generated automatically in the local database the first time a catalogue page is opened.

Checkout is intentionally a non-operative demo control; no payment or order processing is implemented.

## Technologies
Python, Django, SQLite for local development, PostgreSQL for Vercel, Django templates, HTML, CSS, SVG.

## Deploy online with Vercel
Follow the beginner-friendly steps in [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md). Vercel requires the extracted source in a GitHub repository; it does not deploy the ZIP itself. Persistent signup/login data uses PostgreSQL through the `DATABASE_URL` environment variable.

## Run locally
Use Python 3.10 or newer.

```bash
cd bewakoof_store
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open **http://127.0.0.1:8000/**. Create an account using Sign Up, then use that username and password at Login. No demo credentials are included.

## Page URLs
| Page | URL |
|---|---|
| Home | `/` |
| Products | `/products/` |
| Product details | `/products/1/` (IDs are created on first catalogue visit) |
| Offers | `/offers/` |
| About / Contact | `/about/` |
| Login | `/login/` |
| Sign Up | `/signup/` |
| Shopping bag | `/bag/` |

## Navigation flow
Home → Shop All / category → Product details → Add to bag → Bag. Header links reach Login, Sign Up, Offers and About. Login and Sign Up link to each other; the logo and footer return to Home.

## Project structure
- `config/` — Django project settings and root URL configuration.
- `store/` — app views, model, URLs, templates and static assets.
- `store/templates/store/base.html` — shared header/footer and page shell.
- `store/static/store/` — stylesheet and original SVG illustration.

## Screenshots and demo recording
The project brief also asks for screenshots and a short screen recording. Capture the Home, Products, Product Details, Login and Sign Up pages after running locally, then record a browser walkthrough of Home → Products → Product Details → Login → Sign Up. The project has no private credentials or API keys.

## Known limitations
This is a college mini project. Checkout, payment, live inventory, email verification and real product fulfilment are outside the implementation scope. Product data is illustrative. The local development secret key and `DEBUG=True` are for local demonstration only; use environment-based secrets and production settings before any deployment.
