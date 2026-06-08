#!/usr/bin/env python3
"""
Lanceur du Projet FPGA Camera
Permet de choisir entre mode réel FPGA et mode simulation
"""

import sys
import os

def print_menu():
    """Affiche le menu principal"""
    print("=== FPGA Camera Project ===")
    print()
    print("Choisissez le mode d'exécution :")
    print("1. Mode Simulation (sans FPGA - recommandé pour commencer)")
    print("2. Mode FPGA Réel (nécessite Quartus et matériel FPGA)")
    print("3. Test Communication FPGA (test des signaux)")
    print("4. Quitter")
    print()

def main():
    while True:
        print_menu()
        try:
            choice = input("Votre choix (1-4) : ").strip()

            if choice == "1":
                print("\nDémarrage du mode simulation...")
                print("Ce mode utilise une interface graphique pour simuler le FPGA")
                print("Pas besoin de Quartus ou de matériel FPGA !")
                print()
                os.system("python main_simulation.py")

            elif choice == "2":
                print("\nDémarrage du mode FPGA réel...")
                print("Assurez-vous que votre FPGA est programmé avec fpga_shape_detector.vhd")
                print("et connecté au port série configuré (COM3 par défaut)")
                print()
                input("Appuyez sur Entrée pour continuer...")
                os.system("python main.py")

            elif choice == "3":
                print("\nTest de la communication FPGA...")
                os.system("python test_fpga_communication.py")
                input("\nAppuyez sur Entrée pour continuer...")

            elif choice == "4":
                print("\nAu revoir !")
                sys.exit(0)

            else:
                print("\nChoix invalide. Veuillez choisir 1, 2, 3 ou 4.")
                input("Appuyez sur Entrée pour continuer...")

        except KeyboardInterrupt:
            print("\n\nInterruption détectée. Au revoir !")
            sys.exit(0)
        except Exception as e:
            print(f"\nErreur : {e}")
            input("Appuyez sur Entrée pour continuer...")

        print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    main()