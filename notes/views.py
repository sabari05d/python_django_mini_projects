from django.shortcuts import render, redirect
from .models import Notes
# Create your views here.


def notes(request):

    if request.method == "POST":
        title = request.POST.get('title')
        if title:
            Notes.objects.create(title=title)
            return redirect('/notes')

    notes = Notes.objects.all()
    return render(request, 'notes.html', {'notes': notes})


def delete(request, id):
    Notes.objects.get(id=id).delete()
    return redirect('/notes')
