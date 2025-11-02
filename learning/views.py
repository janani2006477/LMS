from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Course, Enrollment, Assessment, Student
from .forms import CourseForm
import json

# 🏠 Home Page
def home(request):
    return render(request, 'learning/home.html')


# 📚 Show all courses
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'learning/course_list.html', {'courses': courses})


# 🔍 Show details of a single course
def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    assessments = Assessment.objects.filter(course=course)
    return render(request, 'learning/course_detail.html', {
        'course': course,
        'assessments': assessments
    })


# ➕ Add new course
def add_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Course added successfully!")
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'learning/add_course.html', {'form': form})


# 🧑‍🎓 Enroll in a course
def enroll_course(request, course_uuid):
    course = get_object_or_404(Course, uuid=course_uuid)
    if request.method == 'POST':
        # Example enrollment logic
        student = get_object_or_404(Student, user=request.user)
        Enrollment.objects.get_or_create(student=student, course=course)
        messages.success(request, f'You have enrolled in {course.title}!')
        return redirect('course_detail', pk=course.pk)
    return redirect('course_detail', pk=course.pk)


# 🎓 My Courses Page
def my_courses(request):
    student = get_object_or_404(Student, user=request.user)
    enrollments = Enrollment.objects.filter(student=student)
    return render(request, 'learning/my_courses.html', {'enrollments': enrollments})


# 🧠 Take an Assessment
def take_assessment(request, assessment_id):
    assessment = get_object_or_404(Assessment, id=assessment_id)
    questions = assessment.questions_json

    if request.method == 'POST':
        score = 0
        total = len(questions)

        for q in questions:
            user_answer = request.POST.get(q['question'])
            if user_answer == q['answer']:
                score += 1

        percentage = (score / total) * 100 if total > 0 else 0

        return render(request, 'learning/assessment_result.html', {
            'assessment': assessment,
            'score': score,
            'total': total,
            'percentage': percentage
        })

    return render(request, 'learning/take_assessment.html', {
        'assessment': assessment,
        'questions': questions
    })
