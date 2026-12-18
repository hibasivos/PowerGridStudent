
import unittest
#import xmlrunner

from Reseau import Reseau
from Terrain import Terrain, Case

class TestReseau(unittest.TestCase):

    def test_definition_entree(self):
        reseau=Reseau()
        #ajout des noeud dans le reseau
        reseau.ajouter_noeud(0,(0,0))
        reseau.ajouter_noeud(1,(1,1))
        #definition du noeud comme entree
        reseau.definir_entree(1)
        #verification de la definition de l'entree
        self.assertEqual(reseau.noeud_entree,1) 
        reseau.definir_entree(5)
        self.assertEqual(reseau.noeud_entree,-1) 
        

    def test_ajout_noeud(self):
        reseau=Reseau()
        #ajout des noeud dans le reseau
        reseau.ajouter_noeud(0,(0,0))
        self.assertIn(0,reseau.noeuds)
        self.assertEqual(reseau.noeuds[0],(0,0))
         #ajout d'un 2eme noeud 
        reseau.ajouter_noeud(1,(2,3))
        self.assertIn(1,reseau.noeuds)
        self.assertEqual(reseau.noeuds[1],(2,3))
        #essayer d'ajouter un noeud avec un identifiant negatif
        reseau.ajouter_noeud(-1,(4,5))
        #verifier qu il n a pas ete ajouter
        self.assertNotIn(-1,reseau.noeuds)

    def test_ajout_arc(self):
        reseau=Reseau()
        #ajout des noeud dans le reseau
        reseau.ajouter_noeud(0,(0,0))
        reseau.ajouter_noeud(1,(1,0))
        reseau.ajouter_noeud(2,(2,0))

        #ajout d'un premier arc
        reseau.ajouter_arc(0,1)
        self.assertIn((0,1),reseau.arcs)
        #verifie que l'ordre est toujours croissant
        reseau.ajouter_arc(2,1)
        self.assertIn((1,2),reseau.arcs)
         # Vérifier qu'un arc ne peut pas être ajouté deux fois
        reseau.ajouter_arc(0,1)
        self.assertEqual(reseau.arcs.count((0,1)),1)
       # Vérifier qu'un arc avec un noeud inexistant est refusé
        reseau.ajouter_arc(0,5)
        self.assertNotIn((0,5),reseau.arcs)       

    def test_validation_correcte(self):
        r = Reseau()
        r.noeuds[0] = (0, 0)
        r.noeud_entree = 0

        r.noeuds[1] = (1, 0)
        r.arcs.append((0, 1))

        r.noeuds[2] = (0, 1)
        r.arcs.append((0, 2))

        r.noeuds[3] = (0, 2)
        r.arcs.append((2, 3))

        r.noeuds[4] = (1, 2)
        r.arcs.append((3, 4))

        self.assertTrue(r.valider_reseau())

    def test_validation_incorrecte(self):
        r = Reseau()
        r.noeuds[0] = (0, 0)
        r.noeud_entree = 0

        r.noeuds[1] = (1, 0)
        r.arcs.append((0, 1))

        r.noeuds[2] = (0, 1)
        r.arcs.append((0, 2))

        r.noeuds[3] = (0, 2)
        r.arcs.append((2, 3))

        r.noeuds[4] = (1, 2)

        self.assertFalse(r.valider_reseau())

    def test_distribution_correcte(self):
        r = Reseau()
        r.noeuds[0] = (0, 0)
        r.noeud_entree = 0

        r.noeuds[1] = (1, 0)
        r.arcs.append((0, 1))

        r.noeuds[2] = (0, 1)
        r.arcs.append((0, 2))

        r.noeuds[3] = (0, 2)
        r.arcs.append((2, 3))

        r.noeuds[4] = (1, 2)
        r.arcs.append((3, 4))

        t = Terrain()
        t.cases = [
                [Case.ENTREE, Case.VIDE, Case.VIDE],
                [Case.CLIENT, Case.VIDE, Case.CLIENT],
        ]

        self.assertTrue(r.valider_distribution(t))

    def test_distribution_incorrecte(self):
        r = Reseau()
        r.noeuds[0] = (0, 0)
        r.noeud_entree = 0

        r.noeuds[1] = (1, 0)
        r.arcs.append((0, 1))

        r.noeuds[2] = (0, 1)
        r.arcs.append((0, 2))

        r.noeuds[3] = (0, 2)
        r.arcs.append((2, 3))

        r.noeuds[4] = (1, 2)
        r.arcs.append((3, 4))

        t = Terrain()
        t.cases = [
                [Case.ENTREE, Case.VIDE, Case.VIDE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]

        self.assertFalse(r.valider_distribution(t))

if __name__ == "__main__":
    unittest.main()#testRunner=xmlrunner.XMLTestRunner(output="test-reports"))

