import secrets
import string
import argparse
import sys

def generate_complex_password(length=24):
    """
    Génère un mot de passe complexe et sécurisé basé sur les normes actuelles.
    Utilise le module 'secrets' pour une génération cryptographiquement sûre.
    """
    if length < 12:
        print("Attention : Un mot de passe de moins de 12 caractères n'est pas considéré comme 'très complexe'.")
        print("Utilisation de la longueur minimale recommandée : 12")
        length = 12

    # Définition des jeux de caractères
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation.replace('"', '').replace("'", "").replace("`", "") # Éviter les quotes problématiques

    # S'assurer qu'au moins un caractère de chaque type est présent
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(symbols)
    ]

    # Compléter avec des caractères aléatoires de tous les types réunis
    all_characters = lowercase + uppercase + digits + symbols
    password += [secrets.choice(all_characters) for _ in range(length - 4)]

    # Mélanger le tout pour ne pas avoir les types forcés au début
    secrets.SystemRandom().shuffle(password)

    return ''.join(password)

def main():
    parser = argparse.ArgumentParser(description="Générateur de mots de passe ultra-sécurisés.")
    parser.add_argument("-l", "--length", type=int, default=24, help="Longueur du mot de passe (défaut: 24)")
    parser.add_argument("-n", "--count", type=int, default=1, help="Nombre de mots de passe à générer (défaut: 1)")
    
    args = parser.parse_args()
    
    print("-" * 50)
    print(" GENERATEUR DE MOTS DE PASSE ULTRA-COMPLEXES")
    print("-" * 50)
    
    for i in range(args.count):
        pw = generate_complex_password(args.length)
        print(f" Mot de passe {i+1:02d} : {pw}")
    
    print("-" * 50)

if __name__ == "__main__":
    # S'assurer que la sortie est en UTF-8
    if sys.stdout.encoding != 'utf-8':
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    main()
