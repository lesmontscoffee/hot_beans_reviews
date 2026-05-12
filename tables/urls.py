from django.urls import path

from tables.views import TableListView

urlpatterns = [
    path('', TableListView.list_tables, name='table-list'),
    path('create/', TableListView.create_table, name='table-create'),
    path('<uuid:pk>/update/', TableListView.update_table, name='table-update'),
    path('<uuid:pk>/delete/', TableListView.delete_table, name='table-delete'),
    # path('import-excel/', TableListView.import_excel, name='table-import-excel'),
    # path('scan-pdf/', TableListView.scan_pdf, name='table-scan-pdf'),
    # path('export-excel/', TableListView.export_excel, name='table-export-excel'),
]
