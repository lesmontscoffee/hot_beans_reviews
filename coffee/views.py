# views.py
from django.views.generic import ListView
from staffs.models import Staff
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib import messages
from tables.models import Table
class HomeView(ListView):
    template_name = "home.html"
    context_object_name = "staff_tables"

    def get_queryset(self):
        staff_id = self.request.session.get('staff_id')
        if staff_id:
            # Lấy danh sách table do chính staff này tạo
            return Table.objects.filter(staff_id=staff_id, is_reviewed=False)
        return Table.objects.none()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Home page"
        # context["page_content"] = self.page
        return context
class FELoginView(View):
    template_name = 'layouts/login.html'

    def get(self, request):
        if 'staff_id' in request.session:
            return redirect('home_page')
        return render(request, self.template_name)
    
    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')

        if all([username, password]):
            try:
                staff = Staff.objects.get(name=username)
                if staff.check_password(password) and staff.is_active:
                    request.session['staff_id'] = str(staff.id)
                    request.session['staff_name'] = staff.name
                    return redirect('home_page')
                else:
                    messages.error(request, 'Invalid username or password.')
            except Staff.DoesNotExist:
                messages.error(request, 'User not found.')
        else:
            messages.error(request, 'Please fill in all fields.')
        return render(request, self.template_name)


class ChangePasswordView(View):
    template_name = 'layouts/change_password.html'

    def get(self, request):
        if 'staff_id' not in request.session:
            return redirect('login_fe')
        return render(request, self.template_name)

    def post(self, request):
        staff_id = request.session.get('staff_id')
        try:
            staff = Staff.objects.get(id=staff_id)
            old_password = request.POST.get('old_password')
            new_password = request.POST.get('new_password')
            confirm_password = request.POST.get('confirm_password')

            if not all([old_password, new_password, confirm_password]):
                messages.error(request, 'Please fill in all fields')
                return render(request, self.template_name)

            if new_password != confirm_password:
                messages.error(request, 'New password and confirm password do not match')
                return render(request, self.template_name)

            if not staff.check_password(old_password):
                messages.error(request, 'Old password is incorrect')
                return render(request, self.template_name)

            staff.password = new_password
            staff.save()

            # Logout sau khi đổi mật khẩu
            request.session.flush()
            messages.success(request, 'Password changed successfully! Please login again.')
            return redirect('login_fe')

        except Staff.DoesNotExist:
            request.session.flush()
            return redirect('login_fe')

# LOGOUT (Bổ sung cho hoàn thiện)
def logout_account_fe(request):
    request.session.flush()
    return redirect('home_page')

class TableCreateView(View):
    template_name = 'layouts/table_create.html'

    def get(self, request):
        if 'staff_id' not in request.session:
            return redirect('login_fe')
        return render(request, self.template_name)

    def post(self, request):
        staff_id = request.session.get('staff_id')
        table_number = request.POST.get('table_number')
        # Lấy danh sách các checkbox đã chọn cho conditions
        conditions = request.POST.getlist('conditions') 

        if table_number:
            staff = Staff.objects.get(id=staff_id)
            Table.objects.create(
                table_number=table_number,
                staff=staff,
                conditions=conditions, # Lưu list ['ordered drink', 'ordered food']
                is_reviewed=False
            )
            messages.success(request, 'Table created successfully!')
            return render(request, self.template_name)
        
        messages.error(request, 'Please enter table number.')
        return render(request, self.template_name)

class TableUpdateView(View):
    template_name = 'layouts/table_update.html'

    def get(self, request, pk):
        table = get_object_or_404(Table, pk=pk)
        return render(request, self.template_name, {'table': table})

    def post(self, request, pk):
        table = get_object_or_404(Table, pk=pk)
        table_number = request.POST.get('table_number')
        conditions = request.POST.getlist('conditions')
        table.table_number = table_number
        table.conditions = conditions
        table.save()
        messages.success(request, 'Table updated successfully!')
        return render(request, self.template_name, {'table': table})
class TableReviewView(View):
    template_name = 'layouts/review.html'

    def get(self, request, pk):
        table = get_object_or_404(Table, pk=pk)
        is_ordered_drink = "ordered drink" in (table.conditions or [])
        is_ordered_food = "ordered food" in (table.conditions or [])
        return render(request, self.template_name, {'table': table, 'is_ordered_drink': is_ordered_drink, 'is_ordered_food': is_ordered_food})

    def post(self, request, pk):
        table = get_object_or_404(Table, pk=pk)
        
        # Thu thập dữ liệu đánh giá
        review_data = {
            "visit_count": request.POST.get('visit_count'),
            "service": {
                "rating": request.POST.get('service_rating'),
                "note": request.POST.get('service_note')
            },
            "food": {
                "rating": request.POST.get('food_rating'),
                "note": request.POST.get('food_note')
            },
            "drink": {
                "rating": request.POST.get('drink_rating'),
                "note": request.POST.get('drink_note')
            }
        }

        table.review_content = review_data
        table.is_reviewed = True # Đánh dấu đã review để ẩn khỏi danh sách
        table.save()

        messages.success(request, 'Thank you for your feedback!')
        return render(request, self.template_name)