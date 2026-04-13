"""
URL configuration for park project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from django.urls import path
from park import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.homepage, name='home'),
    path('about', views.aboutpage, name='about'),
    path('contact',views.contact, name='contact'),
    path('blog',views.blog, name='blog'),
    path('team',views.team, name='team'),
    path('page',views.page, name='page'),
    path('attraction',views.attraction, name='attraction'),
    path('feature',views.feature, name='feature'),
    path('gallery',views.gallery, name='gallery'),
    path('package',views.package, name='package'),
    path('service',views.service, name='service'),
    path('testimonial',views.testimonial, name='testimonial'),
    path('email',views.email, name='email'),
]
if settings.DEBUG:
 urlpatterns+=static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)