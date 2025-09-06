from django.shortcuts import render, redirect
from .models import Lead
from .forms import LeadForm
from rest_framework import viewsets
from .serializers import LeadSerializer


def lead_capture(request):
    if request.method == 'POST':
        form = LeadForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lead_list')
    else:
        form = LeadForm()
    return render(request, 'lead_form.html', {'form': form})


# Lead List
def lead_list(request):
    leads = Lead.objects.all().order_by('-created_at')
    return render(request, 'lead_list.html', {'leads': leads})


class LeadViewSet(viewsets.ModelViewSet):
    queryset = Lead.objects.all().order_by('-created_at')
    serializer_class = LeadSerializer


# Lead Capture Form
