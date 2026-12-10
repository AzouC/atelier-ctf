from PIL import Image, ImageDraw


def creer_image_couverture(chemin_sortie: str, largeur: int = 600, hauteur: int = 400) -> None:
    image = Image.new("RGB", (largeur, hauteur))
    pixels = image.load()

    # Dégradé ciel -> horizon
    for y in range(hauteur):
        ratio = y / hauteur
        r = int(25 + 90 * ratio)
        g = int(60 + 130 * ratio)
        b = int(140 + 95 * ratio)
        for x in range(largeur):
            pixels[x, y] = (r, g, b)

    dessin = ImageDraw.Draw(image)
    # Soleil et reliefs géométriques
    dessin.ellipse((430, 50, 520, 140), fill=(250, 215, 90))
    dessin.polygon([(0, 400), (180, 210), (380, 400)], fill=(35, 85, 65))
    dessin.polygon([(220, 400), (430, 180), (600, 400)], fill=(25, 65, 50))

    image.save(chemin_sortie, format="PNG")


if __name__ == "__main__":
    creer_image_couverture("cover.png")
