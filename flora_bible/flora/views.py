from django.shortcuts import render

# Create your views here.

def flora_list(request):
	return render(request,'flora/flora_list.html')
