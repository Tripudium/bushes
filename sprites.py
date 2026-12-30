"""Pixel art for Exploding Bushes. Each letter in a picture colours one square."""

import pygame

PAINT = {
    ".": None,    "#": "#32263e", "w": "#fff6d9", "s": "#ecbe91",
    "o": "#f47132", "a": "#ffac42", "r": "#bd402b", "b": "#78353a",
    "j": "#145775", "t": "#169998", "h": "#72debf", "k": "#514260",
    "g": "#cb6826", "y": "#ffba32", "l": "#fff383", "p": "#ed3f4f",
    # Luna has ivory curls with a little apricot on her ears and back.
    "f": "#fffdf7", "c": "#faf0dd", "u": "#eed2b1", "n": "#dfb68b",
    "e": "#aa7960", "v": "#ff8795",
    "D": "#454966", "M": "#72799d", "L": "#a4b0c6", "W": "#e4edf0",
}


def picture(rows):
    rows = rows.strip().splitlines()
    tile = pygame.Surface((max(map(len, rows)), len(rows)), pygame.SRCALPHA)
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != ".":
                tile.set_at((x, y), PAINT[letter])
    return tile


COCKAPOO = picture("""
..........###..###
.......###fff##fff##
......#fffcffcfccfc#
....##ffccfcccfccccf##
...#ccucccuccufffccfuc#
..#cunccffcucccfucccnun#
..#unnucccucccccucucun#
.#cunencffccccccffccnun#
.#ufnencf##ccccf##ccnfu#
#cunueuc###cccc###ccennu#
#unnneuc###cffc###cuennu#
.#nuennccfffffffffccenu#
#cfunucffff####ffffffnu#
#unnencffff####fffffenn#
.#nnenucffff##ffffcennn#
.#uen##ucf######fcu#en#
..#ee#.#ucc#vv#ccu#.##
........###eppe###
........#hh####hh#
.....###httttttttt#
....#httjttttttjj#
....#tt##jjjjjjcu#
.....##.#ucuccffff#
.......#uccuccffff#
.......#ucccccffff#
.......#nuuccccffu#
........#nnuuuuunn#
.........#########
""")

TAIL = picture("""
..##.##
.#ff#fc#
#ffccccu#
#cccu#uu#
.#cuu###
.#ucc#
..#ucc##..##
..#nuccc##cu#
...#nucccccu#
....##nnnnu#
......#####
""")

PAW = picture("""
..#uc#
.#uccc#
#ucfff#
#ufffff#
.######
""")

CANNON = picture("""
...........####
....#######lyy#
..##llllllylyg#
.#k#yyyyyygyg##
.#D#yyyyyygyg##
.#k#gggggggyg##
..##bbbbbb#ygb#
#fffc######ggb#
#uccu#.....####
.####
""")

ROCK = picture("""
........#######
.....###WWWWWLL##
....#WWWLLLLLLMML#
...#WLLLLLMLLMMML#
..#WLLLLMMMLMMMMDL#
..#LLLMMLLMMMMMDDD#
.#LLMMLLLLLMMDDDDD##
.#MMLLLLLMMMDMMDDDD#
#LMMMMMMMDMMDDDDDMD#
#MMDDDDDDDDDDDDDDDD#
.##################
""")

STAR = picture("""
.....#.....
....#l#....
....#ly#...
.###wly###.
#wlllyyyyy#
.#ylyyyyg#.
..#yygyg#..
..#yygyg#..
.#yyg#ggg#.
.#g##.##g#.
..#.....#..
""")

SIGN = picture("""
....bbbb
bbbbbbsbbbbbb
bsssssasssssgb
bayyyyyy#yyyygb
bayyyyyy##yyygb
bayy#######yyygb
boyyyyyy##yyygb
boyyyyyy#yyyygb
bggggggggggggb
bbbbbbbbbbbbb
....bggb
....bsgb
....bygb
....bygb
....bygb
....bygb
....bggb
""")


def dog_frame(step, facing):
    """Bounce the curls, wag the tail and move the paws with each step."""
    dog = pygame.Surface((36, 32), pygame.SRCALPHA)
    bounce = 1 if step == 0 else 0
    dog.blit(TAIL, (0, 17 - step))
    for x in (10 - step, 18 + step):
        pygame.draw.line(dog, PAINT["#"], (17, 24), (x + 3, 28), 5)
        pygame.draw.line(dog, PAINT["u"], (17, 24), (x + 3, 28), 3)
        dog.blit(PAW, (x, 27))
    dog.blit(COCKAPOO, (5, bounce))
    dog.blit(CANNON, (20, 15 + bounce))
    return pygame.transform.flip(dog, facing == -1, False)
