from django.http import JsonResponse, HttpResponse
from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q, Sum, FloatField
from django.db.models.functions import Cast
from django.urls import reverse

from .models import Table
from staffs.models import Staff

import os
from django.core.files.storage import default_storage
from django.contrib.auth.decorators import login_required
import pandas as pd
from coffee.helpers import extract_fields_from_pdf
import openpyxl
import datetime
# Table Views
class TableListView:
    @login_required(login_url="login_cms")
    def list_tables(request):
        per_page_options = [10, 25, 50, 100]

        per_page = request.GET.get('per_page', 10)

        query_table_number_search = request.GET.get('table_number_search')
        
        tables = Table.objects.all().order_by('-created_at')
        
        if query_table_number_search:
            tables = tables.filter(
                Q(table_number__icontains=query_table_number_search)
            )
       
        paginator = Paginator(tables, per_page)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        return render(request, 'tables/list.html', {'tables': page_obj, 'per_page_options': per_page_options, 'per_page': int(per_page)})
    
    @login_required(login_url="login_cms")
    def create_table(request):
        if request.method == 'POST':
            try:
                # Lấy dữ liệu từ request.POST
                table_number = request.POST.get('table_number')
                staff = request.POST.get('staff')
                
                staff_instance = Staff.objects.get(name=staff)
                table = Table(
                    table_number=table_number,
                    staff=staff_instance,
                )
                table.save()
                
                return JsonResponse({
                    'status': 'success',
                    'message': 'Create table success!',
                    'redirect': reverse('table-list')
                })
            except Exception as e:
                print("Error:", str(e))  # Debug log
                return JsonResponse({
                    'status': 'error',
                    'message': f'Error when creating table: {str(e)}'
                }, status=400)  
        
        return render(request, 'tables/create.html')
    
    @login_required(login_url="login_cms")
    def update_table(request, pk):
        table = get_object_or_404(Table, pk=pk)
        if request.method == 'POST':
            try:               
                table_number = request.POST.get('table_number')
                staff = request.POST.get('staff')
        
                staff_instance = Staff.objects.get(name=staff)
                table.table_number = table_number
                table.staff = staff_instance

                table.save()
                return JsonResponse({
                    'status': 'success',
                    'message': 'Edit table success!',
                    'redirect': reverse('table-list')
                })
            except Exception as e:
                return JsonResponse({
                    'status': 'error',
                    'message': f'Error when updating table: {str(e)}'
                }, status=400)
        
        return render(request, 'tables/update.html', {'table': table})

    @login_required(login_url="login_cms")
    def delete_table(request, pk):
        table = get_object_or_404(Table, pk=pk)
        if request.method == 'POST':
            try:    
                table.delete()
                return JsonResponse({
                    'status': 'success',
                    'message': 'Delete table success!',
                }, status=200)
            except Exception as e:
                return JsonResponse({
                    'status': 'error',
                    'message': f'Error when deleting table: {str(e)}',
                }, status=400)