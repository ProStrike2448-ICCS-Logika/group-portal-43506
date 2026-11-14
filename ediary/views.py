from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    ListView,
    RedirectView,
    UpdateView,
)

from .forms import GradeForm, TeacherForm
from .models import AccessLevel as accessLevel
from .models import Grade, Student, Subject, teacher


class EDiaryRedirect(RedirectView):
    pattern_name = "ediary:subject_list"


class AdminOnlyMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            raise PermissionDenied("У вас немає прав для доступу до цієї сторінки.")
        return super().handle_no_permission()


class SubjectListView(LoginRequiredMixin, ListView):  # ✅
    model = Subject
    name = "ediary:subject_list"
    template_name = "ediary/subject_list.html"

    def get_queryset(self):
        return Subject.objects.annotate(
            grades_count=Count("grades"),
            avg_value=Avg("grades__value"),
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["subjects"] = self.get_queryset()
        return ctx


class SubjectDetailView(LoginRequiredMixin, ListView):  # ✅
    model = Grade
    template_name = "ediary/subject_detail.html"
    paginate_by = 30

    def get_queryset(self):
        self.subject = get_object_or_404(Subject, pk=self.kwargs["subject_id"])
        return Grade.objects.filter(subject=self.subject).select_related(
            "student", "subject"
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["subject"] = self.subject
        return ctx


class SubjectCreateView(AdminOnlyMixin, CreateView):
    model = Subject
    fields = ["name"]
    template_name = "ediary/subject_add_form.html"

    def get_success_url(self):
        return reverse("subject_list")


class SubjectUpdateView(AdminOnlyMixin, UpdateView):
    model = Subject
    fields = ["name"]
    template_name = "ediary/subject_update_form.html"

    def get_success_url(self):
        return reverse("subject_list")


class SubjectDeleteView(AdminOnlyMixin, DeleteView):
    model = Subject
    template_name = "ediary/subject_delete.html"

    def get_success_url(self):
        return reverse("subject_list")


class GradeListView(LoginRequiredMixin, ListView):  # ✅
    model = Grade
    template_name = "ediary/grade_list.html"
    paginate_by = 30

    def get_queryset(self):
        self.subject = get_object_or_404(Subject, pk=self.kwargs["subject_id"])
        qs = Grade.objects.filter(subject=self.subject).select_related(
            "student", "subject"
        )
        g = self.request.GET
        if g.get("student"):
            qs = qs.filter(student_id=g["student"])
        if g.get("school_class"):
            qs = qs.filter(student__school_class=g["school_class"])
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["subject"] = self.subject
        ctx["students"] = Student.objects.all()
        ctx["classes"] = (
            Student.objects.values_list("school_class", flat=True)
            .distinct()
            .order_by("school_class")
        )
        ctx["params"] = {k: v for k, v in self.request.GET.items() if k != "page"}
        return ctx


class GradeCreateView(AdminOnlyMixin, CreateView):  # ✅
    model = Grade
    form_class = GradeForm
    template_name = "ediary/grade_add_form.html"

    def get_initial(self):
        return {"subject": self.request.GET.get("subject")}

    def get_success_url(self):
        return reverse("grade_list", args=[self.object.subject_id])


class GradeUpdateView(AdminOnlyMixin, UpdateView):  # ✅
    model = Grade
    form_class = GradeForm
    template_name = "ediary/grade_update.html"

    def get_success_url(self):
        return reverse("grade_list", args=[self.object.subject_id])


class GradeDeleteView(AdminOnlyMixin, DeleteView):  # ✅
    model = Grade
    template_name = "ediary/grade_delete.html"

    def get_success_url(self):
        return reverse("ediary:grade_list", args=[self.object.subject_id])


class GradeDetailView(LoginRequiredMixin, ListView):
    model = Grade
    template_name = "ediary/grade_detail.html"
    paginate_by = 30

    def get_queryset(self):
        self.student = get_object_or_404(Student, pk=self.kwargs["pk"])
        return Grade.objects.filter(student=self.student).select_related("subject")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["student"] = self.student
        return ctx


class StudentListView(LoginRequiredMixin, ListView):  # ✅
    model = Student
    template_name = "ediary/student_list.html"
    paginate_by = 30

    def get_queryset(self):
        qs = Student.objects.all()
        g = self.request.GET
        if g.get("school_class"):
            qs = qs.filter(school_class=g["school_class"])
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["classes"] = (
            Student.objects.values_list("school_class", flat=True)
            .distinct()
            .order_by("school_class")
        )
        ctx["params"] = {k: v for k, v in self.request.GET.items() if k != "page"}
        return ctx

    def get_access_level(self):
        if self.request.user.is_authenticated:
            if self.request.user.is_superuser:
                return accessLevel.ADMIN
            elif hasattr(self.request.user, "teacher"):
                return accessLevel.TEACHER
            else:
                return accessLevel.STUDENT
        return None


class StudentDetailView(LoginRequiredMixin, ListView):  # ✅
    model = Grade
    template_name = "ediary/student_detail.html"
    paginate_by = 30

    def get_queryset(self):
        self.student = get_object_or_404(Student, pk=self.kwargs["pk"])
        return Grade.objects.filter(student=self.student).select_related("subject")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["student"] = self.student
        return ctx


class StudentCreateView(AdminOnlyMixin, CreateView):
    model = Student
    fields = ["full_name", "school_class"]
    template_name = "ediary/student_add_form.html"

    def get_success_url(self):
        return reverse("ediary:student_list")


class StudentUpdateView(AdminOnlyMixin, UpdateView):
    model = Student
    fields = ["full_name", "school_class"]
    template_name = "ediary/student_update_form.html"

    def get_success_url(self):
        return reverse("ediary:student_list")


class StudentDeleteView(AdminOnlyMixin, DeleteView):
    model = Student
    template_name = "ediary/student_delete.html"

    def get_success_url(self):
        return reverse("ediary:student_list")


class TeacherListView(LoginRequiredMixin, ListView):  # ✅
    model = teacher
    form_class = TeacherForm
    template_name = "ediary/teacher_list.html"
    paginate_by = 30

    def get_queryset(self):
        qs = teacher.objects.all()
        g = self.request.GET
        if g.get("subject"):
            qs = qs.filter(subject=g["subject"])
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["subjects"] = Subject.objects.all()
        ctx["params"] = {k: v for k, v in self.request.GET.items() if k != "page"}
        return ctx

    def get_access_level(self):
        if self.request.user.is_authenticated:
            if self.request.user.is_superuser:
                return accessLevel.ADMIN
            elif hasattr(self.request.user, "teacher"):
                return accessLevel.TEACHER
            else:
                return accessLevel.STUDENT
        return None


class TeacherCreateView(AdminOnlyMixin, CreateView):
    model = teacher
    form_class = TeacherForm
    template_name = "ediary/teacher_add_form.html"

    def get_success_url(self):
        return reverse("ediary:teacher_list")


class TeacherUpdateView(AdminOnlyMixin, UpdateView):
    model = teacher
    form_class = TeacherForm
    template_name = "ediary/teacher_update_form.html"

    def get_success_url(self):
        return reverse("ediary:teacher_list")


class TeacherDeleteView(AdminOnlyMixin, DeleteView):
    model = teacher
    template_name = "ediary/teacher_delete.html"

    def get_success_url(self):
        return reverse("ediary:teacher_list")


class TeacherDetailView(LoginRequiredMixin, ListView):
    model = Grade
    template_name = "ediary/teacher_detail.html"
    paginate_by = 30

    def get_queryset(self):
        self.teacher = get_object_or_404(teacher, pk=self.kwargs["pk"])
        return Grade.objects.filter(subject=self.teacher.subject).select_related(
            "student", "subject"
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["teacher"] = self.teacher
        return ctx
