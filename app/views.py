from django.shortcuts import render,redirect
from django.views import View
from app.forms import SignUpForm,LoginForm,SchoolForm,StudentForm
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from app.models import School,Student




# from app.models import School
# Create your views here.

class Home(View):
    def get(self, request):
        return render(request,'home.html')

class Adminhome(View):
    def get(self, request):
        return render(request,'adminhome.html')

class Studenthome(View):
    def get(self, request):
        return render(request,'studenthome.html')


class Register(View):
    def post(self,request):
        form_instance=SignUpForm(request.POST)
        if(form_instance.is_valid()):
            form_instance.save()
            return redirect('login')

    def get(self,request):
        form_instance = SignUpForm()
        context = {'form': form_instance}
        return render(request, 'register.html',context)

class Userlogin(View):
    def get(self,request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, 'login.html', context)

    def post(self, request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            u = data['username']
            p = data['password']
            user = authenticate(username=u, password=p)
            if user and user.is_superuser == True:
                login(request, user)
                return redirect('adminhome')
            elif user and user.is_superuser == False:
                login(request, user)
                return redirect('studenthome')
            else:
                messages.error(request, "Invalid login details provided.")
                return redirect('login')

class AddSchool(View):
    def get(self, request):
        form_instance = SchoolForm()
        context = {'form': form_instance}
        return render(request, 'addschool.html',context)

    def post(self,request):
        form_instance=SchoolForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('viewschool')


class ViewSchool(View):
    def get(self,request):
        s=School.objects.all()
        context={'schools':s}
        return render(request, 'viewschool.html',context)

class Schooldetail(View):
    def get(self,request,i):
        s=School.objects.get(id=i)
        can_join=True
        is_student=False

        try:
            st=Student.objects.get(user=request.user)
            can_join=False
            if(st.school==s):
                is_student=True
        except:
            pass
        context={'school':s,'can_join':can_join,'is_student':is_student}
        return render(request, 'schooldetail.html',context)

class Studentjoin(View):
    def get(self, request,i):
        form_instance=StudentForm()
        context={'form':form_instance}
        return render(request,'studentjoin.html',context)

    def post(self,request,i):
        form_instance=StudentForm(request.POST)
        if(form_instance.is_valid()):
            st=form_instance.save(commit=False)
            #school
            s=School.objects.get(id=i)
            st.school=s
            #user
            u=request.user
            st.user=u
            st.save()

            return redirect('studenthome')

class Studentleave(View):
    def get(self,request):
        st=Student.objects.get(user=request.user)
        st.delete()
        return redirect('viewschool')


class Userlogout(View):
    def get(self,request):
        logout(request)
        return redirect('login')