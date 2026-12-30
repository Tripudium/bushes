"""The squirrel runs ahead of Luna and waits on the far side of obstacles."""

# Half the horizontal distance of a jump, then its height, in pixels.
JUMPS = {"rock": (45, 28), "bush": (66, 70)}


class Squirrel:
    def __init__(self):
        self.x = 122
        self.height = 0
        self.running = False
        self.jump_centre = None

    def update(self, dog_x, dog_speed, obstacle, obstacle_x, ball_x):
        if self.jump_centre is None:
            gap = self.x - dog_x
            shot_behind = ball_x is not None and dog_x < ball_x < self.x
            if gap < 64 or (shot_behind and gap < 75):
                self.running = True
            if gap >= 90:
                self.running = False
            if not self.running:
                return

            radius, peak = JUMPS[obstacle]
            if 0 < obstacle_x - self.x <= radius:
                self.jump_centre = obstacle_x
                self.radius = radius
                self.peak = peak

        # Gain a little ground on Luna with every stride, even in mid-air.
        self.x += dog_speed + 1.5

        # Remember where the jump started, even if the bush explodes.
        if self.jump_centre is not None:
            distance = (self.x - self.jump_centre) / self.radius
            self.height = max(0, round(self.peak * (1 - distance ** 2)))
            if distance >= 1:
                self.jump_centre = None

    def pose(self):
        if not self.running:
            return "wait"
        if self.jump_centre is not None or (self.x // 14) % 2 == 0:
            return "stretch"
        return "tuck"
