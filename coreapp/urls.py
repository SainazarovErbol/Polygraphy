from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', views.home, name='home'),
    path('teachers/', views.teachers, name='teachers'),
    path('teachers/<int:pk>/', views.teacher_detail, name='teacher_detail'),

    path('applicant/', views.applicant_view, name='applicant'),
    path('educational-activity/', views.educational_activity, name='educational_activity'),
    path('contacts/', views.contacts_view, name='contacts'),

    path('news/', views.news_list, name='news'),
    path('news/<int:pk>', views.news_detail, name='news_detail'),
    path('news/create/', views.news_create, name='news_create'),
    path('news/<int:pk>/edit/', views.news_update, name='news_update'),
    path('news/<int:pk>/delete/', views.news_delete, name='news_delete'),

    path('about/', views.about, name='about'),
    path('materials/', views.materials_list, name='materials'),
    path('materials/upload/', views.material_upload, name='material_upload'),
    path('schedule/', views.schedule_view, name='schedule'),

    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    path('about/', views.about, name='about')
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

