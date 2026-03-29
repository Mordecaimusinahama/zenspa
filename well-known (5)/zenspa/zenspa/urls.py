from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core.views import home, about, contact, features, explore, learn

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('features/', features, name='features'),
    path('explore/', explore, name='explore'),
    path('learn/', learn, name='learn'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('', include('core.urls', namespace='core')),
]

# Custom admin site titles
admin.site.site_header = 'Phantom Administration'
admin.site.site_title = 'Phantom Admin'
admin.site.index_title = 'Welcome to Phantom Administration'

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
