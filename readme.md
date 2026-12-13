# Security showcase
For Cyber Security Base 2026 in MOOC
<br><br>
Based on Django "Writing your first tutorial series" and "OWASP Top 10:2025"
## "Software with security flaws, point out the flaws in the project, and provide the steps to fix them" As per the task parameters.

- cd mysite
- python manage.py migrate
- python manage.py runserver

### List of pages you can access through the app through URLs, since I forgot to create paths to some of them
- http://127.0.0.1:8000/polls/
- http://127.0.0.1:8000/polls/set_votes/1/99/          # 1 being a choice_id and 99 being the value
- http://127.0.0.1:8000/polls/insecure-register/
- http://127.0.0.1:8000/polls/insecure-login/
- http://127.0.0.1:8000/polls/sql-login/

Errors:
<br>
1 )  Broken Access Control
<br>
2 ) Cryptographic Failures,<br>To test use: http://127.0.0.1:8000/polls/sql-login/
<br>
3 ) Injection,<br> to test you can use:"' UNION SELECT username || ':' || password FROM polls_insecureuser WHERE username='username' -- " replace the last username with username you've made
<br>
4 ) Authentication Failures,<br> uses insecure-login and insecure-register
<br>
5 ) Security Logging & Alerting Failures,<br> uses insecure-login and insecure-register
<br>

urls.py → views.py → models.py (data) → template (output). admin.py = free CRUD UI. apps.py = config. tests.py = safety net.
<br>
Examples of the screenshot format: flaw-1-before-1.png, flaw-1-after-1.png
<br>
The code does not work if you un comment everything, certain lines need to be removed etc. However if you comment in the parts that are marked as FIX and comment out parts marked as # HIDE the whole thing should work
