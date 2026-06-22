import unittest

from drone_agent.specs import SpecError, validate_hardware_profile, validate_module_manifest


class SpecValidationTests(unittest.TestCase):
    def test_valid_module_manifest(self):
        validate_module_manifest(
            {
                "schema_version": "0.1",
                "id": "warehouse-inspection",
                "name": "Warehouse Inspection",
                "version": "0.1.0",
                "type": "mission",
                "entrypoint": "module.py",
                "capabilities": ["waypoint", "capture"],
                "requires": {"adapters": ["mavsdk"]},
                "safety": {"requires_human_confirm": True},
            }
        )

    def test_rejects_bad_module_id(self):
        with self.assertRaises(SpecError):
            validate_module_manifest(
                {
                    "schema_version": "0.1",
                    "id": "Warehouse Inspection",
                    "name": "Warehouse Inspection",
                    "version": "0.1.0",
                    "type": "mission",
                    "entrypoint": "module.py",
                    "capabilities": ["waypoint"],
                    "requires": {},
                    "safety": {},
                }
            )

    def test_hardware_profile_requires_manual_rc(self):
        with self.assertRaises(SpecError):
            validate_hardware_profile(
                {
                    "schema_version": "0.1",
                    "id": "f450",
                    "name": "F450",
                    "autopilot": {},
                    "companion_computer": {},
                    "links": {},
                    "capabilities": ["capture"],
                    "safety": {"manual_rc_required": False},
                }
            )


if __name__ == "__main__":
    unittest.main()
