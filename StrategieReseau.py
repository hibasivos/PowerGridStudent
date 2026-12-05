
from Terrain import Terrain, Case

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []

class StrategieReseauManuelle(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:

        print("Terrain :")
        t.afficher()

        noeuds = {}
        arcs = []

        nombre = int(input("Nombre de noeuds : "))

        for i in range(nombre):
            ligne = int(input("Ligne du noeud " + str(i + 1) + " : "))
            colonne = int(input("Colonne du noeud " + str(i + 1) + " : "))
            noeuds[i+1] = (ligne, colonne)

        entree = int(input("Identifiant du noeud d'entrée : "))

        nombre_arcs = int(input("Nombre d'arcs : "))

        for i in range(nombre_arcs):
            n1 = int(input("Premier noeud : "))
            n2 = int(input("Deuxième noeud : "))
            arcs.append((n1, n2))

        return entree, noeuds, arcs

class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:

        entree = t.get_entree()

        noeuds = {0: entree}
        arcs = []

        prochain_id = 1

        for client in t.get_clients():
            ligne, colonne = noeuds[0]

            while colonne != client[1]:
                if colonne < client[1]:
                    colonne += 1
                else:
                    colonne -= 1

                noeuds[prochain_id] = (ligne, colonne)
                arcs.append((prochain_id - 1, prochain_id))
                prochain_id += 1

            while ligne != client[0]:
                if ligne < client[0]:
                    ligne += 1
                else:
                    ligne -= 1

                noeuds[prochain_id] = (ligne, colonne)
                arcs.append((prochain_id - 1, prochain_id))
                prochain_id += 1

        return 0, noeuds, arcs