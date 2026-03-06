from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404
from .models import Teacher, News, Page, Material, Schedule, Category
from .forms import MaterialUploadForm, NewsForm
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models.functions import ExtractYear, ExtractMonth
from django.contrib.admin.views.decorators import staff_member_required


# Главная страница
def home(request):
    news = News.objects.order_by('-date')[:5]  # последние 5 новостей
    return render(request, 'home.html', {'news': news})


# Страница преподавателей
def teachers(request):
    teachers_list = Teacher.objects.all()
    return render(request, 'teachers.html', {'teachers': teachers_list})


def teacher_detail(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)

    materials = Material.objects.filter(teacher=teacher)\
        .select_related('category')\
        .order_by('category__name', '-created_at')

    # Группировка по категориям
    categories = Category.objects.all()
    materials_by_category = []

    for category in categories:
        category_materials = materials.filter(category=category)
        if category_materials.exists():
            materials_by_category.append({
                'category': category,
                'materials': category_materials
            })

    context = {
        'teacher': teacher,
        'materials_by_category': materials_by_category
    }

    return render(request, 'teacher_detail.html', context)


# Страница новостей
def news_list(request):
    news = News.objects.all().order_by('-date')

    # ===== ФИЛЬТР ПО ДАТЕ =====
    year = request.GET.get('year')
    month = request.GET.get('month')

    if year:
        news = news.filter(date__year=year)

    if month:
        news = news.filter(date__month=month)

    # ===== ПАГИНАЦИЯ =====
    paginator = Paginator(news, 6)  # 6 новостей на страницу
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # список доступных годов для фильтра
    years = News.objects.annotate(year=ExtractYear('date')) \
                        .values_list('year', flat=True) \
                        .distinct()

    context = {
        'page_obj': page_obj,
        'years': years,
        'selected_year': year,
        'selected_month': month,
    }

    return render(request, 'news.html', context)


def news_detail(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    context = {
        'news_item': news_item
    }
    return render(request, 'news_detail.html', context)


def news_create(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('news_list')
    else:
        form = NewsForm()

    return render(request, 'news_form.html', {'form': form})


def news_update(request, pk):
    news_item = get_object_or_404(News, pk=pk)

    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES, instance=news_item)
        if form.is_valid():
            form.save()
            return redirect('news_detail', pk=pk)
    else:
        form = NewsForm(instance=news_item)

    return render(request, 'news_form.html', {'form': form})


def news_delete(request, pk):
    news_item = get_object_or_404(News, pk=pk)

    if request.method == 'POST':
        news_item.delete()
        return redirect('news')

    return render(request, 'news_confirm_delete.html', {'news_item': news_item})


def about(request):
    return render(request, 'pages/about.html')


# Расписание преподавателей
def schedule_view(request):
    schedules = Schedule.objects.all()
    return render(request, 'schedule.html', {'schedules': schedules})




# Список учебных материалов для студентов

def materials_list(request):
    materials = Material.objects.select_related('teacher', 'category').order_by('-created_at')
    teachers = Teacher.objects.all()
    categories = Category.objects.all()

    teacher_id = request.GET.get('teacher')
    category_id = request.GET.get('category')

    if teacher_id:
        materials = materials.filter(teacher_id=teacher_id)

    if category_id:
        materials = materials.filter(category_id=category_id)

    context = {
        'materials': materials,
        'teachers': teachers,
        'categories': categories,
        'selected_teacher': teacher_id,
        'selected_category': category_id,
    }

    return render(request, 'materials.html', context)


# Загрузка материалов преподавателем (только авторизованные пользователи с правами)
@staff_member_required
@login_required
def material_upload(request):
    if request.method == 'POST':
        form = MaterialUploadForm(request.POST, request.FILES)
        if form.is_valid():
            material = form.save(commit=False)
            material.teacher = request.user.teacher  # связь с профилем преподавателя
            material.save()
            return redirect('materials')
    else:
        form = MaterialUploadForm()

    return render(request, 'material_upload.html', {'form': form})


from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib import messages


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.is_staff:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, 'Доступ разрешен только преподавателям.')
        else:
            messages.error(request, 'Неверный логин или пароль.')

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return redirect('home')


def applicant_view(request):
    return render(request, 'pages/applicant.html')

def educational_activity(request):
    return render(request, 'pages/educational_activity.html')

def contacts_view(request):
    return render(request, 'pages/contacts.html')



