# Where each number hides in assets/scene.png.
# Format: day: (x, y, size, rotation)
#   x, y      position of the number's centre, in pixels of the original image (1086 x 1448)
#   size      base font size (multiplied by SIZE_SCALE in build.py)
#   rotation  tilt in degrees, so the number follows the object (-90 = vertical, reads bottom to top)
# The colour is NOT set here: build.py samples the pixels under each spot and picks a matching colour.
# Each day's present (src/days.js) is related to the object that hides its number.

SPOTS = {
    1: (452, 1252, 17, -10),  # puppy on the rug
    2: (764, 958, 16, -8),    # Tio de Nadal's red hat        -> Caga Tio
    3: (488, 364, 15, 0),     # star on top of the tree
    4: (826, 1186, 18, 0),    # roscon on the table           -> roscon de Reyes
    5: (226, 1053, 12, 0),    # heart cookie on the tray      -> hot chocolate
    6: (213, 734, 12, 0),     # boot on the window sill       -> St. Nicholas
    7: (178, 888, 19, -15),   # plaid pillow
    8: (128, 1272, 19, 0),    # yarn basket                   -> challenge
    9: (958, 1042, 15, 20),   # nativity roof                 -> caganer
    10: (771, 768, 19, 8),    # cream stocking
    11: (272, 984, 15, -8),   # sleeping cat
    12: (197, 287, 14, 0),    # golden spider in the window   -> Ukrainian spider
    13: (522, 288, 16, 0),    # brass lamp shade              -> Santa Lucia (light)
    14: (681, 494, 12, 0),    # nutcracker on the shelf
    15: (1012, 842, 17, 0),   # fireplace bricks, right side  -> mulled wine
    16: (952, 776, 18, 10),   # red stocking
    17: (690, 424, 12, 0),    # snow globe                    -> Jingle Bells
    18: (472, 937, 15, 6),    # gift tag under the tree       -> movie night
    19: (576, 352, 14, -90),  # red book spine                -> Iceland book flood
    20: (948, 468, 17, 0),    # snowy painting                -> O Holy Night
    21: (300, 1352, 21, 0),   # rug pattern, bottom left      -> tangyuan
    22: (128, 528, 14, -6),   # shop awning outside           -> El Gordo
    23: (944, 1210, 17, 0),   # plate on the table            -> KFC in Japan
    24: (419, 320, 15, 0),    # clock showing 11:59           -> Christmas Eve message
}
