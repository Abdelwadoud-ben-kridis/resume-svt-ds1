# Résumé SVT · DS 1

Site de révision du DS 1 de SVT (bac tunisien, 4e Sciences expérimentales) : **reproduction humaine et génétique humaine**.

- 9 fiches complètes (méiose, commande hormonale, gamètes, cycle, fécondation, grossesse / pilule / FIVETE, génétique, légendes, pièges et chiffres) ;
- la fiche 7 (génétique) reprend mon livre « Génétique humaine » : 53 figures (arbres, électrophorèses, caryotypes), les trois exemples du cours hypothèse par hypothèse et 11 cas résolus des séries et du bac ;
- la carte cliquable qui relie tout le chapitre ;
- des outils interactifs : curseur du cycle J1 → J28, méiose pas à pas, fécondation en 8 étapes, frises, rédactions « à trous », légendes en quiz, cartes-mémoire, vrai / faux, mode révision, recherche, glossaire ;
- un module **QCM du bac** : 321 QCM (chapitre 1, sous-chapitres 1.1 à 1.5 ; chapitre 2, 2.1 à 2.3), avec documents, correction, explications et pièges, et une pile « Mes erreurs ».

La progression est enregistrée dans le navigateur (localStorage). Thème clair / sombre / auto. Imprimable (recto-verso, économe en encre).

## Ouvrir le site

- En ligne : https://abdelwadoud-ben-kridis.github.io/resume-svt-ds1/
- Hors ligne : télécharger le dépôt et ouvrir `index.html` dans le navigateur (garder `img/`, `gen-img/`, `qcm.json`, `qcm.js` et `qcm-img/` à côté).

## Régénérer

```
python tools/parse_qcm.py sources .   # qcm.json + qcm-img/ depuis les deux PDF (non publiés)
python tools/crop_gen.py sources/SVT_Genetique_humaine_Ben_Kridis.pdf   # gen-img/
python tools/build_site.py            # index.html + qcm.js (fiche 7 générée depuis fiche7.src.html)
python tools/test_site.py             # tests Playwright (1440 / 768 / 390 px, clair / sombre)
```

Dépendances : `pymupdf`, `pillow`, `playwright`.

## Images de la fécondation (fiche 5)

`fec-img/` est produit par `python tools/make_fec_img.py` (originaux dans `sources/fec/`, non publiés). Étiquettes traduites en français ; crédits affichés sous chaque image :

- Blausen 0404 Fertilization — BruceBlaus, CC BY 3.0
- 2901 Sperm Fertilization — OpenStax Anatomy & Physiology, CC BY 3.0
- Gray8 — H. V. Carter, Gray's Anatomy, domaine public
- Embryon humain, 1er jour — NinaSes, CC BY-SA 4.0 (l'image adaptée `fec7.webp` reste sous CC BY-SA 4.0)
- `fec5.svg` (réaction corticale) — schéma original de ce site

Le site contient aussi : entraînement aux arbres et à l'électrophorèse (vérifiés par `tools/check_train.py`) et la « Veille du DS » imprimable (2 pages A4).
