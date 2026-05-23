from django.urls import path
from ManageCash.views import *

urlpatterns = [
    path('', register_page, name='register_page'),
    path('login_page/', login_page, name='login_page'),
    path('dashboard_page/', dashboard_page, name='dashboard_page'),
    path('logout_page/', logout_page, name='logout_page'),
    path('profile/', updateProfilepage, name='profile'),
    path('cash_list/', cash_list, name='cash_list'),
    path('expence_list/', expence_list, name='expence_list'),
    path('add_cash/', add_cash, name='add_cash'),
    path('expence/', expence, name='expence'),
    path('update_expence/<str:id>', update_expence, name= 'update_expence'),
    path('update_cash/<str:id>', update_cash, name='update_cash'),
    path('delete_cash/<str:id>', delete_cash, name='delete_cash'),
    path('delete_expence/<str:id>', delete_expence, name = 'delete_expence'),
    

]