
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

SPECIAL_COLORS = {
    "Cornsyrup": (185, 92, 0),
    "Lime": (108, 132, 0)
}

SPECIAL_TOLERANCE = 12

# check for cornsyrup/lime

def check_special_color(r, g, b):

    for name, (sr, sg, sb) in SPECIAL_COLORS.items():

        distance = (
            (r - sr) ** 2 +
            (g - sg) ** 2 +
            (b - sb) ** 2
        ) ** 0.5

        if distance <= SPECIAL_TOLERANCE:
            return name

    return None


def analyze_hex(hexcode):

    # is it a valid hexcode?
    hexcode = hexcode.strip().lstrip("#")

    if not re.fullmatch(r"[0-9a-fA-F]{6}", hexcode):
        raise ValueError("Invalid HEX code. Use #RRGGBB.")

    # hex -> rgb
    r = int(hexcode[0:2], 16)
    g = int(hexcode[2:4], 16)
    b = int(hexcode[4:6], 16)

    # check for special caste
    special = check_special_color(r, g, b)

    # special classification result
    if special:
        return {
            "hex": "#" + hexcode.upper(),
            "hue": None,
            "saturation": None,
            "brightness": None,
            "caste": None,
            "subshade": None,
            "special": special
        }

    # rgb -> hsv
    h, s, v = colorsys.rgb_to_hsv(
        r / 255,
        g / 255,
        b / 255
    )

    # conversion to degrees & percentages
    hue = round(h * 360) % 360
    saturation = round(s * 100)
    brightness = round(v * 100)

    # find caste
    caste = None

    for minimum, maximum, name in CASTES:
        if minimum <= hue <= maximum:
            caste = name
            break

    # redblood wraparound
    if hue >= 346:
        caste = "Redblood"

    # find subshade
    subshade = None

    if caste is not None:
        if brightness <= 32:
            subshade = SUBSHADES[caste]["darkest"]
        elif brightness <= 66:
            subshade = SUBSHADES[caste]["average"]
        else:
            subshade = SUBSHADES[caste]["brightest"]

    # reg classification result
    return {
        "hex": "#" + hexcode.upper(),
        "hue": hue,
        "saturation": saturation,
        "brightness": brightness,
        "caste": caste,
        "subshade": subshade,
        "special": None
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

        if result["special"]:
            print("Special Classification:", result["special"])

        else:
            print("Hue:", result["hue"], "degrees")
            print("Saturation:", result["saturation"], "%")
            print("Brightness:", result["brightness"], "%")
            print("Caste:", result["caste"])
            print("Subshade:", result["subshade"])

    except ValueError as error:
        print("Error:", error)
