from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api import (
    Register_API, login_api, Logout_API, Profile_API,
    DailyActivityViewSet, WorkoutViewSet, SleepViewSet,
    BodystateViewSet, MealtrackingViewSet, DietPlanViewSet,
    PermiumMembershipViewSet, BMIRecordView
)

router = DefaultRouter()    #it automatically genrate urls for viewset
router.register('daily_activity', DailyActivityViewSet, basename='daily_activity')    #route.register()   is create a group[ of api and and create auto genrate crud
router.register('workout', WorkoutViewSet, basename='workout')
router.register('sleep', SleepViewSet, basename='sleep')
router.register('body_state', BodystateViewSet, basename='body_state')
router.register('meal_tracking', MealtrackingViewSet, basename='meal_tracking')
router.register('diet_plan', DietPlanViewSet, basename='diet_plan')
router.register('premium_membership', PermiumMembershipViewSet, basename='premium_membership')
router.register('bmi', BMIRecordView, basename='bmi')



urlpatterns = [
    path('register/', Register_API.as_view(), name='register'),
    path('login/', login_api.as_view(), name='login'),
    path('logout/', Logout_API.as_view(), name='logout'),
    path('profile/', Profile_API.as_view(), name='profile'),
    path('', include(router.urls)),

]




