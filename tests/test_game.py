"""Check the automatic runner without opening a window."""

import math
import unittest
from unittest.mock import patch

import bushes


class TestRun(unittest.TestCase):
    def test_unattended_run_crashes_and_freezes(self):
        for kind in ("rock", "bush"):
            with self.subTest(kind=kind):
                run = bushes.Run()
                run.obstacle = kind
                for _ in range(200):
                    run.advance()
                self.assertTrue(run.crashed)
                self.assertEqual(run.stars, 0)
                position = (run.x, run.speed, run.squirrel.x)
                run.jump()
                run.fire()
                run.advance()
                self.assertEqual((run.x, run.speed, run.squirrel.x), position)
                self.assertEqual(run.height, 0)
                self.assertIsNone(run.ball_x)

    def test_cannon_cannot_break_a_rock_and_jump_cannot_clear_a_bush(self):
        for kind in ("rock", "bush"):
            with self.subTest(kind=kind):
                run = bushes.Run()
                run.obstacle = kind
                run.obstacle_x = run.x + 60
                if kind == "rock":
                    run.fire()
                else:
                    run.jump()
                for _ in range(60):
                    run.advance()
                self.assertTrue(run.crashed)
                self.assertEqual(run.stars, 0)

    def test_shot_just_before_impact(self):
        run = bushes.Run()
        run.obstacle = "bush"
        run.obstacle_x = run.x + 32
        run.fire()
        run.advance()
        self.assertFalse(run.crashed)
        self.assertEqual(run.stars, 1)

    def test_squirrel_accelerates_with_luna_even_during_jumps(self):
        run = bushes.Run()
        run.x = run.squirrel.x - 60
        run.obstacle = "bush"
        run.obstacle_x = run.squirrel.x + 60
        for speed in (2, 5, 6):
            run.speed = speed
            old_x = run.squirrel.x
            run.advance()
            self.assertGreater(run.squirrel.height, 0)
            self.assertAlmostEqual(run.squirrel.x - old_x, speed + 1.5)

    def test_endless_trail_is_playable_at_every_speed(self):
        warmup = math.ceil((bushes.TOP_SPEED - bushes.START_SPEED) / bushes.ACCELERATION)
        for extra in (0, 45):
            with self.subTest(extra=extra), patch("random.randint", return_value=extra):
                run = bushes.Run()
                self.assertEqual(run.speed, bushes.START_SPEED)
                for _ in range(warmup + 5000):
                    if run.show_hint():
                        if run.obstacle == "rock":
                            run.jump()
                        else:
                            run.fire()
                    old_speed = run.speed
                    run.advance()
                    self.assertFalse(run.crashed)
                    self.assertGreaterEqual(run.speed, old_speed)
                    self.assertLessEqual(run.speed, bushes.TOP_SPEED)
                    lead = run.squirrel.x - run.x
                    self.assertGreater(lead, 40)
                    self.assertLess(lead, 210)
                self.assertEqual(run.speed, bushes.TOP_SPEED)
                self.assertGreater(run.stars, 30)


if __name__ == "__main__":
    unittest.main()
