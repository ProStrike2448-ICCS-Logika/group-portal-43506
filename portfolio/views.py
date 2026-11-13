from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ProjectForm
from .models import Project


def project_list(request):
  projects = Project.objects.all()
  return render(request, 'portfolio/project_list.html', {'projects': projects})


@login_required
def project_create(request):
  if request.method == 'POST':
    form = ProjectForm(request.POST, request.FILES)
    if form.is_valid():
      project = form.save(commit=False)
      project.author = request.user
      project.save()
      return redirect('project_list')
  else:
    form = ProjectForm()

  return render(request, 'portfolio/project_form.html', {'form': form})


@login_required
def project_delete(request, pk):
  project = get_object_or_404(Project, pk=pk)
  if request.user == project.author or request.user.is_staff:
    project.delete()
  return redirect('project_list')