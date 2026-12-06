import os
import tempfile
import unittest

from app import (
    add_assignment_ui,
    complete_assignment_ui,
    search_assignments_ui,
    view_assignments_ui,
)
from study_tracker import StudyTracker


class Phase3GradioFunctionTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.file_name = os.path.join(self.temp_directory.name, "assignments.json")
        self.tracker = StudyTracker(self.file_name)

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_add_assignment_updates_table_and_saves(self):
        tracker, rows, summary, message, title, subject, due_date = add_assignment_ui(
            "Python Interface Task", "Introduction to Python", "04-12-2026", self.tracker
        )
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][0], "A001")
        self.assertEqual(rows[0][4], "Pending")
        self.assertIn("added successfully", message)
        self.assertTrue(os.path.exists(self.file_name))

    def test_invalid_date_keeps_existing_records_unchanged(self):
        self.tracker.add_assignment("Existing Task", "Python", "04-12-2026")
        tracker, rows, summary, message, title, subject, due_date = add_assignment_ui(
            "Wrong Date Task", "Python", "31-02-2026", self.tracker
        )
        self.assertEqual(len(rows), 1)
        self.assertTrue(message.startswith("Error:"))
        self.assertEqual(title, "Wrong Date Task")

    def test_search_displays_matching_records(self):
        self.tracker.add_assignment("Python Interface Task", "Programming", "04-12-2026")
        tracker, rows, summary, message = search_assignments_ui("pYtHoN", self.tracker)
        self.assertEqual(len(rows), 1)
        self.assertIn("Found 1", message)

    def test_no_search_match_message(self):
        tracker, rows, summary, message = search_assignments_ui("unknown", self.tracker)
        self.assertEqual(rows, [])
        self.assertEqual(message, "No matching assignment found.")

    def test_complete_and_restart_retrieves_saved_status(self):
        assignment = self.tracker.add_assignment("Web Task", "Web Technologies", "05-12-2026")
        tracker, rows, summary, message, assignment_id = complete_assignment_ui(
            assignment.assignment_id, self.tracker
        )
        self.assertEqual(rows[0][4], "Completed")
        restarted_tracker = StudyTracker(self.file_name)
        self.assertEqual(restarted_tracker.assignments[0].status, "Completed")

    def test_view_assignments_returns_summary(self):
        self.tracker.add_assignment("Pending Task", "Python", "06-12-2026")
        tracker, rows, summary, message = view_assignments_ui(self.tracker)
        self.assertEqual(len(rows), 1)
        self.assertIn("Total assignments:** 1", summary)


if __name__ == "__main__":
    unittest.main(verbosity=2)
