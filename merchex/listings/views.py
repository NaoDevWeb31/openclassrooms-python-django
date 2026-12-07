from django.http import HttpResponse
from django.shortcuts import render


def hello(request):
    return HttpResponse('<h1>Hello Django!</h1>')


def about(request):
    return HttpResponse('<h1>À propos</h1> <p>Nous adorons merch !</p>')


def listing_list(request):
    return HttpResponse('<h1>Annonces</h1> <p>Liste de nos articles.</p>')


def contact(request):
    return HttpResponse(
        '<h1>Contactez-nous</h1> '
        '<p>Nous serions ravis de vous entendre !</p>'
    )
