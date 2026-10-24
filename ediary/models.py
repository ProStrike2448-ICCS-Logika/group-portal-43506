from django.db import models

class Subject(models.Model):
    name = models.CharField('Предмет', max_length=100, unique=True)


    class Meta:
        verbose_name, verbose_name_plural = 'Предмет', 'Предмети'
        ordering = ['name']


    def __str__(self):
        return self.name
    
    
class AccessLevel(models.TextChoices):
    ADMIN = 'admin', 'Адміністратор'
    TEACHER = 'teacher', 'Вчитель'
    STUDENT = 'student', 'Учень'
    
    
class Student(models.Model):
    full_name = models.CharField('ПІБ учня', max_length=150)
    school_class = models.CharField('Клас', max_length=10)
    
    
    class Meta:
        verbose_name, verbose_name_plural = 'Учень', 'Учні'
        ordering = ['school_class', 'full_name']


    def __str__(self):
        return f'{self.full_name} ({self.school_class})'
    
    
class teacher(models.Model):
    full_name = models.CharField('ПІБ вчителя', max_length=150)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='teachers', verbose_name='Предмет')


    class Meta:
        verbose_name, verbose_name_plural = 'Вчитель', 'Вчителі'
        ordering = ['full_name']


    def __str__(self):
        return f'{self.full_name} ({self.subject})'


class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades', verbose_name='Учень')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='grades', verbose_name='Предмет')
    value = models.PositiveSmallIntegerField('Оцінка (1–12)', choices=[(i, str(i)) for i in range(1, 13)])
    date = models.DateField('Дата')
    comment = models.CharField('Коментар', max_length=200, blank=True)


    class Meta:
        verbose_name, verbose_name_plural = 'Оцінка', 'Оцінки'
        ordering = ['-date', 'student']


    def __str__(self):
        return f'{self.student.full_name} — {self.subject}: {self.value}'

