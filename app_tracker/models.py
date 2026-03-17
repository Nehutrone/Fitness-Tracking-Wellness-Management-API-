from django.db import models
from django.contrib.auth.models import User
# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    profile_pic = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    full_name = models.CharField(max_length=50, blank=True, null=True)
    age = models.IntegerField(null=True, blank=True)

    gender = models.CharField(
        max_length=10,
        choices=[
            ('Male', 'Male'),
            ('Female', 'Female'),
            ('Other', 'Other'),
        ],
        null=True,
        blank=True
    )

    height = models.FloatField(null=True, blank=True)    # in cm
    weight = models.FloatField(null=True, blank=True)    # in kg

    activity_level = models.CharField(
        max_length=20,
        choices=[
            ('Sedentary', 'Sedentary'),
            ('Light', 'Light Activity'),
            ('Moderate', 'Moderate Activity'),
            ('Active', 'Active'),
            ('Very Active', 'Very Active'),
        ],
        null=True,
        blank=True
    )

    goal = models.CharField(
        max_length=20,
        choices=[
            ('weight_loss', 'Weight Loss'),
            ('muscle_gain', 'Muscle Gain'),
            ('maintain', 'Maintain Weight'),
        ],
        null=True,
        blank=True
    )

    target_weight = models.FloatField(null=True, blank=True)   # Goal weight in KG
    daily_calorie_goal = models.IntegerField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username


class DailyActivity(models.Model):
    user=models.ForeignKey(User,on_delete= models.CASCADE)
    date =models.DateField()
    steps=models.IntegerField()
    calories=models.IntegerField()
    active_minutes=models.IntegerField()
    distance_km=models.FloatField()
    water_intake_liters=models.FloatField()


    def __str__(self):
        return f'{self.user.username} {self.date}'


class workout(models.Model):
    WORKOUT_TYPES=(
        ('cardio','Cardio'),
        ('Strength','Strength Training'),
        ('Yoga','Yoga'),
        ('Walking','Walking'),
    )
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    date=models.DateField()
    workout_type=models.CharField(max_length=10,choices=WORKOUT_TYPES)
    duration_mins=models.IntegerField()
    calories_burned=models.IntegerField()

    def __str__(self):
        return f'{self.user.username} - {self.workout_type} '



class Sleep(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    date=models.DateField()
    sleep_hours=models.FloatField()
    deep_sleep_hours=models.FloatField()
    light_sleep_hours=models.FloatField()

    def __str__(self):
        return f'{self.user.username} {self.date}'
    


class Bodystate(models.Model):
    user= models.ForeignKey(User,on_delete=models.CASCADE)
    date=models.DateField()
    weight_kg=models.FloatField()
    bmi=models.FloatField()

    def __str__(self):
        return f'{self.user.username} {self.date}'




class  MealTraking(models.Model):
    Meal_types=(
        ('Breakfast','Breakfast'),
        ('Lunch','Lunch'),
        ('Dinner','Dinner'),
        ('Snack','Snack'),
    )

    user=models.ForeignKey(User,on_delete=models.CASCADE)
    date=models.DateField()
    meal_type=models.CharField(max_length=40,choices=Meal_types)
    Food_name=models.CharField(max_length=20)
    protein_g= models.FloatField()
    carbs_g=models.FloatField()
    fat_g=models.FloatField()


    def __str__(self):
        return f'{self.user.username}-{self.meal_type} ({self.date})'
      


class DietPlan(models.Model):
    MEAL_TYPES = (
        ('Breakfast', 'Breakfast'),
        ('Lunch', 'Lunch'),
        ('Dinner', 'Dinner'),
        ('Snack', 'Snack'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    meal_type = models.CharField(max_length=20, choices=MEAL_TYPES)
    food_name = models.CharField(max_length=100)

    calories = models.FloatField(null=True, blank=True)
    protein_g = models.FloatField(null=True, blank=True)
    carbs_g = models.FloatField(null=True, blank=True)
    fat_g = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.meal_type} ({self.date})"

class PremiumMembership(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_premium = models.BooleanField(default=False)
    purchase_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - Premium: {self.is_premium}"

class BMIRecord(models.Model):
    
     user=models.ForeignKey(User,on_delete=models.CASCADE) 
     date=models.DateField(auto_now_add=True) 
     weight_kg=models.FloatField() 
     height_cm=models.FloatField() 
     bmi=models.FloatField()











































































