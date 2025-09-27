from . import views
from django.urls import path

urlpatterns = [
    path('register',views.Register,name='register'),
    path('',views.Login , name="login"),
    path('main_view',views.mainView , name="mainView"),
    path('logout' , views.Logout , name="logout"),
    path('<str:id>',views.redirection , name="redirection"),
    path('Xibille/myInfo',views.redirectToMyInfo , name="myInfo")
]