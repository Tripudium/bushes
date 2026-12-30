# Exploding Bushes

Luna sets off after the squirrel as soon as the game opens. She starts slowly and speeds up. Jump over rocks and blast bushes to earn a star for each obstacle. The trail keeps going until Luna crashes. How many stars can you collect?

![The squirrel leaping over a bush as Luna gives chase](preview.png)

## Play with uv

If you downloaded a zip, extract it first. With [uv](https://docs.astral.sh/uv/getting-started/installation/) installed, open a terminal in the project folder and run the game.

```sh
uv run main.py
```

On a Mac you can also double-click **Play.command**. Both launchers use the same project environment. The first run creates `.venv` and installs Pygame Community Edition. You don't need to activate the environment.

To try the smaller coding exercise, run `uv run first_steps.py`.

| Key | What happens |
| --- | --- |
| ↑ | Jump when the cue appears below a rock. |
| Space | Fire at a bush to make it explode. |
| R | Start a fresh run at the slowest speed. |
| Esc | Quit. |

Luna runs by herself. The squirrel can leap over a bush, but Luna needs her cannon. The bars at the top right show her speed. The game remembers your best score until you close the window.

## Use the same environment in Thonny

1. Run `uv sync --locked` in the project folder if you haven't run the game yet.
2. In [Thonny](https://thonny.org/), open the interpreter settings and select the project's Python executable. On macOS or Linux choose `.venv/bin/python`. On Windows choose `.venv\Scripts\python.exe`. On a Mac, press **Command + Shift + .** in the file picker to show hidden folders.
3. Open **bushes.py** or **first_steps.py** and press the green Run button or F5.

## Your first coding challenge

Open **first_steps.py** in Thonny and run it. Hold → to move the cockapoo. Close the game window to go back to the code.

1. Find `speed = 3`. Predict what will happen if you change 3 to 6. Save and run it again.
2. Make the cockapoo walk left. Find the two lines that move it right. Copy them under the comment about your new rule. Change `K_RIGHT` to `K_LEFT`. What should replace `+=` so that the position gets smaller?
3. Try changing `"skyblue"` to `"pink"`. What else could you change?

<details>
<summary>Need a hint for walking left?</summary>

Line up the two `if`s. The indented line belongs to the test above it.

```python
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_LEFT]:
        x -= speed
```

</details>

## Make the game your own

Open **bushes.py** again. Try one change at a time, then save and run.

- **Pace** — Change `ACCELERATION` from `0.0007` to `0`. What happens to the speed gauge? Try `0.0014` next.
- **Moon jump** — Change `GRAVITY` from `0.09` to `0.075`. Do you spend more or less time in the air? Find the line that takes gravity away from your jump speed.
- **Squirrel leaps** — Open **squirrel.py**. In `JUMPS`, change the bush jump from `(66, 70)` to `(66, 85)`. What changes when the squirrel jumps? What stays the same?
- **Design a trail** — Python shuffles `TRAIL` again whenever Luna finishes a batch. Can you make a game with only rocks?
- **Choose the order** — Put a `#` in front of `random.shuffle(self.obstacles)`. Play twice and see what still changes.
- **Change the costume** — In **sprites.py**, find the cockapoo under `COCKAPOO = picture`. Change a few `t` squares to `p` to give the cockapoo a red scarf. Save the file and run **bushes.py**.

The drawings live in **sprites.py** and **landscape.py**. **meadow.py** puts them on the screen and animates the explosions.

## Try the PNG sprites

Open the [illustrated guide](assets/README.md) to find the dog, squirrel, obstacles, scenery and animations. The main game loads the running and waiting poses from **assets/squirrel** and draws the rest in Python.

Run `uv run sprite_example/chase.py` and hold **→** to chase the squirrel. Try changing the number `90` in **chase.py** to see how close the cockapoo can get.

To see just one picture, run `uv run sprite_example/show.py assets/squirrel/squirrel.png`. Try replacing that path with one of your own PNG files.

## Managing the project

`.python-version` selects Python 3.13. `pyproject.toml` lists the dependencies and `uv.lock` records the resolved versions. Keep all three in Git. Each computer builds its own `.venv`, which Git ignores.

- Run `uv sync --locked` to set up a fresh checkout with the recorded versions.
- Use `uv add package-name` or `uv remove package-name` to change dependencies.
- To update Pygame within the allowed range, run `uv lock --upgrade-package pygame-ce` followed by `uv sync`.
