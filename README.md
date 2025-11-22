# TP Phonologie - Analyse automatique avec Python

**Traitement Automatique des Langues - Master IT TAM**  
**Faculté des sciences Rabat**

## 📋 Description

Ce projet permet d'analyser automatiquement les paramètres prosodiques (durée, intensité, fréquence fondamentale F0) de différentes modalités énonciatives :
- **Déclarative** : ton neutre, descendant
- **Interrogative** : ton montant
- **Exclamative** : ton expressif, fort
- **Impérative** : ton autoritaire

## 📦 Installation

### Prérequis

- Python 3.8 ou supérieur
- Microphone (pour l'enregistrement)

### Installation des dépendances

#### Option 1 : Installation directe

```bash
pip install -r requirements.txt
```

#### Option 2 : Installation manuelle

```bash
pip install praat-parselmouth
pip install numpy
pip install matplotlib
pip install sounddevice
pip install scipy
```

#### Option 3 : Utilisation d'un environnement virtuel (recommandé)

```bash
# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement
# Sur Linux/Mac :
source venv/bin/activate
# Sur Windows :
venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt
```

## 🚀 Utilisation

### Méthode 1 : Enregistrer et analyser

```bash
python analyseur_prosodie.py
# Choisir l'option 1
# Suivre les instructions pour enregistrer les 4 modalités
```

Le programme vous guidera pour enregistrer chaque modalité :
1. **Déclarative** : "Tu fermes la grande porte." (ton neutre, descendant)
2. **Interrogative** : "Tu fermes la grande porte ?" (ton montant)
3. **Exclamative** : "Tu fermes la grande porte !" (ton expressif, fort)
4. **Impérative** : "Ferme la grande porte !" (ton autoritaire)

### Méthode 2 : Analyser des fichiers existants

Si vous avez déjà des fichiers audio, placez-les dans le répertoire du projet avec les noms suivants :
- `audio_declarative.wav`
- `audio_interrogative.wav`
- `audio_exclamative.wav`
- `audio_imperative.wav`

Puis exécutez :

```bash
python analyseur_prosodie.py
# Choisir l'option 2
```

## 📊 Fonctionnalités

### Analyse automatique

Le programme calcule automatiquement pour chaque modalité :
- **Durée** : durée totale de l'enregistrement (en secondes)
- **Intensité maximale** : niveau sonore maximal (en dB)
- **F0 moyenne** : fréquence fondamentale moyenne (en Hz)
- **F0 min/max** : plage de variation de la fréquence fondamentale

### Visualisations

1. **Tableau comparatif** : affiche tous les paramètres dans un tableau formaté
2. **Graphiques comparatifs** : génère un fichier `comparaison_modalites.png` avec 3 graphiques en barres
3. **Visualisations détaillées** : pour chaque modalité, affiche :
   - Forme d'onde
   - Spectrogramme avec courbe F0 superposée
   - Courbe d'intensité

## 📈 Résultats attendus

Le programme génère un tableau comme celui-ci :

```
================================================================================
ANALYSE COMPARATIVE DES MODALITÉS
================================================================================

Modalité        | Durée (s)   | Intensité (dB) | F0 moy (Hz)   | F0 min-max (Hz)
-------------------------------------------------------------------------------
Declarative     |     1.80 s  |      83.28 dB  |     128.66 Hz | 100-180 Hz
Interrogative   |     1.93 s  |      79.67 dB  |     140.13 Hz | 105-200 Hz
Exclamative     |     1.67 s  |      84.73 dB  |     194.91 Hz | 120-280 Hz
Imperative      |     1.22 s  |      83.00 dB  |     144.01 Hz | 110-190 Hz
-------------------------------------------------------------------------------

📊 ANALYSE COMPARATIVE:

⏱️  Durée:
   - La plus longue: interrogative (1.93s)
   - La plus courte: imperative (1.22s)

🔊 Intensité:
   - La plus forte: exclamative (84.73 dB)
   - La plus faible: interrogative (79.67 dB)

🎵 Fréquence fondamentale (F0):
   - La plus aiguë: exclamative (194.91 Hz)
   - La plus grave: declarative (128.66 Hz)

📈 Variations par rapport à la déclarative (F0 = 128.66 Hz):
   - Interrogative: +11.47 Hz (+9.0%)
   - Exclamative: +66.25 Hz (+51.5%)
   - Imperative: +15.35 Hz (+11.9%)
```

## 🎤 Conseils pour l'enregistrement

### Pour chaque modalité

**Déclarative** 🗣️
- Ton : Neutre et calme
- Intonation : Descendante à la fin
- Exemple : "Tu fermes la grande porte."

**Interrogative** ❓
- Ton : Montant à la fin
- Allonger légèrement la dernière syllabe
- Exemple : "Tu fermes la grande porte ?"

**Exclamative** ❗
- Ton : Fort et expressif
- Emphase importante
- Exemple : "Tu fermes la grande porte !"

**Impérative** 👉
- Ton : Direct et autoritaire
- Débit rapide
- Exemple : "Ferme la grande porte !"

### Qualité d'enregistrement

- 🎙️ Utilisez un bon microphone (ou écouteurs avec micro)
- 🔇 Environnement calme, sans bruit de fond
- 📏 Distance constante du microphone (15-20 cm)
- 🔊 Volume constant entre les enregistrements

## 🔧 Dépannage

### Problème : "Module not found" (Python)

```bash
# Réinstaller les dépendances
pip install --upgrade -r requirements.txt
```

### Problème : Microphone non détecté

```bash
# Lister les périphériques audio disponibles
python -c "import sounddevice as sd; print(sd.query_devices())"
```

Si nécessaire, modifiez le code dans `EnregistreurAudio.enregistrer_modalite()` pour spécifier un périphérique :

```python
audio = sd.rec(..., device=DEVICE_ID)
```

### Problème : Erreur avec Praat/Parselmouth

Assurez-vous que vous avez installé la dernière version :

```bash
pip install --upgrade praat-parselmouth
```

Sur certains systèmes, vous pourriez avoir besoin d'installer des dépendances système supplémentaires. Consultez la [documentation de Parselmouth](https://parselmouth.readthedocs.io/) pour plus d'informations.

## 📁 Structure du projet

```
TP-Phonologie/
├── analyseur_prosodie.py    # Code principal
├── requirements.txt          # Dépendances Python
├── README.md                 # Ce fichier
├── .gitignore               # Fichiers à ignorer par Git
└── audio_*.wav             # Fichiers audio générés (non versionnés)
```

## 📝 Structure du rendu final

Pour votre TP, incluez :

1. **Code source** (`analyseur_prosodie.py`)
2. **Fichiers audio** (.wav) des 4 modalités
3. **Captures d'écran** des résultats
4. **Graphiques** de comparaison (`comparaison_modalites.png`)
5. **Rapport d'analyse** avec :
   - Tableau des résultats
   - Interprétation linguistique
   - Observations sur les variations prosodiques

## 🎓 Ressources supplémentaires

- **Praat** : https://www.fon.hum.uva.nl/praat/
- **Parselmouth documentation** : https://parselmouth.readthedocs.io/
- **Phonétique** : https://www.phonetique.ca/

## 📄 Licence

Ce projet est destiné à un usage éducatif dans le cadre du Master IT TAM.

## 👥 Auteur

Traitement Automatique des Langues - Master IT TAM  
Faculté des sciences Rabat

