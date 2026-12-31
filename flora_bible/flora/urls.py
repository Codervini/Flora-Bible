from django.urls import path
from . import views


urlpatterns = [
	path('',views.flora_list)
]
