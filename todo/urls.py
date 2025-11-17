from django.urls import path
from .views import (HomeView,AboutView,ContactView,UserLoginView,UserLogoutView,SignUpView,TaskListView,TaskDetailView,TaskDeleteView,TaskCreateView,TaskupdateView)


urlpatterns=[
    path("Home/",HomeView.as_view(),name="home"),
    path("about/",AboutView.as_view(),name="about"),
    path("contact/",ContactView.as_view(),name="contact"),
    path("",UserLoginView.as_view(),name="login"),
    path("logout/",UserLogoutView.as_view(),name="logout"),
    path("signup/",SignUpView.as_view(),name="signup"),
    path("task/",TaskListView.as_view(),name="task-list"),
    path("tasks/<int:pk>/",TaskDetailView.as_view(),name="task-detail"),
    path("tasks/<int:pk>/delete/",TaskDeleteView.as_view(),name="task-delete"),
    path("tasks/add/",TaskCreateView.as_view(),name="task-create"),
    path("tasks/<int:pk>/edit",TaskupdateView.as_view(),name="task-update"),
]