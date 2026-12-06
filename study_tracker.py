# json stores the records; datetime validates the due-date format.
import json
from datetime import datetime


# One Assignment object represents one task entered by the student.
class Assignment:
    def __init__(self, assignment_id, title, subject, due_date, status="Pending"):
        self.assignment_id = assignment_id
        self.title = title
        self.subject = subject
        self.due_date = due_date
        self.status = status

    # Change this record from Pending to Completed.
    def mark_completed(self):
        self.status = "Completed"

    # JSON cannot save a custom object directly, so return a dictionary.
    def to_dict(self):
        return {
            "assignment_id": self.assignment_id,
            "title": self.title,
            "subject": self.subject,
            "due_date": self.due_date,
            "status": self.status
        }

    # Rebuild an Assignment object from a dictionary loaded from JSON.
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["assignment_id"],
            data["title"],
            data["subject"],
            data["due_date"],
            data.get("status", "Pending")
        )


# StudyTracker manages the complete list of assignments.
class StudyTracker:
    def __init__(self, file_name="assignments.json"):
        self.assignments = []
        self.status_options = ("Pending", "Completed")
        self.file_name = file_name
        self.load_assignments()

    def validate_text(self, value, error_message):
        value = value.strip()
        if not value:
            raise ValueError(error_message)
        return value

    # strptime checks both the requested format and the calendar date.
    def validate_due_date(self, due_date):
        due_date = due_date.strip()
        try:
            parsed_date = datetime.strptime(due_date, "%d-%m-%Y")
        except ValueError:
            raise ValueError("Enter a valid due date in DD-MM-YYYY format.") from None

        if parsed_date.strftime("%d-%m-%Y") != due_date:
            raise ValueError("Enter a valid due date in DD-MM-YYYY format.")

        return due_date

    def generate_assignment_id(self):
        highest_number = 0
        for assignment in self.assignments:
            try:
                current_number = int(assignment.assignment_id[1:])
                highest_number = max(highest_number, current_number)
            except (ValueError, IndexError):
                continue
        return f"A{highest_number + 1:03d}"

    # Validate input, create an object, add it to the list and save it.
    def add_assignment(self, title, subject, due_date):
        title = self.validate_text(title, "Enter the assignment title.")
        subject = self.validate_text(subject, "Enter the subject.")
        due_date = self.validate_due_date(due_date)

        assignment = Assignment(
            self.generate_assignment_id(),
            title,
            subject,
            due_date
        )
        self.assignments.append(assignment)
        self.save_assignments()
        return assignment

    # Loop through assignments and match the keyword in title or subject.
    def search_assignments(self, keyword):
        keyword = self.validate_text(
            keyword,
            "Enter a title or subject to search."
        ).lower()

        matches = []
        for assignment in self.assignments:
            if (keyword in assignment.title.lower()
                    or keyword in assignment.subject.lower()):
                matches.append(assignment)
        return matches

    # Find an existing ID and persist the completed status.
    def complete_assignment(self, assignment_id):
        assignment_id = self.validate_text(
            assignment_id,
            "Enter a valid assignment ID."
        ).upper()

        for assignment in self.assignments:
            if assignment.assignment_id.upper() == assignment_id:
                assignment.mark_completed()
                self.save_assignments()
                return assignment

        raise ValueError("Enter a valid assignment ID.")

    # Convert each object to a dictionary and save the list as JSON.
    def save_assignments(self):
        records = []
        for assignment in self.assignments:
            records.append(assignment.to_dict())

        with open(self.file_name, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)

    # Read JSON and recreate the Assignment objects at application startup.
    def load_assignments(self):
        try:
            with open(self.file_name, "r", encoding="utf-8") as file:
                records = json.load(file)
        except FileNotFoundError:
            self.assignments = []
            return
        except json.JSONDecodeError:
            raise ValueError("The saved assignment file contains invalid JSON.") from None

        if not isinstance(records, list):
            raise ValueError("The saved assignment file must contain a list of records.")

        self.assignments = [Assignment.from_dict(record) for record in records]

    # Use a loop and conditions to count each assignment status.
    def get_summary(self):
        total = 0
        pending = 0
        completed = 0

        for assignment in self.assignments:
            total += 1
            if assignment.status == "Pending":
                pending += 1
            elif assignment.status == "Completed":
                completed += 1

        return {
            "total": total,
            "pending": pending,
            "completed": completed
        }


if __name__ == "__main__":
    tracker = StudyTracker()
    print("Student Assignment and Study Tracker")
    print("Saved assignments:", tracker.get_summary())
