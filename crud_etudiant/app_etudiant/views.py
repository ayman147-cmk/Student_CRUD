from django.shortcuts import render , redirect
from app_etudiant.models import Tbl_Etudiant
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required 


def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) 
            return redirect('/retrive/')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})
#-------------------------------------------------------------------------------------------------------------------
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('/retrive/')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})
#-------------------------------------------------------------------------------------------------------------------

def logout_view(request):
    logout(request)
    return redirect('/login/')
 #-------------------------------------------------------------------------------------------------------------------

@login_required(login_url='/login/')
def retrive_all_etd(request):
    qs = Tbl_Etudiant.objects.all()
    context = {'etd_data': qs}
    return render(request, 'retrive.html', context)
 #-------------------------------------------------------------------------------------------------------------------


def creat(request):
    if request.method == 'POST':
        e_nom = request.POST.get('etd_nom')
        e_prenom = request.POST.get('etd_prenom')
        e_adresse = request.POST.get('etd_adresse')
        e_tel = request.POST.get('etd_tel')
        
        qs = Tbl_Etudiant.objects.create(
            nom=e_nom, 
            prenom=e_prenom, 
            adresse=e_adresse, 
            tel=e_tel
        )
        if qs:
            return redirect('/retrive/')
    else:
        return render(request, 'create_etudiant.html')

#----------------------------------------------------------------------------------------------------------
def delete_etd(request, etd_id):
    Tbl_Etudiant.objects.filter(id=etd_id).delete()
    
    return redirect('/retrive/')
#--------------------------------------------------------------------------------------------------------------
def update_emp(request, etd_id): 
    if request.method == 'POST':
        e_nom = request.POST.get('etd_nom')
        e_prenom = request.POST.get('etd_prenom')
        e_adresse = request.POST.get('etd_adresse')
        e_tel = request.POST.get('etd_tel')
        
        Tbl_Etudiant.objects.filter(id=etd_id).update(
            nom=e_nom,
            prenom=e_prenom,
            adresse=e_adresse,
            tel=e_tel
        )
        return redirect('/retrive/') 

    qs = Tbl_Etudiant.objects.get(id=etd_id)
    return render(request, 'update.html', {'etd_update_data': qs})

