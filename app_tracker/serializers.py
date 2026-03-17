from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile,DailyActivity,workout,Sleep,Bodystate,MealTraking,DietPlan,PremiumMembership,BMIRecord
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password']  # create_user automatically hashes password
        )
        return user
    

class UserprofileSerializer(serializers.ModelSerializer):
    user=UserSerializer(read_only=True)
    class Meta:
        model=UserProfile
        fields='__all__'



class DailyActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = DailyActivity
        fields = '__all__'

class WorkoutSerializer(serializers.ModelSerializer):
    class Meta:
        model = workout
        fields = '__all__'

class SleepSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sleep
        fields = '__all__'

class BodystateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bodystate
        fields = '__all__'

class MealTrakingSerializer(serializers.ModelSerializer):
    class Meta:
        model = MealTraking
        fields = '__all__'

class DietPlanSerializer(serializers.ModelSerializer):
    class Meta :
        model=DietPlan
        fields='__all__'

class PremiumMembershipSerializer(serializers.ModelSerializer):
    class Meta:
        model = PremiumMembership
        fields = '__all__'


class BMIRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = BMIRecord
        fields = ['id', 'weight_kg', 'height_cm', 'bmi', 'date']
        read_only_fields = ['bmi', 'date']
