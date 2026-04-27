from django.shortcuts import render
from rest_framework import viewsets
from .models import Transactions
from .serializers import TransactionSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from rest_framework.filters import SearchFilter
from rest_framework.views import APIView
from rest_framework import status
from .serializers import RegisterSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated
from .throttle import LoginThrottle, RegisterThrottle
from rest_framework_simplejwt.views import TokenObtainPairView

# Create your views here.

class TransactionViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = TransactionSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['type', 'category']
    Ordering_fields = ['amount', 'date']
    search_fields = ['category', 'amount']

    def get_queryset(self):
        return Transactions.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    

    @action(detail=False, methods=['get'])
    def summary(self, request):
        transactions = self.filter_queryset(self.get_queryset())

        total_income = sum(
            t.amount for t in transactions if t.type == 'income'
        )

        total_expense = sum(
            t.amount for t in transactions if t.type == 'expense'
        )

        balance = total_income - total_expense

        return Response({
            'income': total_income,
            'expense': total_expense,
            'balance': balance
        })

class RegisterView(APIView):
    throttle_classes = [RegisterThrottle]
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User created successfully"}, status=201)
        return Response(serializer.errors,status=400)
    
class CustomLoginView(TokenObtainPairView):
    throttle_classes = [LoginThrottle]    

class LogoutView(APIView):
    def post(self, request):
        try:
            refresh = request.data["refresh"]
            token = RefreshToken(refresh)
            token.blacklist()
            return Response({"message": "Logged out successfully"})
        except Exception:
            return Response({"error" : "Invalid token"}, status=400)

        