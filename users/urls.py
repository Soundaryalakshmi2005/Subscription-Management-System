from django.urls import path
from .views import (
    RegisterView, LoginView, MeView,
    UserListView, ChangePasswordView, UpdateRoleView,
    UserDeleteView, UserUpdateView, BlockUnblockUserView  # ✅ added here
)
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('me/', MeView.as_view(), name='me'),
    path('list/', UserListView.as_view(), name='user-list'),
    path('delete/<int:pk>/', UserDeleteView.as_view(), name='user-delete'),
    path('<int:pk>/update/', UserUpdateView.as_view(), name='user-update'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
    path('<int:pk>/role/', UpdateRoleView.as_view(), name='update-role'),
    
    # ✅ New block/unblock endpoint
    path('<int:pk>/block-toggle/', BlockUnblockUserView.as_view(), name='block-toggle'),
]
