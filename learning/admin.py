from django.contrib import admin
from .models import Course, Enrollment, Assessment, Certificate, Instructor, Student

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'created_at')
    search_fields = ('title', 'category')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('user',)
    search_fields = ('user__username',)

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('user', 'expertise')
    search_fields = ('user__username', 'expertise')

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'status', 'enrolled_on')
    list_filter = ('status',)
    search_fields = ('student__user__username', 'course__title')

@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ('uuid', 'course', 'title', 'total_marks', 'passing_marks', 'created_at')


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ('employee_uuid', 'course_uuid', 'issue_date', 'expiry_date')
    search_fields = ('employee_uuid', 'course_uuid')
