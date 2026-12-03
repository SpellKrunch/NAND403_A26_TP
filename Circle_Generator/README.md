# CIRCLE GENERATOR 

module maya qui permet de générer une cercle de cube ou d'objet copié autour d'un asset central.

## Installation 

1. Aller dans le dossier Maya de votre ordinateur et chercher le dossier **`modules`**. S'il n'est pas là, créer en un avec le même nom. 
2. Copier le fichier **`Circle_Generator.mod`** et le dossier **`Circle_Generator`** dans le dossier **`modules`** de Maya.
3. Redémarrer complètement Maya s'il était déjà ouvert. 
4. L'onglet **Circle Generator** devrait être apparue parmi les shelf

## Utilisation 

1. Cliquer sur l'onglet et cliquer sur le boutons **Circle Generator**`. 
2. Une fenêtre va apparaître avec tout les paramètres de création de cercle. 
3. Commencer par selection votre objet qui servira de référence pour le centre de votre cercle. 
4. Vous avez ensuite le choix de sélectionner un autre objet qui sera copier dans votre cercle. (Sinon ce sera de simple cube par défault)
5. Vous pouvez maintenant ajuster tout les paramètre afin d'avoir une génération qui vous plaît.
   - Radius from Center : le radius entre le cercle et son centre (l'objet sélectionné)
   - Number of Objects in Circumference : le nombre d'objet dans un cercle généré (pas le nombre total)
   - Size of the Objects : la taille des objets ajustable en x , y et z
   - Rotation of the Objects : le rotation des objets ajustable en x , y et z
   - Number of Repetitions : répète la génération à la verticale en haut de l'original
   - Distance Between Repetitions : la distance entre chaque répétition
   - Are Objects Facing Center : ajuste les objets de manière qu'ils pointes vers le centre
6. Si jamais vous avez fait trop de changement indésirable, vous pouver appuyer le **Return to Default** pour réinitialiser votre génération. 
7. Lorsque vous êtes satisfait du résultat, appuyer sur **Apply** ce qui va finaliser la génération et fermer la page de l'outil.