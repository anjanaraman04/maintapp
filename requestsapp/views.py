from django.shortcuts import render, redirect, get_object_or_404
from .models import MaintenanceRequest
from .forms import MaintenanceRequestForm

def home(request):
    requests_list = MaintenanceRequest.objects.all().order_by('-id')
    update_id = request.GET.get('edit')

    if update_id and update_id.isdigit():
        req = get_object_or_404(MaintenanceRequest, pk=update_id)
        form = MaintenanceRequestForm(instance=req)
    else:
        form = MaintenanceRequestForm()

    if request.method == 'POST':
        update_id = request.POST.get('update_id')

        if update_id and update_id.isdigit():
            req = get_object_or_404(MaintenanceRequest, pk=update_id)
            form = MaintenanceRequestForm(request.POST, instance=req)
        else:
            form = MaintenanceRequestForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')

    return render(request, 'home.html', {
        'form': form,
        'requests': requests_list,
        'update_id': update_id,
    })


def delete_request(request, pk):
    req = get_object_or_404(MaintenanceRequest, pk=pk)
    req.delete()
    return redirect('home')