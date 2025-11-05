# polls/views.py
from django.views.generic import ListView,DetailView,CreateView
from .models import Question
from django.urls import reverse_lazy


class QuestionListView(ListView):
    model = Question
    template_name = 'question_list.html'
    context_object_name = 'questions'


class QuestionDetailView(DetailView):
    model = Question
    template_name = 'question_detail.html'



class QuestionCreateView(CreateView):
    model = Question
    fields = ['question_text', 'pub_date']
    template_name = 'polls/question_form.html'
    success_url = reverse_lazy('question_list')
