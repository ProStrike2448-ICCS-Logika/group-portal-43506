from django.shortcuts import render

from .models import Survey


def survey_list(request):
    surveys = Survey.objects.filter(is_published=True)

    return render(request, "survey/survey_list.html", {"surveys": surveys})
