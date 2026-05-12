from django.urls import path

from staffs.views import StaffListView

urlpatterns = [
    path('', StaffListView.list_staffs, name='staff-list'),
    path('create/', StaffListView.create_staff, name='staff-create'),
    path('<uuid:pk>/update/', StaffListView.update_staff, name='staff-update'),
    path('<uuid:pk>/delete/', StaffListView.delete_staff, name='staff-delete'),
]
