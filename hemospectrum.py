
import colorsys
import re

#castes
CASTES = [
    (0, 15, "Redblood"),
    (16, 45, "Bronzeblood"),
    (46, 75, "Yellowblood"),
    (76, 135, "Greenblood"),
    (136, 165, "Jadeblood"),
    (166, 195, "Tealblood"),
    (196, 225, "Blueblood"),
    (226, 255, "Indigoblood"),
    (256, 285, "Purpleblood"),
    (286, 315, "Violetblood"),
    (316, 345, "Fuchsiablood"),
]

SUBSHADES = {
    "Redblood": {
        "brightest": "Scarletblood",
        "average": "Rustblood",
        "darkest": "Maroonblood"
    },

    "Bronzeblood": {
        "brightest": "Clayblood",
        "average": "Colablood",
        "darkest": "Umbrablood"
    },

    "Yellowblood": {
        "brightest": "Goldblood",
        "average": "Mustardblood",
        "darkest": "Ciderblood"
    },

    "Greenblood": {
        "brightest": "Cloverblood",
        "average": "Oliveblood",
        "darkest": "Ochreblood"
    },

    "Jadeblood": {
        "brightest": "Fernblood",
        "average": "Viridianblood",
        "darkest": "Mossblood"
    },

    "Tealblood": {
        "brightest": "Cyanblood",
        "average": "Turquoiseblood",
        "darkest": "Cyprusblood"
    },

    "Blueblood": {
        "brightest": "Aegeanblood",
        "average": "Cobaltblood",
        "darkest": "Prussianblood"
    },

    "Indigoblood": {
        "brightest": "Denimblood",
        "average": "Navyblood",
        "darkest": "Midnightblood"
    },

    "Purpleblood": {
        "brightest": "Amethystblood",
        "average": "Jamblood",
        "darkest": "Aubergineblood"
    },

    "Violetblood": {
        "brightest": "Orchidblood",
        "average": "Magentablood",
        "darkest": "Byzantineblood"
    },

    "Fuchsiablood": {
        "brightest": "Roseblood",
        "average": "Ceriseblood",
        "darkest": "Wineblood"
    }
}

def analyze_hex(hexcode):

    # is it a valid hexcode
    hexcode = hexcode.strip().lstrip("#")

    if not re.fullmatch(r"[0-9a-fA-F]{6}", hexcode):
        raise ValueError("Invalid HEX code. Use #RRGGBB.")

    # hex to rgn
    r = int(hexcode[0:2], 16) / 255
    g = int(hexcode[2:4], 16) / 255
    b = int(hexcode[4:6], 16) / 255

    # rgb to hsv
    h, s, v = colorsys.rgb_to_hsv(r, g, b)

    # degrees & percentages
    hue = round(h * 360) % 360
    saturation = round(s * 100)
    brightness = round(v * 100)

    # what caste
    caste = None

    for minimum, maximum, name in CASTES:
        if minimum <= hue <= maximum:
            caste = name
            break

    # subshade finding

    subshade = None

    if caste is not None:

        if brightness <= 32:
            subshade = SUBSHADES[caste]["darkest"]

        elif brightness <= 66:
            subshade = SUBSHADES[caste]["average"]

        else:
            subshade = SUBSHADES[caste]["brightest"]

    return {
        "hex": "#" + hexcode.upper(),
        "hue": hue,
        "saturation": saturation,
        "brightness": brightness,
        "caste": caste,
        "subshade": subshade,
    }

# results
while True:

    user_input = input("\nEnter HEX code (or 'exit'): ")

    if user_input.lower() == "exit":
        break

    try:
        result = analyze_hex(user_input)

        print("\n--- HEMOSPECTRUM ANALYSIS ---")
        print("HEX:", result["hex"])
        print("Hue:", result["hue"], "degrees")
        print("Saturation:", result["saturation"], "%")
        print("Brightness:", result["brightness"], "%")
        print("Caste:", result["caste"])
        print("Subshade:", result["subshade"])

    except ValueError as error:
        print("Error:", error)