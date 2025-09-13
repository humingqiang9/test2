
from django.shortcuts import render

def sample_view(request):
    context = {
        'message': 'Hello from the randomly named view file!',
    }
    return render(request, 'sample.html', context)
