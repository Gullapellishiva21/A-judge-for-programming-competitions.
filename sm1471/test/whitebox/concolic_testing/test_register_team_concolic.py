
import io
import json
import os
import shutil
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import sm1471.register_team as rt

PARTICIPANT = ["Asha", "asha@x.com", "Cup"]
TEAM = ["Rockets", "Leo", "leo@x.com", "Cup"]
OLD_PARTICIPANT = {"id": 1, "type": "participant", "name": "Asha", "email": "ASHA@x.com", "contest": "cup"}
OLD_TEAM = {"id": 1, "type": "team", "team_name": "ROCKETS", "leader_name": "Leo", "email": "leo@x.com", "contest": "cup"}


class TestRegisterTeamConcolic(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.path = os.path.join(self.folder, "registrations.json")
        patcher = patch.object(rt, "FILE_NAME", self.path)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(shutil.rmtree, self.folder, True)

    def seed(self, items):
        with open(self.path, "w") as handle:
            json.dump(items, handle)

    def saved(self):
        with open(self.path) as handle:
            return json.load(handle)

    def run_function(self, function, answers):
        buffer = io.StringIO()
        with patch("builtins.input", side_effect=answers), redirect_stdout(buffer):
            function()
        return buffer.getvalue()

    def test_run1(self):
        self.assertEqual(rt.load_registrations(), [])

    def test_run2(self):
        self.seed([{"id": 1}])
        self.assertEqual(rt.load_registrations(), [{"id": 1}])

    def test_run3(self):
        with open(self.path, "w") as handle:
            handle.write("not json")
        self.assertEqual(rt.load_registrations(), [])

    def test_run4(self):
        os.mkdir(self.path)
        self.assertEqual(rt.load_registrations(), [])

    def test_run5(self):
        rt.save_registrations([{"id": 1}])
        self.assertEqual(self.saved(), [{"id": 1}])
        with open(self.path) as handle:
            self.assertTrue(handle.read().startswith("[\n    {"))

    def test_run6(self):
        out = self.run_function(rt.register_participant, PARTICIPANT)
        self.assertIn("Participant registered successfully!", out)
        self.assertEqual(self.saved()[0]["id"], 1)
        self.assertEqual(self.saved()[0]["type"], "participant")

    def test_run7(self):
        self.seed([OLD_PARTICIPANT])
        out = self.run_function(rt.register_participant, PARTICIPANT)
        self.assertIn("Error: Participant already registered.", out)
        self.assertEqual(len(self.saved()), 1)

    def test_run8(self):
        self.seed([OLD_PARTICIPANT])
        out = self.run_function(rt.register_participant, ["Asha", "asha@x.com", "Other"])
        self.assertIn("Participant registered successfully!", out)
        self.assertEqual(self.saved()[1]["id"], 2)

    def test_run9(self):
        self.seed([OLD_PARTICIPANT])
        out = self.run_function(rt.register_participant, ["Asha", "other@x.com", "Cup"])
        self.assertIn("Participant registered successfully!", out)
        self.assertEqual(len(self.saved()), 2)

    def test_run10(self):
        self.seed([dict(OLD_TEAM, email="asha@x.com")])
        out = self.run_function(rt.register_participant, PARTICIPANT)
        self.assertIn("Participant registered successfully!", out)
        self.assertEqual(len(self.saved()), 2)

    def test_run11(self):
        out = self.run_function(rt.register_participant, ["Asha", "asha", "Cup"])
        self.assertIn("Error: Invalid email address.", out)
        self.assertFalse(os.path.exists(self.path))

    def test_run12(self):
        out = self.run_function(rt.register_participant, ["Asha", "asha@x", "Cup"])
        self.assertIn("Error: Invalid email address.", out)
        self.assertFalse(os.path.exists(self.path))

    def test_run13(self):
        out = self.run_function(rt.register_participant, ["", "asha@x.com", "Cup"])
        self.assertIn("Error: All fields are required.", out)
        self.assertFalse(os.path.exists(self.path))

    def test_run14(self):
        out = self.run_function(rt.register_participant, ["Asha", "  ", "Cup"])
        self.assertIn("Error: All fields are required.", out)

    def test_run15(self):
        out = self.run_function(rt.register_participant, ["Asha", "asha@x.com", ""])
        self.assertIn("Error: All fields are required.", out)

    def test_run16(self):
        out = self.run_function(rt.register_team, TEAM)
        self.assertIn("Team registered successfully!", out)
        self.assertEqual(self.saved()[0]["id"], 1)
        self.assertEqual(self.saved()[0]["type"], "team")

    def test_run17(self):
        self.seed([OLD_TEAM])
        out = self.run_function(rt.register_team, TEAM)
        self.assertIn("Error: Team already registered.", out)
        self.assertEqual(len(self.saved()), 1)

    def test_run18(self):
        self.seed([OLD_TEAM])
        out = self.run_function(rt.register_team, ["Rockets", "Leo", "leo@x.com", "Other"])
        self.assertIn("Team registered successfully!", out)
        self.assertEqual(self.saved()[1]["id"], 2)

    def test_run19(self):
        self.seed([OLD_TEAM])
        out = self.run_function(rt.register_team, ["Comets", "Leo", "leo@x.com", "Cup"])
        self.assertIn("Team registered successfully!", out)
        self.assertEqual(len(self.saved()), 2)

    def test_run20(self):
        self.seed([dict(OLD_PARTICIPANT, name="Rockets", email="x@y.com")])
        out = self.run_function(rt.register_team, TEAM)
        self.assertIn("Team registered successfully!", out)
        self.assertEqual(len(self.saved()), 2)

    def test_run21(self):
        out = self.run_function(rt.register_team, ["Rockets", "Leo", "leo", "Cup"])
        self.assertIn("Error: Invalid email address.", out)
        self.assertFalse(os.path.exists(self.path))

    def test_run22(self):
        out = self.run_function(rt.register_team, ["Rockets", "Leo", "leo@x", "Cup"])
        self.assertIn("Error: Invalid email address.", out)
        self.assertFalse(os.path.exists(self.path))

    def test_run23(self):
        out = self.run_function(rt.register_team, ["", "Leo", "leo@x.com", "Cup"])
        self.assertIn("Error: All fields are required.", out)
        self.assertFalse(os.path.exists(self.path))

    def test_run24(self):
        out = self.run_function(rt.register_team, ["Rockets", "", "leo@x.com", "Cup"])
        self.assertIn("Error: All fields are required.", out)

    def test_run25(self):
        out = self.run_function(rt.register_team, ["Rockets", "Leo", "", "Cup"])
        self.assertIn("Error: All fields are required.", out)

    def test_run26(self):
        out = self.run_function(rt.register_team, ["Rockets", "Leo", "leo@x.com", ""])
        self.assertIn("Error: All fields are required.", out)

    def test_run27(self):
        out = self.run_function(rt.view_registrations, [])
        self.assertIn("No registrations found.", out)

    def test_run28(self):
        self.seed([OLD_PARTICIPANT, OLD_TEAM])
        out = self.run_function(rt.view_registrations, [])
        self.assertIn("--- All Registrations ---", out)
        self.assertIn(str(OLD_PARTICIPANT), out)
        self.assertIn(str(OLD_TEAM), out)

    def test_run29(self):
        out = self.run_function(rt.main, ["4"])
        self.assertIn("Exiting registration system.", out)

    def test_run30(self):
        out = self.run_function(rt.main, ["x", "4"])
        self.assertIn("Invalid choice. Please try again.", out)

    def test_run31(self):
        out = self.run_function(rt.main, ["3", "4"])
        self.assertIn("No registrations found.", out)

    def test_run32(self):
        out = self.run_function(rt.main, ["2"] + TEAM + ["4"])
        self.assertIn("Team registered successfully!", out)

    def test_run33(self):
        out = self.run_function(rt.main, ["1"] + PARTICIPANT + ["4"])
        self.assertIn("Participant registered successfully!", out)


if __name__ == "__main__":
    unittest.main()