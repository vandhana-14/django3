from django.shortcuts import render

# Create your views here.
def home(request):
    datas = [{'name':'Sathya','age':True},{'name':'Pugal','age':True},{'name':'Ken', 'age':False}]
    return render(request,'index.html', {'datas':datas})

def add(request):
    num1 = int(request.POST['num1'])
    num2 = int(request.POST['num2'])
    sum = num1+num2
    return render(request, 'result.html', {'answer':sum})