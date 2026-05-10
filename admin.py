from django.contrib import admin
from .models import Categorie, Fournisseur, Uniforme

@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('libelle', 'niveau_scolaire')
    search_fields = ('libelle', 'niveau_scolaire')

@admin.register(Fournisseur)
class FournisseurAdmin(admin.ModelAdmin):
    list_display = ('nom_societe', 'contact', 'delai_livraison')
    search_fields = ('nom_societe',)

@admin.register(Uniforme)
class UniformeAdmin(admin.ModelAdmin):
    list_display = ('type_tenue', 'taille', 'couleur', 'quantite', 'categorie')
    list_filter = ('categorie', 'taille')
    search_fields = ('type_tenue', 'couleur')
    list_editable = ('quantite',)
