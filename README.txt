========================================================================
       RAPPORT DE PROJET : SIMULATION DE RECONNAISSANCE D'ÉMOTIONS
========================================================================

RÉALISÉ PAR LE GROUPE :
- Mohamed Amine Annouka
- Hamza Khayi
- Mohamed Qennarouch

========================================================================

1. PRÉSENTATION DU PROJET
-------------------------
Ce projet est une démonstration ultra-simplifiée d'un système de 
reconnaissance d'émotions en temps réel. L'objectif est de montrer comment
détecter des visages via une caméra et d'associer visuellement une émotion à 
chaque personne détectée.

Note : Ce projet utilise une approche de "simulation" pour l'attribution des 
émotions afin de rester léger et facile à exécuter sans modèles d'IA lourds.

2. TECHNOLOGIES UTILISÉES
-------------------------
- Langage : Python 3.x
- Bibliothèques :
    * OpenCV (cv2) : Pour le traitement d'image et la détection de visages.
    * NumPy : Pour la manipulation des matrices d'images.
    * Argparse : Pour la gestion des paramètres en ligne de commande.

3. FONCTIONNALITÉS CLÉS
-----------------------
- Détection de visages en temps réel via Webcam ou fichier vidéo.
- Affichage dynamique de cadres autour des visages détectés.
- Attribution aléatoire d'une émotion parmi 7 catégories (Colère, Dégoût, 
  Peur, Joie, Tristesse, Surprise, Neutre).
- Paramétrage de la sensibilité de détection (scale factor, min neighbors).

4. ARCHITECTURE ET FONCTIONNEMENT
---------------------------------
Le script principal `predict.py` fonctionne selon les étapes suivantes :

A. Initialisation : Chargement du classificateur Haar Cascade 
   (haarcascade_frontalface_default.xml) fourni par OpenCV.
B. Flux Vidéo : Lecture image par image de la source sélectionnée.
C. Traitement : Conversion de l'image en niveaux de gris pour optimiser 
   la détection.
D. Détection : Utilisation de la méthode `detectMultiScale` pour repérer 
   les coordonnées (x, y, w, h) des visages.
E. Simulation : Pour chaque visage, une émotion est choisie au hasard dans 
   la liste prédéfinie.
F. Affichage : Dessin du rectangle et du texte de l'émotion sur le flux 
   vidéo en direct.

5. INSTALLATION ET CONFIGURATION
--------------------------------
1) Installez Python (https://python.org) en cochant "Add Python to PATH".
2) Installez les dépendances nécessaires :
   pip install opencv-python numpy

6. UTILISATION
--------------
Lancez le programme avec la commande par défaut (Webcam) :
   python predict.py

Options disponibles :
   --source [0|path_to_video]  : Définit la source (0 par défaut).
   --scale [valeur]            : Ajuste l'échelle de détection.
   --min-neighbors [valeur]    : Ajuste la sensibilité (défaut: 5).

Appuyez sur la touche 'q' pour quitter l'application.

7. CONCLUSION
-------------
Bien que simplifié, ce projet illustre parfaitement les bases de la vision 
par ordinateur et constitue une excellente base pour intégrer plus tard 
un véritable modèle de Deep Learning (comme un CNN) pour une détection 
d'émotions réelle.
