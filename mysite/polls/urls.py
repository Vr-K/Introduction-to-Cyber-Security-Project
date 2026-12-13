# urls.py

# Maps URLs to views. "When someone visits /posts/, run views.post_list."

from django.urls import path
from . import views

app_name = "polls"
urlpatterns = [
    # new
    path('', views.IndexView.as_view(), name='index'),
    path('<int:pk>/', views.DetailView.as_view(), name = 'detail'),
    path('<int:pk>/results/', views.ResultsView.as_view(), name = 'results'),
    path('<int:question_id>/vote/', views.Vote, name = 'vote'),
    path('set_votes/<int:choice_id>/<int:new_votes>/', views.add_vulnerability, name= 'add_vulnerability'),
    path('insecure-register/', views.insecure_register, name= "insecure_register"),
    path('insecure-login/', views.insecure_login, name= "insecure_login"),
    path('sql-login/', views.insecure_login, name= 'sql_login')
    # old
    # path('specs/<int:question_id>/', views.Detail, name = 'detail'),
    # path('<int:question_if/results/>', views.Results, name = 'results'),
    # path('<into:question_id>/vote/', views.Vote, name = 'vote'),
]