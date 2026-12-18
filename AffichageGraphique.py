
import numpy as np
import cv2

from Terrain import Case


class AffichageGraphique:

    def __init__(self, taille_case=40):
        self.taille_case = taille_case

    def afficher_terrain(self, terrain, reseau=None):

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

        # 1. Dessiner le terrain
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

        # 2. Dessiner les câbles et les nœuds
        if reseau is not None:

            # Dessiner les câbles
            for n1, n2 in reseau.arcs:

                ligne1, colonne1 = reseau.noeuds[n1]
                ligne2, colonne2 = reseau.noeuds[n2]

                x1 = colonne1 * self.taille_case + self.taille_case // 2
                y1 = ligne1 * self.taille_case + self.taille_case // 2

                x2 = colonne2 * self.taille_case + self.taille_case // 2
                y2 = ligne2 * self.taille_case + self.taille_case // 2

                cv2.line(
                    image,
                    (x1, y1),
                    (x2, y2),
                    (255, 0, 0),
                    3
                )

            # Dessiner les nœuds
            for identifiant, (ligne, colonne) in reseau.noeuds.items():

                x = colonne * self.taille_case + self.taille_case // 2
                y = ligne * self.taille_case + self.taille_case // 2

                if identifiant == reseau.noeud_entree:
                    couleur = (0, 255, 255)
                else:
                    couleur = (255, 165, 0)

                cv2.circle(
                    image,
                    (x, y),
                    7,
                    couleur,
                    -1
                )

                # Afficher l'identifiant du noeud
                cv2.putText(
                    image,
                    str(identifiant),
                    (x + 8, y - 8),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.4,
                    (0, 0, 0),
                    1,
                    cv2.LINE_AA
)

        # 3. Enregistrer l'image
        cv2.imwrite("terrain.png", image)
        print("Image du terrain et du réseau enregistrée dans terrain.png")

