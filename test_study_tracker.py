import os
import tempfile
import unittest

from study_tracker import StudyTracker


class StudyTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.file_name = os.path.join(self.temp_directory.name, "test_assignments.json")
        self.tracker = StudyTracker(self.file_name)

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_normal_assignment_starts_pending(self):
        assignment = self.tracker.add_assignment(
            "Python Project", "Introduction to Python", "03-12-2026"
        )
        self.assertEqual(assignment.assignment_id, "A001")
        self.assertEqual(assignment.status, "Pending")
        self.assertEqual(len(self.tracker.assignments), 1)

    def test_valid_leap_day(self):
        assignment = self.tracker.add_assignment(
            "Leap Year Task", "Python", "29-02-2028"
        )
        self.assertEqual(assignment.due_date, "29-02-2028")

    def test_invalid_date_does_not_add_record_then_corrected_date_succeeds(self):
        try:
            self.tracker.add_assignment(
                "Invalid Date Task", "Python", "31-02-2026"
            )
        except ValueError as error:
            self.assertEqual(
                str(error),
                "Enter a valid due date in DD-MM-YYYY format."
            )
        else:
            self.fail("The invalid date should raise ValueError.")

        self.assertEqual(len(self.tracker.assignments), 0)

        assignment = self.tracker.add_assignment(
            "Corrected Task", "Python", "03-12-2026"
        )
        self.assertEqual(assignment.assignment_id, "A001")
        self.assertEqual(len(self.tracker.assignments), 1)

    def test_search_is_case_insensitive(self):
        self.tracker.add_assignment("Python Project", "Programming", "03-12-2026")
        results = self.tracker.search_assignments("pYtHoN")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Python Project")

    def test_mark_completed_updates_summary(self):
        assignment = self.tracker.add_assignment("Web Task", "Web Technologies", "03-12-2026")
        self.tracker.complete_assignment(assignment.assignment_id)
        self.assertEqual(assignment.status, "Completed")
        self.assertEqual(
            self.tracker.get_summary(),
            {"total": 1, "pending": 0, "completed": 1}
        )

    def test_saved_record_can_be_loaded_again(self):
        assignment = self.tracker.add_assignment("Python CA4", "Python", "03-12-2026")
        self.tracker.complete_assignment(assignment.assignment_id)

        restarted_tracker = StudyTracker(self.file_name)
        self.assertEqual(len(restarted_tracker.assignments), 1)
        self.assertEqual(restarted_tracker.assignments[0].title, "Python CA4")
        self.assertEqual(restarted_tracker.assignments[0].status, "Completed")


if __name__ == "__main__":
    unittest.main(verbosity=2)
