from django.db import models
class Categorie(models.Model):
    libelle = models.CharField(max_length=100)
    niveau_scolaire = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.libelle} ({self.niveau_scolaire})"

class Fournisseur(models.Model):
    nom_societe = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    delai_livraison = models.IntegerField(help_text="Délai en jours")

    def __str__(self):
        return self.nom_societe

class Uniforme(models.Model):
    
    CHOIX_TAILLES = [
        ('S', 'S'),
        ('M', 'M'),
        ('L', 'L'),
        ('XL', 'XL'),
    ]

    type_tenue = models.CharField(max_length=100) 
    taille = models.CharField(max_length=5, choices=CHOIX_TAILLES)
    couleur = models.CharField(max_length=50)
    quantite = models.PositiveIntegerField(default=0)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.type_tenue} - {self.taille} - {self.couleur}"
