from django.urls import path

from . import views


app_name = 'ediary'


urlpatterns = [
    path('', views.EDiaryRedirect.as_view(), name='index'),
    path('grades/<int:pk>/delete/', views.GradeDeleteView.as_view(), name='grade_delete'),
    path('grades/<int:pk>/detail/', views.GradeDetailView.as_view(), name='grade_detail'),
    path('grades/<int:pk>/update/', views.GradeUpdateView.as_view(), name='grade_update'),
    path('grades/add/', views.GradeCreateView.as_view(), name='grade_add'),
    path('students/', views.StudentListView.as_view(), name='student_list'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student_detail'),
    path('students/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='student_delete'),
    path('students/<int:pk>/update/', views.StudentUpdateView.as_view(), name='student_update'),
    path('students/add/', views.StudentCreateView.as_view(), name='student_add'),
    path('subjects/', views.SubjectListView.as_view(), name='subject_list'),
    path('subjects/<int:subject_id>/', views.SubjectDetailView.as_view(), name='subject_detail'),
    path('subjects/<int:subject_id>/grades/', views.GradeListView.as_view(), name='grade_list'),
    path('subjects/<int:pk>/delete/', views.SubjectDeleteView.as_view(), name='subject_delete'),
    path('subjects/<int:pk>/update/', views.SubjectUpdateView.as_view(), name='subject_update'),
    path('subjects/add/', views.SubjectCreateView.as_view(), name='subject_add'),
    path('teachers/', views.TeacherListView.as_view(), name='teacher_list'),
    path('teachers/<int:pk>/', views.TeacherDetailView.as_view(), name='teacher_detail'),
    path('teachers/<int:pk>/delete/', views.TeacherDeleteView.as_view(), name='teacher_delete'),
    path('teachers/<int:pk>/update/', views.TeacherUpdateView.as_view(), name='teacher_update'),
    path('teachers/add/', views.TeacherCreateView.as_view(), name='teacher_add'),
]