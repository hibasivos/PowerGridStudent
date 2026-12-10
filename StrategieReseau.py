
from Terrain import Terrain, Case

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []

class StrategieReseauManuelle(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
         #a. recuperation de la position d'entrée
        entree=t.get_entree()

        #verification de l'existance de l'entrée
        if entree==(-1,-1): 
             print("aucune entree electriqque trouvée\n")           
             return -1, {}, []
        
         #b. initialisation du reseau
        noeuds={0:entree}
        arcs=[]
        noeud_entree=0
        print("  configuration manuelle  ")
        print("entrée electrique: ", entree)


        #c. recuperation des client
        clients=t.get_clients()

        #d. construiction du reseau
        while True:
            #verification des clients raccordés
            client_raccorde=[client for client in clients if client in noeuds.values()]
            if len(client_raccorde)==len(clients):
                print("tous les clients sont reccordés")
                break
            print("\n      etat du reseau")
            print("noeud: ",noeuds)
            print("arc: ",arcs)
            print("clients raccordés: ",client_raccorde)

            print("\nclient restant à raccorder")
            for client in clients:
                if client not in noeuds.values():
                    print(client)

        #e.saisie des coordonées
            try:
                ligne=int(input("\n ligne de la nouvelle case: "))
                colonne=int(input("\n colonne de la nouvelle case: "))
            except ValueError:
                print("veuillez saisir des nombres entiers !")
                continue
                
            nouvelle_case=(ligne,colonne)

            #f.verification des limites du terrain
            if not (0<=ligne<t.hauteur and 0<=colonne<t.largeur):
                print("coordonée hors du terrain!")
                continue
                
            
            #g.verification des doublon
            if nouvelle_case in noeuds.values():
                print("cette case appartient deja au reseau!")
                continue
                

            #h.recherche des noeuds voisins
            voisins=[]
            Directions=[
                (-1,0), #haut
                (1,0), #bas
                (0,-1), #gauche 
                (0,1), #droite
                ]
            for identifiants,coordonnees in noeuds.items():
                L,C=coordonnees
                for D_ligne,D_colonne in Directions:
                    if(L+D_ligne,C+D_colonne)==nouvelle_case:
                        voisins.append(identifiants)
            if not voisins:
                print("la case doit etre voisine d'un noeud existant")
                #continue
                pass

            #i. creation d'un nouveau noeud
            nouvel_identifiant=max(noeuds.keys())+1
            noeuds[nouvel_identifiant]=nouvelle_case

            #j. choix du noeud à relier à la nouvelle case
            print("\n  noeuds voisins disponible: ")
            for identifiant in voisins:
                print(identifiants,":",noeuds[identifiants])

            try:
                noeuds_relie=int(input("Identifiant du noeud à relier:"))
            except ValueError:
                print("Identifiant invalide!")
                del noeuds[nouvel_identifiant]
                continue

            #k. creation de l'arc
            arc=(min(noeuds_relie,nouvel_identifiant),max(noeuds_relie,nouvel_identifiant))
            arcs.append(arc)
            print("\n noeud ajouter: ", nouvel_identifiant)
            print("nouvelle arc: ",arc)

            #l. retour du reseau
            print("   \n reseau final")
            print("Noeuds d'entree: ",noeud_entree)
            print("Noeuds: ",noeuds)
            print("Arc: ",arcs)
        return noeud_entree,noeuds,arcs

        #return -1, {}, []
   
        

class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        #recuperation de la position d'entrée
        entree=t.get_entree()

        #verification de l'existance de l'entrée
        if entree==(-1,-1):            
             return -1, {}, []
        #initialisation des structure
        distances={entree:0}
         #reconstruit le chemin en l'entree et un client
        precedant={} #aucun predecesseur pour le moment
        file=[(0,entree)]

        #affichage des données initial
        print("entrée: ",entree)
        print("cases precedantes sur le chemin: ",precedant)
        print("cases restantes sur le chemin: ",file)
        print("distances: ",distances)

        while file:
            cout_actuel,case_actuelle=file.pop(0)
            print("case examinée: ",case_actuelle)
            print("cout actuel: ",cout_actuel)

            Directions=[
                (-1,0), #haut
                (1,0), #bas
                (0,-1), #gauche 
                (0,1), #droite
            ]

            ligne,colonne=case_actuelle
            for D_ligne,D_colonne in Directions:
                L=D_ligne+ligne
                C=D_colonne+colonne
            #verification des voisins appartenant au terrain
                if 0<=L<t.hauteur and 0<=C<t.largeur:
                    print("voisin: ",(L,C),"type: ",t[L][C])
                    if t[L][C]==Case.OBSTACLE:
                        cout_voisin=cout_actuel+1.5+2
                        print("case obstacle") 
                    else:
                        cout_voisin=cout_actuel+1.5+1
                        print("case vide") 
                    #print("voisin: ",(L,C))
                    print("cout pour y acceder: ",cout_voisin,"million d'€")

                    if (L,C) not in distances or cout_voisin<distances[(L,C)]:
                        #mise a jour de la distance
                        distances[(L,C)]=cout_voisin
                        #memoridation de la case precedente
                        precedant[(L,C)]=case_actuelle
                        #ajout du voisin dans la file
                        file.append((cout_voisin,(L,C)))
                        #trie de la file par ordre croissant
                        file.sort(key=lambda element:element[0])
       # print("\n")
        #print(" precedants: ",precedant)
        #print("\n file: ",file)
        #print("\n distances: ",distances,"M€")

        #reconstitution des chemin vers le client
        chemins={}
        for client in t.get_clients():
            if client not in distances:
                print("client inaccessible: ",client)
                return -1, {}, []
            chemin=[client]
            case_actuelle=client
            while case_actuelle!=entree:
                case_actuelle=precedant[case_actuelle]
                chemin.append(case_actuelle)
            chemin.reverse()
            chemins[client]=chemin
        print("\n    chemin vers les clients   ")
        for client,chemin in chemins.items():
            print("client: ",client)
            print("\n chemin: ",chemin)
            print("\n cout :",distances[client],"M€")
       
        #construction du reseau
        noeuds={}
        arcs=[]
        idenfitiants={}
        #ajout des cases de tous les chemins
        for chemin in chemins.values():
            for case in chemin:
                if case not in idenfitiants:
                    idenfitiant=len(idenfitiants)
                    idenfitiants[case]=idenfitiant
                    noeuds[idenfitiant]=case
        #ajout fdes arcs entre les case successifs
        for chemin in chemins.values():
            for i in range(len(chemin)-1):
                case1=chemin[i]
                case2=chemin[i+1]
                n1=idenfitiants[case1]
                n2=idenfitiants[case2]
                arc=(min(n1,n2),max(n1,n2))
                if arc not in arcs:
                    arcs.append(arc)

        #identification du noeaud d'entree
        noeuds_entree=idenfitiants[entree]

        print("  reseau automatique")
        print("noeud d'entree: ",noeuds_entree)
        print("noeud: ",noeuds)
        print("arc: ",arcs)
        
        return noeuds_entree,noeuds,arcs
        #return -1, {}, []


