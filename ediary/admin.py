from django.contrib import admin
from .models import Subject, Student, Grade


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'value', 'date')
    list_filter = ('subject', 'student__school_class', 'date')
    search_fields = ('student__full_name',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'school_class')
    search_fields = ('full_name',)


admin.site.register(Subject)