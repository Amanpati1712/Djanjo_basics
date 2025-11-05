from django.urls import path
from .views import QuestionListView,QuestionDetailView,QuestionCreateView

urlpatterns=[
    path('',QuestionListView.as_view(),name='question_list'),
    path('<int:pk>/', QuestionDetailView.as_view(), name='question_detail'),
        path('add/', QuestionCreateView.as_view(), name='question_add'),

]