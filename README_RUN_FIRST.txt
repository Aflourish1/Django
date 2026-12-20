IVY CONNECT - DJANGO PROJECT

HOW TO RUN ON WINDOWS
1. Extract the entire ZIP folder to a location such as your Desktop.
2. Make sure Python 3.10 or newer is installed and the Python launcher is available.
3. Double-click RUN_IVY_CONNECT.bat.
4. The first run creates a local .venv, installs Django, and prepares the SQLite database.
5. When the server starts, open http://127.0.0.1:8000/ in your browser.
6. Use Join community to create an account, or Log in if you already have one.
7. To stop the server, return to the black terminal window and press Ctrl+C.

OPEN IN VS CODE
Open the extracted folder in VS Code. You can also run the same commands in a terminal:
  py -3 -m venv .venv
  .venv\Scripts\activate
  python -m pip install -r requirements.txt
  python manage.py migrate
  python manage.py runserver

WHAT IS INCLUDED
- The supplied React design has been recreated as Django templates and CSS.
- Discover page with search and career-field filters.
- Save/unsave professional profiles (stored in the browser session).
- Career resources page.
- Django account registration and login.
- Existing community posts, comments, and draft functionality.
- Existing messaging app remains available from the Messages navigation link.

IMPORTANT
The six professional profiles are sample/demo profiles from the supplied design, not real verified accounts. Saved profiles are session-based. The existing messaging app uses its own guest-profile flow and is not yet connected to the sample professional directory. This is a local development setup, not a production deployment.


STATIC CSS FIX (v2): The stylesheet URL is now absolute (/static/...) and the app static folder is discovered by Django. If you had the previous version running, stop the old server and launch this extracted copy using RUN_IVY_CONNECT.bat. Then hard-refresh the browser with Ctrl+F5.
