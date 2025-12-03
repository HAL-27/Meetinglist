from django.shortcuts import render, redirect
from django.views.generic import TemplateView, ListView
from .models import Progress, Project, Staff
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import AuthenticationForm
from django.views.generic.edit import CreateView, UpdateView
from django.utils import timezone, dates

class TopView(TemplateView):
  template_name = "top.html"

class ProgressListView(ListView):
  model = Progress
  paginate_by = 10

  def get_queryset(self, **kwargs):
      queryset = super().get_queryset(**kwargs) # Article.objects.all() と同じ結果
       # GETリクエストパラメータにkeywordがあれば、それでフィルタする
      project = self.request.GET.get('project')
      if project is not None:
          queryset = queryset.filter(project__name__contains=project)
          self.project = project
      else: 
         self.project = ""
      category = self.request.GET.get('category')
      if category is not None:
         queryset = queryset.filter(category=category)
      self.category = category
      return queryset
  
  def get_context_data(self, **kwargs):
      context = super().get_context_data(**kwargs)
      try:
          context["project"] = self.project
          context["category"] = self.category
      except Exception:
          pass
      return context


class LoginView(LoginView):
    form_class = AuthenticationForm
    template_name = 'login.html'

class LogoutView(LoginRequiredMixin, LogoutView):
    template_name = 'top.html'

class ProgressCreateView(LoginRequiredMixin, CreateView):
   model = Progress
   fields = '__all__'

class ProjectListView(LoginRequiredMixin, ListView):
   model = Project
   paginate_by = 3

class ProgressUpdateView(LoginRequiredMixin, UpdateView):
    model = Progress
    fields = ("project","memo","category")
    template_name_suffix = '_update_form'

    
    def form_valid(self, form):
        post = form.save(commit=False)
        #staff = Staff.objects.filter(username=self.request.user).first()
        #post.staff = staff.id
        #post.up_date = timezone.now()
        post.save()
        return redirect(self.success_url)
        

class StaffListView(LoginRequiredMixin, ListView):
    model = Staff
    paginate_by = 3

class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    fields = ("name", "scheme", "machine", "capacity", "subsidy", "front", "front_staff", "staff", "rank", "profit", "start_date", "account", "status")

class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    model = Project
    fields = '__all__'
    template_name_suffix = '_update_form'