from django.shortcuts import render

def blog_list(request):
    return render(request, 'list.html')

def blog_detail(request):
    return render(request, 'detail.html')
