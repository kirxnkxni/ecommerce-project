from django.shortcuts import render,HttpResponse
from.models import *

# def sample(req):
#     return HttpResponse('hello') 

# def about(req):
#     result=student.objects.all()
#     return render(req,'sample.html',{'name':result})

from django.core.mail import send_mail
from django.conf import settings

def mail_send(req):
    if req.method=='POST':
        to_email=req.POST.get('to_email')
        subject=req.POST.get('subject')
        message=req.POST.get('message')

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [to_email],
            fail_silently=False
        )
        return render(req,'email.html',{'success':True})

    return render(req,'email.html')

def modal_Send(req):
    return render(req,'modal.html')
    

