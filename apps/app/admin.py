from django.contrib import admin
from .models import ViaCep

class ViaCepAdmin(admin.ModelAdmin):
    list_display = ('cep', 'logradouro', 'bairro', 'localidade', 'uf')
    search_fields = ('cep', 'logradouro', 'bairro', 'localidade', 'uf')

admin.site.register(ViaCep, ViaCepAdmin)
