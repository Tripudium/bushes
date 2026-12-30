# Exploding Bushes • PNG collection

![The cockapoo chasing the squirrel, with a selection of sprites below](preview.png)

## Try a sprite

The game uses a 320 × 180 pixel canvas. It displays each pixel as a 3 × 3 square. To keep the drawings crisp, open the PNGs at high zoom and use nearest-neighbour scaling. Leave the background transparent when saving a character.

In the complete project, run `uv run main.py`. Luna runs automatically. Press ↑ to jump over rocks and Space to blast bushes. The main game uses the three squirrel poses in this collection. Run `uv run sprite_example/chase.py` for a simpler chase without obstacles.

## Find a picture

| Folder | Contents |
| --- | --- |
| [squirrel](squirrel/) | A 32 × 24 red squirrel. It alternates between [stretched](squirrel/squirrel.png) and [tucked](squirrel/tuck.png) strides, then [sits up](squirrel/wait.png) to wait for the dog. There is also a [left-facing](squirrel/squirrel-left.png) leap. |
| [cockapoo](cockapoo/) | Luna has an ivory coat and pale apricot ears. Both directions have standing, running and jumping poses. The jump uses the first stride. The body, tail, paw and cannon are in [parts](cockapoo/parts/). |
| [objects](objects/) | Rock, berry bush, berry, direction sign, star, cannonball and ground shadow. |
| [landscape](landscape/) | Stack the four numbered layers in order at (0, 0), or use [the whole meadow](landscape/meadow.png). The beginner exercise has its own background. |
| [scenery](scenery/) | Sun, clouds, birds, mountains, individual pines, trees in groups, flowers, field, hedge and ground. |
| [effects](effects/) | The bush explosion and star sparkles, as individual frames and sprite sheets. |
| [interface](interface/) | Title, sample scores, speed gauge, controls, keycaps, hints, crash panels and pixel font. |
| [source](source/) | The [large squirrel illustration](source/squirrel.png) and its [generation prompt](source/prompt.txt). The game-sized version is a separate pixel drawing. |

## Play an animation

A sprite sheet puts several pictures together in one PNG. Read the cells from left to right, then move down a row. Count from the top left of each cell when positioning the anchor. For example, put the dog's anchor at (80, 136) to stand on the grass.

| Sheet | Cell size | Layout | Timing | Anchor in cell |
| --- | --- | --- | --- | --- |
| [Walk right](cockapoo/walk-right.png) or [walk left](cockapoo/walk-left.png) | 36 × 32 | 4 columns, 1 row | Next pose every 10 pixels, loop | (18, 32) |
| [Explosion](effects/explosion-sheet.png) | 224 × 112 | 7 columns, 6 rows | 60 frames per second, play once | (112, 96) |
| [Sparkles](effects/sparkles-sheet.png) | 96 × 112 | 7 columns, 6 rows | 60 frames per second, play once | (48, 96) |

Both effects have 41 frames. Skip the empty last cell. Place the anchor at the base of the cleared obstacle. The space around each effect keeps it steady as the leaves and stars fly out.

The [font](interface/font.png) uses 6 × 8 cells in 16 columns. Read A to Z, 0 to 9, slash, exclamation mark, space, left arrow, right arrow and up arrow.
