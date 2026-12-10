import sys
from PIL import Image


def texte_vers_bits(message: str) -> list[int]:
    donnees = message.encode("utf-8") + b"\x00"  # Délimiteur de fin de chaîne
    bits = []
    for octet in donnees:
        for decalage in range(7, -1, -1):  # MSB vers LSB
            bits.append((octet >> decalage) & 1)
    return bits


def cacher_message(image_entree: str, image_sortie: str, message: str) -> None:
    img = Image.open(image_entree).convert("RGB")
    octets_rgb = bytearray(img.tobytes())
    bits = texte_vers_bits(message)

    if len(bits) > len(octets_rgb):
        raise ValueError("Image trop petite pour contenir ce message.")

    for i, bit in enumerate(bits):
        octets_rgb[i] = (octets_rgb[i] & 0xFE) | bit

    img_modifiee = Image.frombytes("RGB", img.size, bytes(octets_rgb))
    img_modifiee.save(image_sortie, format="PNG")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(f"Usage: python {sys.argv[0]} <entree.png> <sortie.png> <message>")
        sys.exit(1)
    cacher_message(sys.argv[1], sys.argv[2], sys.argv[3])
