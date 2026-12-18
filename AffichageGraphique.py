
import numpy as np
import cv2

from Terrain import Terrain, Case


class AffichageGraphique:

    def __init__(self, taille_case=40):
        self.taille_case = taille_case

    def afficher_terrain(self, terrain):

        hauteur = terrain.hauteur
        largeur = terrain.largeur

        image = np.ones(
            (hauteur * self.taille_case,
             largeur * self.taille_case, 3),
            dtype=np.uint8
        ) * 255

        couleurs = {
            Case.VIDE: (255, 255, 255),
            Case.OBSTACLE: (0, 0, 0),
            Case.ENTREE: (0, 255, 0),
            Case.CLIENT: (0, 0, 255)
        }

        for ligne in range(hauteur):
            for colonne in range(largeur):

                case = terrain[ligne][colonne]
                couleur = couleurs[case]

                x1 = colonne * self.taille_case
                y1 = ligne * self.taille_case

                x2 = x1 + self.taille_case
                y2 = y1 + self.taille_case

                cv2.rectangle(
                    image,
                    (x1, y1),
                    (x2, y2),
                    couleur,
                    -1
                )

                cv2.rectangle(
                    image,
                    (x1, y1),
                    (x2, y2),
                    (180, 180, 180),
                    1
                )

        cv2.imwrite("terrain.png", image)
        print("Image du terrain enregistrée dans terrain.png")
