import sys
from PIL import Image


def extraire_message(chemin_image: str) -> str:
    img = Image.open(chemin_image).convert("RGB")
    octets_rgb = img.tobytes()

    octets_extraits = bytearray()
    octet_courant = 0
    compteur_bits = 0

    for composante in octets_rgb:
        octet_courant = (octet_courant << 1) | (composante & 1)
        compteur_bits += 1

        if compteur_bits == 8:
            if octet_courant == 0:
                break
            octets_extraits.append(octet_courant)
            octet_courant = 0
            compteur_bits = 0

    return octets_extraits.decode("utf-8", errors="replace")


if __name__ == "__main__":
    cible = sys.argv[1] if len(sys.argv) > 1 else "paysage.png"
    print(extraire_message(cible))
