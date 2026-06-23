from django.shortcuts import render
def webpage(request):
    if request.GET:
        email = request.GET.get('email')
        return render(request,'form-data.html',{
            'formData':request.GET,
            'email': email
        })
    return render(request,'forms.html' )