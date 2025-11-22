"""
TP Phonologie - Analyse automatique avec Python

Traitement Automatique des Langues - Master IT TAM

Faculté des sciences Rabat

Bibliothèques nécessaires:

pip install praat-parselmouth

pip install numpy

pip install matplotlib

pip install sounddevice

pip install scipy

"""

import parselmouth
from parselmouth.praat import call
import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd
from scipy.io import wavfile
import os

class AnalyseurProsodie:
    """Classe pour analyser les paramètres prosodiques des enregistrements audio"""
    
    def __init__(self, fichier_audio):
        """
        Initialise l'analyseur avec un fichier audio
        
        Args:
            fichier_audio (str): Chemin vers le fichier .wav
        """
        self.fichier = fichier_audio
        self.sound = parselmouth.Sound(fichier_audio)
        
    def get_duree(self):
        """Retourne la durée totale en secondes"""
        return self.sound.get_total_duration()
    
    def get_intensite_max(self):
        """Retourne l'intensité maximale en dB"""
        intensity = self.sound.to_intensity()
        return call(intensity, "Get maximum", 0, 0, "Parabolic")
    
    def get_f0_moyenne(self):
        """Retourne la fréquence fondamentale moyenne en Hz"""
        pitch = self.sound.to_pitch()
        return call(pitch, "Get mean", 0, 0, "Hertz")
    
    def get_f0_min_max(self):
        """Retourne F0 min et max"""
        pitch = self.sound.to_pitch()
        f0_min = call(pitch, "Get minimum", 0, 0, "Hertz", "Parabolic")
        f0_max = call(pitch, "Get maximum", 0, 0, "Hertz", "Parabolic")
        return f0_min, f0_max
    
    def visualiser_signal(self, titre="Signal audio", sauvegarder=False, nom_fichier=None):
        """Affiche le spectrogramme avec courbe de F0 et intensité"""
        plt.figure(figsize=(12, 8))
        
        TEMPS_LABEL = "Temps (s)"
        
        # Sous-graphique 1: Forme d'onde
        plt.subplot(3, 1, 1)
        plt.plot(self.sound.xs(), self.sound.values.T)
        plt.xlabel(TEMPS_LABEL)
        plt.ylabel("Amplitude")
        plt.title(f"{titre} - Forme d'onde")
        plt.grid(True)
        
        # Sous-graphique 2: Spectrogramme + F0
        plt.subplot(3, 1, 2)
        spectrogram = self.sound.to_spectrogram()
        X, Y = spectrogram.x_grid(), spectrogram.y_grid()
        sg_db = 10 * np.log10(spectrogram.values)
        plt.pcolormesh(X, Y, sg_db, vmin=sg_db.max() - 70, cmap='viridis')
        plt.ylim([0, 5000])
        
        # Superposer F0
        pitch = self.sound.to_pitch()
        pitch_values = pitch.selected_array['frequency']
        pitch_values[pitch_values == 0] = np.nan
        plt.plot(pitch.xs(), pitch_values, 'r', linewidth=2, label='F0')
        plt.xlabel(TEMPS_LABEL)
        plt.ylabel("Fréquence (Hz)")
        plt.title("Spectrogramme + Courbe F0")
        plt.legend()
        plt.colorbar()
        
        # Sous-graphique 3: Intensité
        plt.subplot(3, 1, 3)
        intensity = self.sound.to_intensity()
        plt.plot(intensity.xs(), intensity.values.T, 'b', linewidth=1.5)
        plt.xlabel(TEMPS_LABEL)
        plt.ylabel("Intensité (dB)")
        plt.title("Courbe d'intensité")
        plt.grid(True)
        
        plt.tight_layout()
        
        if sauvegarder and nom_fichier:
            plt.savefig(nom_fichier, dpi=300, bbox_inches='tight')
            print(f"✅ Image sauvegardée: {nom_fichier}")
        else:
            plt.show()
        plt.close()
    
    def generer_spectrogramme(self, nom_fichier):
        """Génère et sauvegarde un spectrogramme Praat-style"""
        plt.figure(figsize=(14, 6))
        
        TEMPS_LABEL = "Temps (s)"
        
        spectrogram = self.sound.to_spectrogram()
        X, Y = spectrogram.x_grid(), spectrogram.y_grid()
        sg_db = 10 * np.log10(spectrogram.values)
        
        plt.pcolormesh(X, Y, sg_db, vmin=sg_db.max() - 70, cmap='viridis')
        plt.ylim([0, 5000])
        plt.xlabel(TEMPS_LABEL)
        plt.ylabel("Fréquence (Hz)")
        plt.title("Spectrogramme")
        plt.colorbar(label="Intensité (dB)")
        
        plt.tight_layout()
        plt.savefig(nom_fichier, dpi=300, bbox_inches='tight')
        print(f"✅ Spectrogramme sauvegardé: {nom_fichier}")
        plt.close()
    
    def generer_courbe_f0(self, nom_fichier):
        """Génère et sauvegarde la courbe F0"""
        plt.figure(figsize=(14, 6))
        
        TEMPS_LABEL = "Temps (s)"
        
        pitch = self.sound.to_pitch()
        pitch_values = pitch.selected_array['frequency']
        pitch_values[pitch_values == 0] = np.nan
        
        plt.plot(pitch.xs(), pitch_values, 'r', linewidth=2.5, label='F0')
        plt.xlabel(TEMPS_LABEL)
        plt.ylabel("Fréquence fondamentale F0 (Hz)")
        plt.title("Courbe de fréquence fondamentale (F0)")
        plt.grid(True, alpha=0.3)
        plt.legend()
        
        # Afficher les valeurs min/max
        f0_min, f0_max = self.get_f0_min_max()
        f0_moy = self.get_f0_moyenne()
        plt.axhline(y=f0_moy, color='b', linestyle='--', linewidth=1, 
                   label=f'F0 moyenne: {f0_moy:.1f} Hz')
        plt.ylim([max(0, f0_min - 20), f0_max + 20])
        
        plt.tight_layout()
        plt.savefig(nom_fichier, dpi=300, bbox_inches='tight')
        print(f"✅ Courbe F0 sauvegardée: {nom_fichier}")
        plt.close()
    
    def analyser_tout(self):
        """Retourne tous les paramètres dans un dictionnaire"""
        f0_min, f0_max = self.get_f0_min_max()
        return {
            'duree': self.get_duree(),
            'intensite_max': self.get_intensite_max(),
            'f0_moyenne': self.get_f0_moyenne(),
            'f0_min': f0_min,
            'f0_max': f0_max
        }

