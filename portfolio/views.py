
from django.shortcuts import render, redirect
from django.contrib import messages

from .models import (
    Profile,
    Education,
    Skill,
    Project,
    Experience,
    ContactMessage
)


def home(request):

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            messages.success(
                request,
                'Your message has been sent successfully!'
            )
        else:
            messages.error(
                request,
                'Please fill in all fields.'
            )

        return redirect('/#contact')

    context = {
        'profile': Profile.objects.first(),
        'education': Education.objects.all(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
        'experiences': Experience.objects.all(),
    }

    return render(request, 'portfolio/home.html', context)
