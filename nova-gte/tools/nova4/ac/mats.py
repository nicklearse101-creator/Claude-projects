"""What every Blender material becomes in Assetto Corsa. Colours are the ones measured for the model (nova4/materials.py)."""
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
# small solid-coloured parts share ONE material and one palette picture: colour, (specular, gloss, reflection)
P = dict(plastic=(.18, .22, .035), satin=(.30, .35, .07), gloss=(.75, .85, .16), metal=(.85, .62, .42), bright=(1., .85, .95), dull=(.30, .30, .10), matt=(.04, .10, 0.))
PAL = {
 'red': ('b01016', 'satin'), 'white': ('d6d6d2', 'satin'), 'cream': ('c9c3b2', 'satin'), 'yellow': ('e0ac00', 'satin'), 'blue': ('12489c', 'satin'), 'orange': ('e0650c', 'satin'), 'green': ('2c7a3c', 'satin'), 'blue_w': ('2a55a8', 'satin'),
 'cable_red': ('b81414', 'satin'), 'coolant': ('c6c0aa', 'plastic'), 'bottle': ('bdbdb0', 'plastic'), 'fluid_b': ('8fbcc2', 'plastic'), 'fluid_g': ('acbb8a', 'plastic'), 'card': ('5b5850', 'matt'), 'card_lt': ('bfbaa9', 'matt'), 'pinstripe': ('c01a20', 'gloss'),
 'hose': ('242425', 'satin'), 'passiv': ('74664a', 'metal'), 'zinc': ('86805f', 'metal'), 'gold': ('8c7437', 'metal'), 'copper': ('8a4f2e', 'metal'), 'chrome': ('8a8c8e', 'bright'), 'steel': ('74767a', 'metal'), 'exhaust': ('5c5a57', 'metal'),
 'needle': ('e8d8be', 'plastic'), 'lamp_rim': ('b4b7b4', 'gloss'), 'black_gloss': ('0b0b0c', 'gloss'), 'dial_plate': ('17191c', 'plastic'), 'decal': ('8c9094', 'gloss'), 'dark': ('070707', 'matt'), 'disc': ('6e7072', 'metal'), 'ivory': ('a9a79e', 'plastic'), 'rust': ('5f3b28', 'dull')}
# tiled surfaces: colour, normal picture, tile size in metres, (ambient, diffuse, specular, exponent, fresnel now / power / most), mottling
NM = {
 'dash': ('565554', 'grain', .060, (.34, .30, .025, 8, .008, 4., .045), .02), 'dash_dk': ('2a2b2d', 'grain', .060, (.34, .32, .025, 8, .008, 4., .05), .02), 'dash_lt': ('6e6c68', 'grain', .060, (.34, .30, .025, 8, .008, 4., .045), .02),
 'trim': ('1e2022', 'grain', .060, (.36, .32, .030, 9, .010, 4., .07), .02), 'trim_grey': ('202224', 'grain', .060, (.36, .32, .030, 9, .010, 4., .07), .02), 'trim_rail': ('4a4a45', 'grain', .060, (.34, .30, .030, 9, .010, 4., .06), .02),
 'black_sat': ('151617', None, .060, (.36, .32, .06, 24, .018, 4., .16), 0), 'black_mat': ('131415', 'rough', .080, (.36, .32, .015, 7, .006, 4., .04), .02), 'rubber': ('121213', 'rough', .080, (.36, .32, .02, 8, .008, 4., .06), .02),
 'under': ('131313', 'rough', .120, (.30, .28, .01, 5, 0., 4., .02), .06), 'felt': ('161616', 'felt', .090, (.32, .30, 0., 4, 0., 4., 0.), .08), 'headliner': ('a09f99', 'felt', .090, (.32, .30, 0., 4, 0., 4., .01), .015),
 'velour': ('625f5c', 'velour', .120, (.34, .32, .005, 3, .003, 3., .04), .03), 'velour_dk': ('3d3b3b', 'velour', .120, (.34, .32, .005, 3, .003, 3., .04), .03), 'belt': ('0f0f10', 'weave', .024, (.34, .32, .02, 7, .006, 3., .04), .03),
 'carpet': ('28282a', 'carpet', .110, (.32, .30, 0., 4, 0., 4., .01), .28), 'carpet_boot': ('424243', 'carpet', .110, (.32, .30, 0., 4, 0., 4., .01), .24), 'leather': ('161718', 'leather', .050, (.34, .30, .04, 12, .012, 4., .08), .03),
 'cast': ('6c6e6e', 'rough', .040, (.26, .24, .14, 16, .06, 2.5, .25), .05), 'cast_dark': ('3f4040', 'rough', .040, (.26, .24, .08, 12, .03, 3., .14), .05), 'iron': ('2f2b28', 'rough', .040, (.28, .26, .05, 10, .01, 3., .08), .08), 'manifold': ('3a2f2a', 'rough', .030, (.28, .26, .02, 8, .0, 3., .05), .14),
 'paint_in': ('3c4146', None, .060, (.32, .30, .10, 50, .030, 4., .24), 0)}
# printed pictures with their own coordinates: file, see-through, shine
PIC = {'stripe': ('stripe', 0, (.34, .33, .02, 4)), 'plate_f': ('plate_f', 0, (.34, .34, .3, 60)), 'plate_r': ('plate_r', 0, (.34, .34, .3, 60)), 'vx_label': ('vx_label', 0, (.3, .3, .3, 40)), 'bosch': ('bosch', 0, (.3, .3, .3, 40)), 'radio': ('radio', 0, (.3, .3, .25, 40)),
       'vin': ('vin', 0, (.3, .3, .3, 40)), 'afm': ('afm', 0, (.3, .3, .2, 30)), 'achtung': ('achtung', 0, (.3, .3, .1, 20)), 'clock': ('clock', 0, (.3, .3, .1, 20)), 'gauges': ('gauges', 0, (.3, .3, .05, 20))}
GLASS = {'glass', 'glass_ws', 'glass_dark', 'glass_clear'}