class EnregistreurAudio:
    """Classe pour enregistrer les 4 modalités de la phrase"""
    
    def __init__(self, phrase="Tu fermes la grande porte", duree=3, freq_ech=44100):
        """
        Initialise l'enregistreur
        
        Args:
            phrase (str): La phrase à prononcer
            duree (int): Durée d'enregistrement en secondes
            freq_ech (int): Fréquence d'échantillonnage
        """
        self.phrase = phrase
        self.duree = duree
        self.freq_ech = freq_ech
        self.modalites = ["declarative", "interrogative", "exclamative", "imperative"]
        
    def enregistrer_modalite(self, modalite):
        """
        Enregistre une modalité spécifique
        
        Args:
            modalite (str): Type de modalité (declarative, interrogative, etc.)
        """
        print(f"\n🎤 Enregistrement de la modalité: {modalite.upper()}")
        
        if modalite == "declarative":
            print(f"Prononcez: '{self.phrase}.' (ton neutre, descendant)")
        elif modalite == "interrogative":
            print(f"Prononcez: '{self.phrase} ?' (ton montant)")
        elif modalite == "exclamative":
            print(f"Prononcez: '{self.phrase} !' (ton expressif, fort)")
        elif modalite == "imperative":
            print("Prononcez: 'Ferme la grande porte !' (ton autoritaire)")
        
        input("Appuyez sur Entrée pour commencer l'enregistrement...")
        print(f"🔴 Enregistrement... ({self.duree} secondes)")
        
        # Enregistrement
        audio = sd.rec(int(self.duree * self.freq_ech), 
                      samplerate=self.freq_ech, 
                      channels=1, 
                      dtype='float64')
        sd.wait()
        
        # Sauvegarde
        nom_fichier = f"audio_{modalite}.wav"
        wavfile.write(nom_fichier, self.freq_ech, audio)
        print(f"✅ Enregistré: {nom_fichier}")
        
        return nom_fichier
    
    def enregistrer_tout(self):
        """Enregistre les 4 modalités"""
        fichiers = {}
        for modalite in self.modalites:
            fichiers[modalite] = self.enregistrer_modalite(modalite)
        return fichiers

