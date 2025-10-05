from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [
    path('', views.api_test, name='api_test'),
    path('movies/', views.MovieList.as_view(), name='movies_list'),
    path('bookings/', views.BookingList.as_view(), name='booking_list'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
