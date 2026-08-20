from django.urls import path
from . import views
from .api_view import StudentAPIView

urlpatterns= [
    path("",views.home,name='home'),
    path('create/',views.create,name='create'),
    path('delete/<int:id>/',views.delete,name='delete'),
    path('update/<int:id>/',views.update,name='update'),
    path('api/<int:id>', StudentAPIView.as_view(), name="api" )
]