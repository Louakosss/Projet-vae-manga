# Génération de portraits manga avec un VAE

**Projet final d’IA générative — ESEO**  
**Auteur :** Louaka Stéphane 

## Objectif

Ce projet entraîne un autoencodeur variationnel (VAE) pour générer des
portraits manga en couleur de 32 × 32 pixels. L’expérience compare deux
dimensions latentes, 8 et 32, après 2 puis 10 époques d’entraînement.

## Données et méthode

Les portraits proviennent de l’[Anime Face Dataset sur Kaggle](https://www.kaggle.com/datasets/splcher/animefacedataset).
L’expérience utilise 800 images pour l’entraînement et 200 pour le test.
Les images sont converties en RGB, redimensionnées et normalisées entre 0 et 1.

**Licence et conditions d’utilisation du dataset :** à compléter après
vérification sur la fiche Kaggle.

Pendant l’entraînement, le VAE apprend à reconstruire les portraits.
Sa fonction de perte combine l’erreur de reconstruction et une divergence KL.
Pour générer un portrait, le décodeur reçoit un code latent tiré au hasard
dans une distribution normale standard.

## Relancer le notebook

1. Télécharger le dataset Kaggle et placer les portraits dans le dossier
   `images/`, à la racine du projet.
2. Installer les dépendances avec Python 3.12.

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Ouvrir `Projet_VAE_Manga.ipynb` dans VS Code, sélectionner ce même Python
   comme noyau et vérifier que `DATA_DIR = Path("images")`.
4. Exécuter toutes les cellules. Le notebook génère dix portraits par
   dimension latente et enregistre ses résultats dans `results/`.

## Résultats

| Dimension latente | MSE de test à 2 époques | MSE de test à 10 époques | RMSE moyenne au voisin à 10 époques |
|---|---:|---:|---:|
| 8 | 0,0502 | 0,0311 | 0,1604 |
| 32 | 0,0480 | 0,0319 | 0,1582 |

L’erreur de reconstruction diminue entre 2 et 10 époques pour les deux VAE.
À 10 époques, le latent 8 obtient une MSE de test légèrement plus basse.
Les portraits générés ont une structure de visage reconnaissable, avec
des détails encore flous. La distance au plus proche voisin mesure la
ressemblance pixel par pixel et ne suffit pas à établir l’originalité des sorties.

## Compte rendu et contributions

Le [compte rendu PDF](./Compte_rendu_VAE_Manga_avec_code.pdf) présente les
captures du code, les courbes, les grilles de portraits et la comparaison
avec les plus proches voisins.

L’architecture s’inspire du TP ESEO `IAGE_TP1`.
L’IA a été utilisée comme support et aide à la structuration.
Toutes les idées du projet sont les miennes.


## Bonus vidéo manga

En complément du projet VAE, j’ai exploré la création d’une courte scène anime à partir d’un portrait. J’ai animé un visage avec LivePortrait, testé deux méthodes de stylisation en local et réalisé un premier essai vidéo avec Wan 2.2 sur Hugging Face.

Le compte rendu présente les résultats, les difficultés rencontrées et les limites matérielles qui m’ont conduit à arrêter avant de finaliser la vidéo manga en local.

- [Lire le compte rendu du bonus vidéo](bonus-video/Rapport_bonus_video_manga.pdf)
- [Consulter les fichiers et les étapes de reproduction](bonus-video/)
