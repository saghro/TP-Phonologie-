#!/usr/bin/env python3
"""
Script pour générer toutes les images à partir des fichiers audio existants
"""

from analyseur_prosodie import AnalyseurProsodie, generer_toutes_images
import os

def main():
    """Génère toutes les images pour les fichiers audio existants"""
    print("="*80)
    print("GÉNÉRATION DES IMAGES")
    print("="*80 + "\n")
    
    fichiers = {
        'declarative': 'audio_declarative.wav',
        'interrogative': 'audio_interrogative.wav',
        'exclamative': 'audio_exclamative.wav',
        'imperative': 'audio_imperative.wav'
    }
    
    # Vérifier que les fichiers existent
    fichiers_existants = {m: f for m, f in fichiers.items() if os.path.exists(f)}
    
    if not fichiers_existants:
        print("❌ Aucun fichier audio trouvé.")
        print("Les fichiers doivent être nommés:")
        for modalite, fichier in fichiers.items():
            print(f"  - {fichier}")
        return
    
    print(f"✅ {len(fichiers_existants)} fichier(s) trouvé(s)\n")
    
    # Générer toutes les images
    generer_toutes_images(fichiers_existants)
    
    print("\n" + "="*80)
    print("✅ Génération terminée !")
    print("="*80)

if __name__ == "__main__":
    main()

