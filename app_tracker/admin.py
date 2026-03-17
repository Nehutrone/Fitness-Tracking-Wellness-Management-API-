from django.contrib import admin
# Register your models here.
from .models import UserProfile, DailyActivity, workout,Sleep, Bodystate,MealTraking,PremiumMembership

admin.site.register(UserProfile)
admin.site.register(DailyActivity)
admin.site.register(workout)
admin.site.register(Sleep)
admin.site.register(Bodystate)
admin.site.register(MealTraking)
admin.site.register(PremiumMembership)


admin.site.site_header='FITNESS TRACKER'
admin.site.site_title='FITNESS TRACKER'
admin.site.index_title='FITNESS Application'