def comparer_modalites(fichiers_audio):
    """
    Compare les 4 modalités et affiche un tableau récapitulatif
    
    Args:
        fichiers_audio (dict): Dictionnaire {modalite: fichier.wav}
    """
    print("\n" + "="*80)
    print("ANALYSE COMPARATIVE DES MODALITÉS")
    print("="*80)
    print()
    
    resultats = {}
    
    # Analyser chaque modalité
    for modalite, fichier in fichiers_audio.items():
        print(f"Analyse de: {modalite}...")
        analyseur = AnalyseurProsodie(fichier)
        resultats[modalite] = analyseur.analyser_tout()
    
    # Afficher le tableau
    print("\n" + "-"*95)
    print(f"{'Modalité':<15} | {'Durée (s)':<12} | {'Intensité (dB)':<16} | "
          f"{'F0 moy (Hz)':<14} | {'F0 min-max (Hz)'}")
    print("-"*95)
    
    for modalite in ["declarative", "interrogative", "exclamative", "imperative"]:
        r = resultats[modalite]
        print(f"{modalite.capitalize():<15} | {r['duree']:<12.2f} | {r['intensite_max']:<16.2f} | "
              f"{r['f0_moyenne']:<14.2f} | {r['f0_min']:.0f}-{r['f0_max']:.0f}")
    
    print("-"*95)
    
    # Analyse comparative
    print("\n📊 ANALYSE COMPARATIVE:\n")
    
    # Durée
    durees = {m: resultats[m]['duree'] for m in resultats}
    max_duree = max(durees, key=durees.get)
    min_duree = min(durees, key=durees.get)
    print("⏱️  Durée:")
    print(f"   - La plus longue: {max_duree} ({durees[max_duree]:.2f}s)")
    print(f"   - La plus courte: {min_duree} ({durees[min_duree]:.2f}s)")
    
    # Intensité
    intensites = {m: resultats[m]['intensite_max'] for m in resultats}
    max_int = max(intensites, key=intensites.get)
    min_int = min(intensites, key=intensites.get)
    print("\n🔊 Intensité:")
    print(f"   - La plus forte: {max_int} ({intensites[max_int]:.2f} dB)")
    print(f"   - La plus faible: {min_int} ({intensites[min_int]:.2f} dB)")
    
    # F0
    f0s = {m: resultats[m]['f0_moyenne'] for m in resultats}
    max_f0 = max(f0s, key=f0s.get)
    min_f0 = min(f0s, key=f0s.get)
    print("\n🎵 Fréquence fondamentale (F0):")
    print(f"   - La plus aiguë: {max_f0} ({f0s[max_f0]:.2f} Hz)")
    print(f"   - La plus grave: {min_f0} ({f0s[min_f0]:.2f} Hz)")
    
    # Calcul des variations par rapport à la déclarative
    if 'declarative' in resultats:
        f0_decl = resultats['declarative']['f0_moyenne']
        print(f"\n📈 Variations par rapport à la déclarative (F0 = {f0_decl:.2f} Hz):")
        for modalite in ["interrogative", "exclamative", "imperative"]:
            if modalite in resultats:
                f0 = resultats[modalite]['f0_moyenne']
                diff = f0 - f0_decl
                pourcent = (diff / f0_decl) * 100
                print(f"   - {modalite.capitalize()}: {diff:+.2f} Hz ({pourcent:+.1f}%)")
    
    return resultats

def visualiser_comparaison(resultats):
    """
    Crée des graphiques comparatifs des 3 paramètres
    
    Args:
        resultats (dict): Résultats des analyses
    """
    modalites = ["declarative", "interrogative", "exclamative", "imperative"]
    durees = [resultats[m]['duree'] for m in modalites]
    intensites = [resultats[m]['intensite_max'] for m in modalites]
    f0s = [resultats[m]['f0_moyenne'] for m in modalites]
    
    _, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # Graphique 1: Durée
    axes[0].bar(modalites, durees, color=['blue', 'green', 'red', 'orange'])
    axes[0].set_ylabel('Durée (s)')
    axes[0].set_title('Comparaison des durées')
    axes[0].tick_params(axis='x', rotation=45)
    
    # Graphique 2: Intensité
    axes[1].bar(modalites, intensites, color=['blue', 'green', 'red', 'orange'])
    axes[1].set_ylabel('Intensité (dB)')
    axes[1].set_title('Comparaison des intensités maximales')
    axes[1].tick_params(axis='x', rotation=45)
    
    # Graphique 3: F0
    axes[2].bar(modalites, f0s, color=['blue', 'green', 'red', 'orange'])
    axes[2].set_ylabel('F0 moyenne (Hz)')
    axes[2].set_title('Comparaison des fréquences fondamentales')
    axes[2].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('comparaison_modalites.png', dpi=300, bbox_inches='tight')
    print("\n✅ Graphique sauvegardé: comparaison_modalites.png")
    plt.close()

