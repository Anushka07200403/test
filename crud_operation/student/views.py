from django.shortcuts import render,HttpResponse,redirect
from .models import *
from .forms import personform

# Create your views here.


def index(request):
    p=personform()
    return render(request,"index.html",{'form':p})


def about(request):
    return render(request,"about.html")

def addition(request):
    if request.method=="POST":
        n1=request.POST["num1"]
        n2=request.POST["num2"]
        res=int(n1)+int(n2)
        return HttpResponse("Addition=%d"%res)
    else:
        return HttpResponse("Fail")
    
def registration(request):
    return render(request,"registration.html")

def formsave(request):
    if request.method=="POST":
        fn=request.POST["fullname"]
        em=request.POST["email"]
        ps=request.POST["password"]
        cn=request.POST["contact"]
        ad=request.POST["address"]
        photo=request.FILES["photo"]

        s=studentinfo(fullname=fn,email=em,password=ps,contact=cn,address=ad,photo=photo)
        s.save()#insert
        return redirect("/welcome")#url/path
    else:
        return redirect("/registration")
    
def welcome(request):
    data=studentinfo.objects.all().order_by('-id') #select * from student
    return render(request,"welcome.html",{'data':data})

# def deletestudent(request,id):
#     studentinfo.objects.filter(id=id).delete()
#     return redirect("/welcome")

def deletestudent(request):
        id=request.GET["id"]

        studentinfo.objects.filter(id=id).delete()
        return redirect("/welcome")


def profileupdate(request):
    id=request.GET["id"]
    data=studentinfo.objects.filter(id=id)
    return render(request,"profileupdate.html",{'data':data})

def profilesave(request):
    
    if request.method=="POST":
        id=request.POST["id"]
        fn=request.POST["fullname"]
        em=request.POST["email"]
        ps=request.POST["password"]
        cn=request.POST["contact"]
        ad=request.POST["address"]
        studentinfo.objects.filter(id=id).update(fullname=fn,email=em,password=ps,contact=cn,address=ad)
        return redirect("/welcome")
    else:
        return redirect("/welcome")



def login(request):
    return render(request,"login.html")

def logincheck(request):
    if request.method=="POST":
        em=request.POST["email"]
        ps=request.POST["password"]
        data=studentinfo.objects.filter(email=em,password=ps)
        if data:
            request.session["username"]=em #session start
            return redirect("/dashboard")
        else:
            return redirect("/login")
        

    else:
        return HttpResponse("Fail")
    
def dashboard(request):
    if request.session.get('username') is not None:
        email=request.session.get("username")
        data=studentinfo.objects.filter(email=email)
        return render(request,"dashboard.html",{'data':data})
    else:
       return render(request,"login.html")

def logout(request):
    del request.session["username"]#session end
    return redirect("/login")

def addcookie(request):
    res=HttpResponse("Cookie Set")
    res.set_cookie("name","anu")
    res.set_cookie("city","pune")
    return res

def viewcookie(request):
    n=request.COOKIES["name"]
    return HttpResponse("Name=%s"%n)

def fileupload(request):
    return render(request,"fileupload.html")

def filesave(request):
    if request.method=="POST":
        name=request.POST["name"]
        photo=request.FILES["photo"]
        e=employee(name=name,photo=photo)
        e.save()


         
        return HttpResponse("File uploaded successfully")
    else:
        return HttpResponse("Fail")
    
