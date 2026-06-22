import unittest

from drone_agent.mission import MissionError, render_plan, validate_mission


class MissionValidationTests(unittest.TestCase):
    def test_valid_flight_mission_requires_confirmation(self):
        mission = validate_mission(
            {
                "mission_id": "demo",
                "vehicle": "simulator",
                "requires_human_confirm": True,
                "tasks": [{"type": "takeoff", "altitude_m": 2.0}],
            }
        )

        self.assertEqual(mission.mission_id, "demo")
        self.assertIn("takeoff", render_plan(mission))

    def test_rejects_flight_without_confirmation(self):
        with self.assertRaises(MissionError):
            validate_mission(
                {
                    "mission_id": "unsafe",
                    "vehicle": "simulator",
                    "requires_human_confirm": False,
                    "tasks": [{"type": "takeoff", "altitude_m": 2.0}],
                }
            )

    def test_allows_non_flight_without_confirmation(self):
        mission = validate_mission(
            {
                "mission_id": "analysis-only",
                "vehicle": "simulator",
                "requires_human_confirm": False,
                "tasks": [{"type": "analyze", "source": "latest_capture"}],
            }
        )

        self.assertEqual(mission.tasks[0]["type"], "analyze")


if __name__ == "__main__":
    unittest.main()

