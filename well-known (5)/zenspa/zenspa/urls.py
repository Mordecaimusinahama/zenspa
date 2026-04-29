from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core.views import home, about, contact

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('services/', include('services.urls', namespace='services')),
    path('blog/', include('blog.urls', namespace='blog')),
    path('tracker/', include('tracker.urls', namespace='tracker')),
    path('', include('core.urls', namespace='core')),
]

# Custom admin site titles
admin.site.site_header = 'Mwedzi Administration'
admin.site.site_title = 'Mwedzi Admin'
admin.site.index_title = 'Welcome to Mwedzi Administration'

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)