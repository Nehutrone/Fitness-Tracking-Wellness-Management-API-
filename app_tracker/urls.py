
from django.urls import path
from .import views

urlpatterns = [
    path('signup/',views.sign_up,name='sign_up-as'),
    path('signin/',views.sign_in,name='sign_in-as'),
    path('logout/',views.sign_out,name='sign_out-as'),
    path('dashboard/',views.dashboard,name='dashboard-as'),
    path('profile/',views.profile_view,name='profile-as'),
    path('profile_edit/',views.profile_edit,name='profile_edit-as'),
    path('profile_delete/',views.profile_delete,name='profile_delete-as')
]
