from django.shortcuts import render
from django.http import HttpResponse

def template_view(request):
    """
    A Django view that renders a template
    """
    context = {
        'title': 'Django Template View',
        'message': 'Hello from the Django view!',
    }
    return render(request, 'my_template.html', context)

def another_view(request):
    """
    Another Django view that renders a different template
    """
    context = {
        'items': ['apple', 'banana', 'orange'],
    }
    return render(request, 'list_template.html', context)