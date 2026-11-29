# Django Web Application Mini Project Report

**Project title:** Bewakoof Store  
**Student name:** ____________________  
**Roll number / section:** ____________________

## Objective
Create a multi-page Django storefront inspired by the category-led shopping experience of Bewakoof.com. The project demonstrates Django routing, views, reusable templates, static files, connected pages, validated form submissions and authentication.

## Theme and reference
Fashion e-commerce. Bewakoof.com was used as a visual and user-experience reference for category navigation, search, promotional merchandising and product cards. This is an independent student project, not the official website. No official logo or site images are included.

## Pages and features
- **Home:** promotional hero, shop categories, featured items and common navigation.
- **Products:** searchable catalogue with Men, Women and Accessories filters.
- **Product details:** item description, related styles and add-to-bag action.
- **Offers:** promotional page with selected products.
- **About / Contact:** project brand story and contact section.
- **Login / Sign Up:** server-side Django authentication forms, CSRF tokens, error messages and password hashing.
- **Shopping bag:** session-backed add/remove flow and summary; checkout is disabled.

## Navigation
Home → Products / category → Product details → Bag. Header/footer links connect all pages. Login and Sign Up link to one another, and every page includes a route back to Home.

## Technologies
Python, Django, SQLite for local development, PostgreSQL for Vercel deployment, HTML, CSS and SVG.

## Setup
Install dependencies from `requirements.txt`, run `python manage.py migrate`, then `python manage.py runserver`. Open `http://127.0.0.1:8000/`.

## Screenshots
Capture the Home, Products, Product Details, Login and Sign Up pages after running locally. A short browser recording should show the website running and demonstrate the connected navigation flow, including Login and Sign Up.

## Limitations / future improvements
Product content is illustrative; there is no payment gateway, live stock, email verification or fulfilment. These can be added if the project scope expands.
