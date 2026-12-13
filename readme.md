# Security showcase
For Cyber Security Base 2026 in MOOC
<br><br>
Based on Django "Writing your first tutorial series" and "OWASP Top 10:2025"
## "Software with security flaws, point out the flaws in the project, and provide the steps to fix them"

- python manage.py migrate
- python manage.py runserver

Errors:
<br>
1 )  Broken Access Control
<br>
2 ) Cryptographic Failures, http://127.0.0.1:8000/polls/sql-login/
<br>
3 ) Injection, "' UNION SELECT username || ':' || password FROM polls_insecureuser WHERE username='username' -- " replace the last username with username you've made
<br>
4 ) Authentication Failures
<br>
5 ) Security Logging & Alerting Failures
<br>

urls.py → views.py → models.py (data) → template (output). admin.py = free CRUD UI. apps.py = config. tests.py = safety net.
<br>
Examples of the screenshot format: flaw-1-before-1.png, flaw-1-after-1.png
<br>
The code does not work if you un comment everything, certain lines need to be removed etc. However if you comment in the parts that are marked as FIX and comment out parts marked as # HIDE the whole thing should work