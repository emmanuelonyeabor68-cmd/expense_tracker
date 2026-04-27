from rest_framework.routers import DefaultRouter
from .views import TransactionViewSet
from django.urls import path
from .views import RegisterView, LogoutView, CustomLoginView


router = DefaultRouter()
router.register(r'transactions', TransactionViewSet, basename='transaction')

urlpatterns = router.urls + [
    path('login/', CustomLoginView.as_view(), name= 'login'),
    path('register/', RegisterView.as_view(), name= 'register'),
    path('logout/',LogoutView.as_view(), name= 'logout'),

]