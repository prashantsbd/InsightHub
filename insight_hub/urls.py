from django.urls import path
from .views import views, accounts,api_accounts,api_views

urlpatterns = [
    path('',views.dashboard,name="dashboard"),
    path('register/',accounts.register_page,name="register"),
    path('login/',accounts.login_page,name="login"),

    path("api/register/", api_accounts.register_api, name="register_api"),
    path("api/login/",api_accounts.login_api,name="login_api"),
    path("api/logout_api/",api_accounts.logout_api, name="logout_api"),
    path("api/upload_csv/",api_views.upload_csv,name="upload_csv"),
    path("api/create_dashboard/",api_views.create_dashboard,name="create_dashboard")

]