#views.py

# The logic: takes a request, does something (query DB, process data), returns a response (HTML, JSON, redirect).

import datetime
import logging

from django.db import connection                                                # NEEDED FOR 3 as well
from django.shortcuts import get_object_or_404, render, redirect
from django.db import models
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django.views import generic
from django.template import loader
from django.utils import timezone
from django.core.cache import cache
from django.conf import settings
from .models import Choice, Question, InsecureUser
# from django.contrib.admin.views.decorators import staff_member_required         # NEEDED FOR 1
# from django.contrib.auth.hashers import make_password, check_password           # NEEDED FOR 2
import re                                                                       # NEEDED FOR 4

Max_Attempts = 3                                                                # NEEDED FOR 4
Lockout_Sec = 30                                                                # NEEDED FOR 4
logger = logging.getLogger('security')                                          # NEEDED FOR 5

class IndexView(generic.ListView):
    template_name = 'polls/index.html'
    context_object_name = 'latest_question_list'

    def get_queryset(self):
        """Return the last five published questions"""
        return Question.objects.filter().order_by('-pub_date')[:5]

class DetailView(generic.DetailView):
    model = Question
    template_name = 'polls/detail.html'

class ResultsView(generic.DetailView):
    model = Question
    template_name = 'polls/results.html'

def Vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST['choice'])
    except (KeyError, Choice.DoesNotExist):
        return render(request, 'polls/detail.html', {
            'question' : question,
            'error_message' : "you didnt select a choice"
        })
    else:
        selected_choice.votes += 1
        selected_choice.save()

    return HttpResponseRedirect(reverse('polls:results', args = (question.id,)))

# @staff_member_required                                                                    # FIX FOR 1
def add_vulnerability(request, choice_id, new_votes):
    choice = get_object_or_404(Choice, pk= choice_id)
    choice.votes = new_votes
    choice.save()
    return redirect('polls:index')

def insecure_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # if password_is_weak(password):                                                    # FIX FOR 4
        #     return render(request, 'polls/register.html', {
        #         'error': 'Password must be 8 characters'
        #                  ', uppercase, lowercase, number and special char'
        #     })                                                                            # FIX FOR 4

        if InsecureUser.objects.filter(username=username).exists():
            return render(request, 'polls/register.html', {'error': 'Username alsready in use. Choose another one'})
        
        InsecureUser.objects.create(username= username, password= password)                 # HIDE FOR FIX 2

        # hassword = make_password(password)                                                # FIX FOR 2
        # InsecureUser.objects.create(username= username, password= hassword)               # FIX FOR 2

        return render(request, 'polls/login_success.html', {'username': username})
    return render(request, 'polls/register.html')


def insecure_login(request):
    query_string = request.GET.get('search', '')
    password_string = request.GET.get('password', '')
    results = []
    
    if query_string and password_string:

        # key = client_key(request)                                                                   # FIX FOR 4 and 5
        # lock_key = f"login_lock:{request.META.get('REMOTE_ADDR', 'unknown')}"                       # FIX for 5 not needed for 4
        # fails = cache.get(key, 0)                                                                   # 4 + 5

        # if fails >= Max_Attempts:                                                                 # 4 + 5
        #     return render(request, 'polls/sql_login.html', {'locked_out': True, 'error': 'Too many failed attempts. Try again later.', 'search_query': query_string,})  # 4 + 5

        with connection.cursor() as cursor:
            
            sql = "SELECT username FROM polls_insecureuser WHERE username = '{}' AND password = '{}'".format(query_string, password_string)    # COMMENT OUT FOR FIX 3
            cursor.execute(sql)
            
            # sql = "SELECT username FROM polls_insecureuser WHERE username = %s AND password = %s"     # FOR FIX 3
            # cursor.execute(sql, [query_string, password_string])                                      # FOR FIX 3
            
            row = cursor.fetchone()
            
            # if row:
            #     cache.delete(key)                                                                         # FOR FIX 4 ALONE
            #     return render(request, 'polls/login_success.html', {'username': row[0]})                  #   4
            # else:                                                                                         #   4
            #     cache.set(key, fails, +1, Lockout_Sec)                                                    # FOR FIC 4 ALONE
            #     return render(request, 'polls/sql_login.html', {'error': 'Invalid username or password.', 'search_query': query_string})

            # if row:                                                                                         # EVERYTHING UNTILL THE END OF FILE NEEDED FOR FIX 5
            #     cache.delete(key)                                                                           
            #     return render(request, 'polls/login_success.html', {'username': row[0]})
            # else:
            #     cache.set(key, fails +1, Lockout_Sec)
            #     ip = request.META.get('REMOTE_ADDR', 'unknown')                                               # this code block needed for FIX 5
            #     logger.warning('Login failed: username=%s ip=%s time=%s', query_string, ip, timezone.now().isoformat())
            
            #     alert_key = f'login_fail_alert:{ip}'
            #     fail_count = cache.get(alert_key, 0) + 1
            #     cache.set(alert_key, fail_count, 30)
            #     if fail_count >= 3:
            #         logger.critical('ALERT: Multiple login failures from ip=%s, count=%s', ip, fail_count)    # FIX 5

            #     return render(request, 'polls/sql_login.html', {'error': 'Invalid username or password.', 'search_query': query_string})    # NEEDED FOR FIX 5
                
    return render(request, 'polls/sql_login.html')

# def password_is_weak(password: str) -> bool:                                                                # FOR FIX 4
#     if len(password) < 8:
#         return True
#     if not re.search(r"[A-Z]", password):
#         return True
#     if not re.search(r"[a-z]", password):
#         return True
#     if not re.search(r"\d", password):
#         return True
#     if not re.search(r"[^A-Za-z0-9]", password):
#         return True
#     return False

# def client_key(request):                                                                                    # NEEDED FOR FIX 4 AND 5
#     username = request.GET.get('search', '') or request.POST.get('username', '')
#     ip = request.META.get('REMOTE_ADDR', 'unknown')
#     return f"login_fail:{ip}:{username}"