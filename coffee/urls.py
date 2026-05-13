"""
URL configuration for coffee project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
# from django_ckeditor_5 import views as ckeditor_views
from django.views.decorators.csrf import csrf_exempt
from auth.views import LoginView, logout_account, protected_media
from coffee.views import HomeView, FELoginView, ChangePasswordView, logout_account_fe, TableCreateView, TableUpdateView, TableReviewView

urlpatterns = [
    path('admin/', admin.site.urls),

    # path('ckeditor5/', include('django_ckeditor_5.urls')),
    # path('ckeditor5/image_upload/', csrf_exempt(ckeditor_views.upload_file), name='ckeditor_image_upload'),
    path('protected/<path:path>', protected_media, name='protected_media'),
    path('', HomeView.as_view(), name='home_page'),

    path('tables/', include('tables.urls')),
    path('staffs/', include('staffs.urls')),

    # AUTH CMS
    path('cms/login/', LoginView.as_view(), name='login_cms'),
    path('cms/logout/', logout_account, name='logout_cms'),

    # AUTH FE
    path('login/', FELoginView.as_view(), name='login_fe'),
    path('logout/', logout_account_fe, name='logout_fe'),
    path('change-password/', ChangePasswordView.as_view(), name='change_password_fe'),
    path('table/create/', TableCreateView.as_view(), name='table_create_fe'),
    path('table/update/<uuid:pk>/', TableUpdateView.as_view(), name='table_update_fe'),
    path('table/review/<uuid:pk>/', TableReviewView.as_view(), name='table_review_fe'),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
