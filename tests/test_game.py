"""Check the automatic runner without opening a window."""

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

    def test_endless_trail_is_playable_at_every_speed(self):
        for spacing in (240, 285):
            with self.subTest(spacing=spacing), patch("random.randint", return_value=spacing):
                run = bushes.Run()
                self.assertEqual(run.speed, bushes.START_SPEED)
                for _ in range(5000):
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
                    self.assertGreater(run.squirrel.x, run.x)
                self.assertEqual(run.speed, bushes.TOP_SPEED)
                self.assertGreater(run.stars, 30)


if __name__ == "__main__":
    unittest.main()
