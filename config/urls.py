from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Core App - Main Website (Homepage, About, Contact, etc.)
    path('', include('apps.core.urls')),
    
    # Accounts App (Authentication, Dashboard, Profile)
    path('accounts/', include('apps.accounts.urls')),
    
    # Other Apps (Uncomment as you develop them)
    # path('projects/', include('apps.projects.urls')),
    # path('realestate/', include('apps.realestate.urls')),
    # path('equipment/', include('apps.equipment.urls')),
    # path('services/', include('apps.services.urls')),
    # path('blog/', include('apps.blog.urls')),
    # path('contact/', include('apps.contact.urls')),
]

# Serve static and media files in development only
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)