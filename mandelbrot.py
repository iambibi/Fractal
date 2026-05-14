import matplotlib.pyplot as plt
from math import *

"""
Programme générant un Ensemble de Mandelbrot
https://fr.wikipedia.org/wiki/Ensemble_de_Mandelbrot
"""

class Complexe:
    """Représentation d'un nombre complexe, supportant les additons, multiplications

    Formules trouvés via https://fr.wikiversity.org/wiki/Calcul_avec_les_nombres_complexes/Op%C3%A9rations_sous_forme_alg%C3%A9brique
    Module : https://fr.wikipedia.org/wiki/Module_d%27un_nombre_complexe
    """
    def __init__(self, partie_reele:int, partie_imaginaire:int):
        self.partie_reele=partie_reele
        self.partie_imaginaire=partie_imaginaire

    def get(self)->tuple:
        """
        Représente un nombre complexe via un tuple
        """
        return (self.partie_reele, self.partie_imaginaire)

    def carre(self)->"Complexe":
        """
        Fait le carré d'un nombre complexe (c)²
        """
        r, i = self.get()
        return Complexe(r*r - i*i, 2*r*i)
    
    def addition(self, c2:"Complexe")->"Complexe":
        """
        L'addition d'un nombre complexe est représenté par
        """
        return Complexe(self.get()[0] + c2.get()[0], self.get()[1] + c2.get()[1])
    
    def module(self):
        """
        Le module d'un nombre est réprésenté par :
        - racine_carré(a² + b²)
        """
        return sqrt(self.partie_reele**2 + self.partie_imaginaire**2)
    

def suite_z(z:Complexe, c:Complexe):
    """
    (Zn) : n² + c
    """
    return z.carre().addition(c)

# propriété de l'image
largeur, hauteur = 500, 500
max_iter = 500

# recarder l'image
x_min, x_max = -2, 1
y_min, y_max = -1.5, 1.5

# création de l'image
image = [[0] * largeur for _ in range(hauteur)]

# remplissage de l'image
for i in range(largeur):
    for j in range(hauteur):
        x = x_min + (i / largeur) * (x_max - x_min)
        y = y_min + (j / hauteur) * (y_max - y_min)

        # Création de nos nombres complexes
        c = Complexe(x, y)
        z = Complexe(0, 0) # z est notre suite à l'état Z(0)=0 sour forme d'un nombre complexe pour simplifier le systeme

        iteration = 0

        # on vérifie si la suite z ten
        while z.module() <= 2 and iteration < max_iter:
            z = suite_z(z, c)
            iteration += 1

        image[j][i] = iteration

# affichage
# cmap trouvé sur https://matplotlib.org/stable/gallery/color/colormap_reference.html
plt.imshow(image, cmap='hot')
plt.title("Ensemble de Mandelbrot")
plt.axis('off')
plt.show()