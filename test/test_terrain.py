
import unittest
import xmlrunner
import tempfile
import os

from Terrain import Terrain, Case

class TestTerrain(unittest.TestCase):

    def test_chargement(self):
         # Créer un fichier temporaire
        with tempfile.TemporaryDirectory() as dossier:
            chemin = os.path.join(dossier, "terrain_test.txt")

            # Définir le contenu du terrain
            with open(chemin, "w") as fichier:
                fichier.write("E~C\n")
                fichier.write(" ~ \n")

            # Charger le terrain
            t = Terrain()
            t.charger(chemin)

            # Vérifier les dimensions
            self.assertEqual(t.largeur, 3)
            self.assertEqual(t.hauteur, 2)

            # Vérifier la première ligne
            self.assertEqual(t[0][0], Case.ENTREE)
            self.assertEqual(t[0][1], Case.VIDE)
            self.assertEqual(t[0][2], Case.CLIENT)

            # Vérifier la deuxième ligne
            self.assertEqual(t[1][0], Case.OBSTACLE)
            self.assertEqual(t[1][1], Case.VIDE)
            self.assertEqual(t[1][2], Case.OBSTACLE)

            # Vérifier les coordonnées de l'entrée
            self.assertEqual(t.get_entree(), (0, 0))

            # Vérifier les coordonnées du client
            self.assertEqual(t.get_clients(), [(0, 2)])

    def test_get_entree(self):
        t = Terrain()
        t.cases = [
                [Case.VIDE, Case.VIDE, Case.ENTREE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]
        entree = t.get_entree()
        self.assertIsNotNone(entree)
        self.assertEqual(entree[0], 0)
        self.assertEqual(entree[1], 2)

    def test_accesseur(self):
        t = Terrain()
        t.cases = [
                [Case.ENTREE, Case.VIDE, Case.VIDE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]
        self.assertEqual(t[0][0], Case.ENTREE)
        self.assertEqual(t[0][1], Case.VIDE)
        self.assertEqual(t[1][2], Case.CLIENT)

if __name__ == "__main__":
    unittest.main(testRunner=xmlrunner.XMLTestRunner(output="test-reports"))

