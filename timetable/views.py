from django.shortcuts import render, redirect, get_object_or_404
from .models import Course

def index(request):
    if request.method == 'POST':
        # 接收表單送來的課程資料並存進資料庫
        name = request.POST.get('name', '').strip()
        day = request.POST.get('day', '').strip()
        period = request.POST.get('period', '').strip()
        room = request.POST.get('room', '').strip()
        teacher = request.POST.get('teacher', '').strip()
        if name and day and period:
            Course.objects.create(
                name=name,
                day=day,
                period=period,
                room=room,
                teacher=teacher,
            )
        return redirect('index')

    # 從資料庫撈出所有課程並傳給網頁顯示
    courses = Course.objects.all()
    return render(request, 'index.html', {'courses': courses})

def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    course.delete()
    return redirect('index')