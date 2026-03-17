from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework import generics, permissions, viewsets, status, filters
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticated


from .models import (
    UserProfile, DailyActivity, workout, Sleep, Bodystate,
    MealTraking, DietPlan, PremiumMembership, BMIRecord
)
from .serializers import (
    UserSerializer, UserprofileSerializer, DailyActivitySerializer,
    WorkoutSerializer, SleepSerializer, BodystateSerializer,
    MealTrakingSerializer, DietPlanSerializer, PremiumMembershipSerializer,
    BMIRecordSerializer
)
from .permissions import IsAdminOrReadOnly, IsOwnerOrReadOnly


class Register_API(generics.CreateAPIView):
    serializer_class = UserSerializer


class login_api(generics.GenericAPIView):
    serializer_class = UserSerializer

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token)
            }, status=status.HTTP_200_OK)
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)


class Logout_API(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data['refresh']
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"detail": "Logout successfully"})
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class Profile_API(generics.RetrieveUpdateAPIView):
    serializer_class = UserprofileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return UserProfile.objects.get(user=self.request.user)


class DailyActivityViewSet(viewsets.ModelViewSet):
    serializer_class = DailyActivitySerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["date", "steps", "calories"]
    search_fields = ["date"]
    ordering_fields = ["date", "steps", "calories"]
    
    def get_queryset(self):
        # Only show activities of the logged-in user
        return DailyActivity.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        # Automatically assign the logged-in user
        serializer.save(user=self.request.user)

class WorkoutViewSet(viewsets.ModelViewSet):
    queryset = workout.objects.all()
    serializer_class = WorkoutSerializer
    permission_classes = [IsOwnerOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["workout_type", "duration_mins"]
    search_fields = ["workout_type"]
    ordering_fields = ["duration_mins"]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class SleepViewSet(viewsets.ModelViewSet):
    queryset = Sleep.objects.all()
    serializer_class = SleepSerializer
    permission_classes = [IsOwnerOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["date", "sleep_hours", "deep_sleep_hours", "light_sleep_hours"]
    search_fields = ["date"]
    ordering_fields = ["sleep_hours", "deep_sleep_hours", "light_sleep_hours"]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BodystateViewSet(viewsets.ModelViewSet):
    queryset = Bodystate.objects.all()
    serializer_class = BodystateSerializer
    permission_classes = [IsOwnerOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["date", "weight_kg", "bmi"]
    search_fields = ["date"]
    ordering_fields = ["date", "weight_kg", "bmi"]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
class MealtrackingViewSet(viewsets.ModelViewSet):
    queryset = MealTraking.objects.all()
    serializer_class = MealTrakingSerializer
    permission_classes = [IsOwnerOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["date", "meal_type", "Food_name"]
    search_fields = ["Food_name", "meal_type"]
    ordering_fields = ["protein_g", "carbs_g", "fat_g"]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class DietPlanViewSet(viewsets.ModelViewSet):
    queryset = DietPlan.objects.all()
    serializer_class = DietPlanSerializer
    permission_classes = [IsAdminOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["date", "meal_type"]
    search_fields = ["food_name", "meal_type"]
    ordering_fields = ["date", "protein_g", "carbs_g", "fat_g"]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PermiumMembershipViewSet(viewsets.ModelViewSet):
    queryset = PremiumMembership.objects.all()
    serializer_class = PremiumMembershipSerializer
    permission_classes = [IsOwnerOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["is_premium", "purchase_date", "expiry_date"]
    search_fields = ["user__username"]
    ordering_fields = ["purchase_date", "expiry_date"]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BMIRecordView(viewsets.ModelViewSet):
    queryset = BMIRecord.objects.all()
    serializer_class = BMIRecordSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["date", "weight_kg", "height_cm", "bmi"]
    search_fields = ["date"]
    ordering_fields = ["date", "bmi"]

    def get_queryset(self):
        return BMIRecord.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        weight = float(self.request.data.get('weight_kg'))
        height_cm = float(self.request.data.get('height_cm'))
        height_m = height_cm / 100
        bmi = weight / (height_m ** 2)
        serializer.save(user=self.request.user, bmi=bmi)
