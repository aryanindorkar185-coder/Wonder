# Put the Bewakoof site online with Vercel

This project is prepared for Vercel's current Django deployment support. Vercel detects the Django project from `manage.py` and serves static files from its CDN. The ZIP file itself is **not** uploaded to Vercel: first put the extracted project in GitHub, then connect that repository to Vercel.

## Before you start
You need a GitHub account, a Vercel account and a Neon account for the persistent PostgreSQL database. Keep the database URL and Django secret key private. Never put them in a source-code file or GitHub.

## Part 1 — Extract the project
1. Download `Bewakoof_Django_Project.zip` from ChatGPT.
2. Find it in Downloads and double-click it. macOS creates the `bewakoof_store` folder.
3. Open that folder and confirm `manage.py`, `requirements.txt`, `pyproject.toml`, and the `config` and `store` folders are visible at the top level.

## Part 2 — Put the project on GitHub
If the project is already in a GitHub repository, skip to Part 3 and use that repository.

1. Go to [github.com](https://github.com) and sign in.
2. Click **+** (top right) → **New repository**.
3. Name it `bewakoof-store`. Choose **Private** if you do not want the source code public.
4. Click **Create repository**. Do not add a README or other starter files.
5. On the new repository page click **uploading an existing file**.
6. Open the extracted `bewakoof_store` folder in Finder. Select its contents, including `manage.py`, `requirements.txt`, `pyproject.toml`, `config`, `store`, and `README.md`, then drag them into GitHub's upload area. Upload the contents so `manage.py` appears at the repository's top level, not buried inside another folder.
7. Scroll down, enter `Add Bewakoof Django project`, then click **Commit changes**.

## Part 3 — Create the persistent database
SQLite is suitable for running this project on your computer. Vercel functions can restart and use temporary files, so SQLite is not suitable for keeping account registrations between visits. This project switches to PostgreSQL when `DATABASE_URL` is set.

1. Go to [neon.tech](https://neon.tech), sign up, and create a PostgreSQL project.
2. Open its connection details and copy the connection string. Keep it private. It usually begins with `postgresql://` and contains `sslmode=require`.
3. Keep this value ready; you will paste it into Vercel as `DATABASE_URL`.

## Part 4 — Make a Django secret key
1. On your Mac, open **Terminal** (Finder → Applications → Utilities → Terminal).
2. Paste this command and press Return:

   ```bash
   python3 -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

3. Copy the long text it prints. This is the value for `DJANGO_SECRET_KEY`. Keep it private. You do not need to start a local web server.

## Part 5 — Import the repository into Vercel
1. Go to [vercel.com](https://vercel.com) and sign in.
2. On the dashboard click **Add New** → **Project**.
3. Under **Import Git Repository**, choose GitHub and authorize it if Vercel asks.
4. Find `bewakoof-store` and click **Import**.
5. On **Configure Project**, leave the detected framework/build settings as they are. Vercel detects Django and runs migrations using this project's build configuration.
6. Before clicking **Deploy**, add these Environment Variables in the import form:
   - Name: `DJANGO_SECRET_KEY` · Value: paste the generated secret.
   - Name: `DATABASE_URL` · Value: paste the Neon PostgreSQL connection string.
   Add them to **Production**, **Preview**, and **Development** if Vercel asks which environments to use.
7. Click **Deploy** and wait for the build to finish. Vercel will show a website link ending in `.vercel.app`. Open that link to see the site.

If the site was already imported and a deployment failed before these variables were added: open the Vercel project → **Settings** → **Environment Variables**, add both values, save, then open **Deployments** and redeploy the latest deployment.

## Check the live website
Open the `.vercel.app` link and visit Home, Shop All, one product, About, Login and Sign Up. Create a test account. The PostgreSQL connection keeps account data across Vercel function restarts.

## If Vercel shows a build error
- Confirm `manage.py` is at the root of the GitHub repository.
- Confirm `DJANGO_SECRET_KEY` and `DATABASE_URL` are set for the deployment environment, without quotes or spaces added around the values.
- Check the deployment's **Build Logs**. If you send me a screenshot of the first red error, I can tell you the exact next click or fix.

The included database connection uses the Neon URL as provided and requires SSL on Vercel. The project uses a local-only fallback secret and SQLite only when it is not running on Vercel.
