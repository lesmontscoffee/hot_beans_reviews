from django.http import JsonResponse
from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from django.urls import reverse

from .models import Staff
from django.contrib.auth.decorators import login_required
# Staff Views
class StaffListView:
    @login_required(login_url="login_cms")
    def list_staffs(request):
        per_page_options = [10, 25, 50, 100]

        per_page = request.GET.get('per_page', 10)

        query_name_search = request.GET.get('name_search')
        staffs = Staff.objects.all().order_by('-created_at')
        
        if query_name_search:
            staffs = staffs.filter(
                Q(name__icontains=query_name_search)
            )
            
        paginator = Paginator(staffs, per_page)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        return render(request, 'staffs/list.html', {'staffs': page_obj, 'per_page_options': per_page_options, 'per_page': int(per_page),})
    
    @login_required(login_url="login_cms")
    def create_staff(request):
        if request.method == 'POST':
            try:
                # Lấy dữ liệu từ request.POST
                name = request.POST.get('name')
                password = request.POST.get('password')
                
                staff = Staff(
                    name=name,
                    password=password,
                )
                staff.save()
                
                return JsonResponse({
                    'status': 'success',
                    'message': 'Create staff success!',
                    'redirect': reverse('staff-list')
                })
            except Exception as e:
                print("Error:", str(e))  # Debug log
                return JsonResponse({
                    'status': 'error',
                    'message': f'Error when creating staff: {str(e)}'
                }, status=400)  
        
        return render(request, 'staffs/create.html')
    
    @login_required(login_url="login_cms")
    def update_staff(request, pk):
        staff = get_object_or_404(Staff, pk=pk)
        if request.method == 'POST':
            try:               
                name = request.POST.get('name')
                password = request.POST.get('password')

                staff.name = name
                staff.password = password

                staff.save()
                return JsonResponse({
                    'status': 'success',
                    'message': 'Edit staff success!',
                    'redirect': reverse('staff-list')
                })
            except Exception as e:
                return JsonResponse({
                    'status': 'error',
                    'message': f'Error when updating staff: {str(e)}'
                }, status=400)
        
        return render(request, 'staffs/update.html', {'staff': staff})

    @login_required(login_url="login_cms")
    def delete_staff(request, pk):
        staff = get_object_or_404(Staff, pk=pk)
        if request.method == 'POST':
            try:    
                staff.delete()
                return JsonResponse({
                    'status': 'success',
                    'message': 'Delete staff success!',
                }, status=200)
            except Exception as e:
                return JsonResponse({
                    'status': 'error',
                    'message': f'Error when deleting staff: {str(e)}',
                }, status=400)