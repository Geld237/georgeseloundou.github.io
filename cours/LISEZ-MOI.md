# Rubrique « Cours » — mode d'emploi

La page **Cours** du site (`cours.qmd`, et `en/cours.qmd` en anglais) rassemble les supports des cours et séminaires donnés **à partir de décembre 2026**.

## Trois niveaux d'accès

| Niveau | Où mettre le cours | Visible dans la liste ? | Comment les étudiants y accèdent |
|---|---|---|---|
| **Libre** | `cours/libre/AAAA-MM-JJ-nom/` | Oui | Depuis la page Cours, un lien ou un QR code |
| **Lien ou QR code** | `cours/acces/nom-difficile-a-deviner/` | Non | Uniquement avec le lien ou le QR code que vous donnez |
| **Avec code** | `cours/acces/nom-difficile-a-deviner/` + une ligne dans le secret `COURS_CODES` | Non | Lien ou QR code, puis saisie du code donné en cours |

## Ajouter un cours en accès libre

1. Créez le dossier `cours/libre/2027-01-15-nom-court/` (la date sert au tri).
2. Copiez `cours/_modele-cours-libre.qmd` dans ce dossier sous le nom `index.qmd` et complétez-le.
3. Déposez les supports (PDF, etc.) dans le même dossier.
4. Envoyez sur GitHub : le site se reconstruit tout seul et le cours apparaît dans la liste.

## Ajouter un cours réservé (lien, QR code ou code)

1. Créez un dossier au nom difficile à deviner : `cours/acces/eco-durable-k7q2m9/`.
2. Copiez `cours/_modele-cours-acces.qmd` dans ce dossier sous le nom `index.qmd`.
   Ce modèle retire la page de la recherche du site et des moteurs de recherche.
3. Donnez des noms difficiles à deviner aux fichiers de supports aussi (par ex. `diapositives-x7k2.pdf`).
4. Adresse de la page à communiquer :
   `https://geld237.github.io/georgeseloundou.github.io/cours/acces/eco-durable-k7q2m9/`
   (lien direct ou QR code).

### Exiger un code d'accès

Les codes ne sont **jamais** écrits dans le dépôt (il est public). Ils sont stockés dans un **secret GitHub** :

1. Sur GitHub : *Settings → Secrets and variables → Actions → New repository secret*.
2. Nom : `COURS_CODES`. Valeur : une ligne par cours protégé, au format `chemin:code`, par exemple

   ```
   cours/acces/eco-durable-k7q2m9:durable2027
   cours/acces/entrepreneuriat-p4w8:BUT3info
   ```

3. Pour ajouter ou changer un code, modifiez ce secret puis relancez la publication (*Actions → Publish Quarto site → Run workflow*).

À la publication, chaque page listée est chiffrée (outil StaticCrypt, chiffrement AES) : sans le bon code, le contenu de la page est illisible. Les étudiants peuvent cocher « Se souvenir de moi » (30 jours).

**Limite à connaître :** le chiffrement protège la page, pas les fichiers PDF qui y sont liés. Quelqu'un qui connaît l'adresse exacte d'un PDF peut l'ouvrir. D'où l'intérêt de noms de dossiers et de fichiers difficiles à deviner. Pour des documents vraiment confidentiels (sujets d'examen, notes), utilisez plutôt Moodle.

## QR codes

Chaque page de cours peut afficher son QR code (`qr.png` dans le dossier). Pour en créer un : `python outils/qr.py URL dossier/qr.png` (nécessite `pip install qrcode[pil]`), ou demandez-le.
