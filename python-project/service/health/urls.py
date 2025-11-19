from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # This points to index.html
    path('login', views.login_view, name='login'),    # Login page
    path('register', views.register, name='register'),# Register page
    path('logout', views.logout_view, name='logout'),
    path('home', views.home, name='home'),
    path('book-appointment', views.book_appointment, name='book_appointment'),
    path('consultation', views.consultation, name='consultation'),
    path('fitness', views.fitness, name='fitness'),
    path('drug-delivery', views.drug_delivery_view, name='drug_delivery'),
    path('marketing', views.marketing_view, name='marketing'),
    path('profile', views.profile, name='profile'),
    path('help_surport', views.help_surport, name='help_surport'),
    path("payment", views.payment_page, name="payment"),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard')
    
    
]
