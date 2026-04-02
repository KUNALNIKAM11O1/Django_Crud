from django.urls import path

from . views import Home,About,Services,Contact,delete,edit

urlpatterns = [
    path('',Home),
    path('about/',About),
    path('services/',Services),
    path('contact/',Contact),

    path('delete/<int:id>', delete,name='delete'),

    path('edit/<int:id>', edit,name='edit')

]