def generer_toutes_images(fichiers_audio):
    """
    Génère toutes les images demandées pour chaque modalité
    
    Args:
        fichiers_audio (dict): Dictionnaire {modalite: fichier.wav}
    """
    print("\n" + "="*80)
    print("GÉNÉRATION DES IMAGES")
    print("="*80 + "\n")
    
    modalites = ["declarative", "interrogative", "exclamative", "imperative"]
    
    for modalite in modalites:
        if modalite not in fichiers_audio:
            continue
            
        fichier = fichiers_audio[modalite]
        if not os.path.exists(fichier):
            print(f"⚠️  Fichier non trouvé: {fichier}")
            continue
        
        print(f"📊 Traitement de {modalite}...")
        analyseur = AnalyseurProsodie(fichier)
        
        # Générer le spectrogramme Praat-style
        nom_spectro = f"{modalite}_signal.png"
        analyseur.generer_spectrogramme(nom_spectro)
        
        # Générer la courbe F0
        nom_f0 = f"f0_{modalite}.png"
        analyseur.generer_courbe_f0(nom_f0)
    
    print("\n✅ Toutes les images ont été générées !")
    print("\nImages créées:")
    print("  - Spectrogrammes: declarative_signal.png, interrogative_signal.png, etc.")
    print("  - Courbes F0: f0_declarative.png, f0_interrogative.png, etc.")
    print("  - Comparaison: comparaison_modalites.png")

def main():
    """Fonction principale du programme"""
    print("="*80)
    print("TP PHONOLOGIE - ANALYSE AUTOMATIQUE")
    print("Traitement Automatique des Langues - Master IT TAM")
    print("="*80)
    
    # Boucle pour valider le choix
    while True:
        choix = input("\n1. Enregistrer les 4 modalités\n2. Analyser des fichiers existants\nChoix (1/2): ").strip()
        if choix in ["1", "2"]:
            break
        else:
            print("❌ Choix invalide. Veuillez entrer 1 ou 2.")
    
    if choix == "1":
        # Mode enregistrement
        enregistreur = EnregistreurAudio()
        fichiers = enregistreur.enregistrer_tout()
        
        # Analyse
        resultats = comparer_modalites(fichiers)
        
        # Visualisation comparative
        visualiser_comparaison(resultats)
        
        # Génération automatique de toutes les images
        generer_toutes_images(fichiers)
        
        # Visualisation détaillée de chaque modalité (optionnel)
        visualiser = input("\nVoulez-vous visualiser chaque modalité en détail ? (o/n): ")
        if visualiser.lower() == 'o':
            for modalite, fichier in fichiers.items():
                analyseur = AnalyseurProsodie(fichier)
                analyseur.visualiser_signal(f"Modalité: {modalite.upper()}")
    
    elif choix == "2":
        # Mode analyse de fichiers existants
        fichiers = {
            'declarative': 'audio_declarative.wav',
            'interrogative': 'audio_interrogative.wav',
            'exclamative': 'audio_exclamative.wav',
            'imperative': 'audio_imperative.wav'
        }
        
        # Vérifier que les fichiers existent
        fichiers_existants = {m: f for m, f in fichiers.items() if os.path.exists(f)}
        
        if not fichiers_existants:
            print("\n❌ Aucun fichier audio trouvé. Veuillez d'abord enregistrer.")
            return
        
        print(f"\n✅ {len(fichiers_existants)} fichier(s) trouvé(s)")
        
        # Analyse
        resultats = comparer_modalites(fichiers_existants)
        
        # Visualisation comparative
        visualiser_comparaison(resultats)
        
        # Génération automatique de toutes les images
        generer_toutes_images(fichiers_existants)
    
    else:
        print("\n❌ Erreur: choix invalide.")
        return
    
    print("\n" + "="*80)
    print("Analyse terminée ! 🎉")
    print("="*80)

if __name__ == "__main__":
    main()

