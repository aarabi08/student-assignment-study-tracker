# os builds a stable path to the JSON file beside this application.
import os
# Gradio creates the browser-based interface.
import gradio as gr

# Import the tracker class that contains the assignment operations.
from study_tracker import StudyTracker

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "assignments.json")

TABLE_HEADERS = ["Assignment ID", "Assignment Title", "Subject", "Due Date", "Status"]


# Convert Assignment objects into rows that Gradio Dataframe can display.
def get_table_rows(tracker):
    rows = []
    for assignment in tracker.assignments:
        rows.append([
            assignment.assignment_id,
            assignment.title,
            assignment.subject,
            assignment.due_date,
            assignment.status
        ])
    return rows


# Format the total, pending and completed counts for the interface.
def get_summary_text(tracker):
    summary = tracker.get_summary()
    return (
        f"**Total assignments:** {summary['total']}  \n"
        f"**Pending:** {summary['pending']}  \n"
        f"**Completed:** {summary['completed']}"
    )


# Button callback: validate, add, save and refresh the interface.
def add_assignment_ui(title, subject, due_date, tracker):
    try:
        assignment = tracker.add_assignment(title, subject, due_date)
        message = f"Assignment {assignment.assignment_id} added successfully."
        return (
            tracker,
            get_table_rows(tracker),
            get_summary_text(tracker),
            message,
            "",
            "",
            ""
        )
    except ValueError as error:
        return (
            tracker,
            get_table_rows(tracker),
            get_summary_text(tracker),
            f"Error: {error}",
            title,
            subject,
            due_date
        )
    except OSError:
        return (
            tracker,
            get_table_rows(tracker),
            get_summary_text(tracker),
            "Error: The assignment could not be saved. Check the file location and permissions.",
            title,
            subject,
            due_date
        )


# Button callback: show all saved records.
def view_assignments_ui(tracker):
    if tracker.assignments:
        message = "All saved assignments are displayed below."
    else:
        message = "No assignments have been added yet."
    return tracker, get_table_rows(tracker), get_summary_text(tracker), message


# Button callback: show only assignments matching the search keyword.
def search_assignments_ui(keyword, tracker):
    try:
        matches = tracker.search_assignments(keyword)
        rows = []
        for assignment in matches:
            rows.append([
                assignment.assignment_id,
                assignment.title,
                assignment.subject,
                assignment.due_date,
                assignment.status
            ])
        if matches:
            message = f"Found {len(matches)} matching assignment(s)."
        else:
            message = "No matching assignment found."
        return tracker, rows, get_summary_text(tracker), message
    except ValueError as error:
        return tracker, get_table_rows(tracker), get_summary_text(tracker), f"Error: {error}"


# Button callback: mark the selected assignment as completed and save it.
def complete_assignment_ui(assignment_id, tracker):
    try:
        assignment = tracker.complete_assignment(assignment_id)
        message = f"Assignment {assignment.assignment_id} marked as Completed and saved."
        return (
            tracker,
            get_table_rows(tracker),
            get_summary_text(tracker),
            message,
            ""
        )
    except ValueError as error:
        return (
            tracker,
            get_table_rows(tracker),
            get_summary_text(tracker),
            f"Error: {error}",
            assignment_id
        )
    except OSError:
        return (
            tracker,
            get_table_rows(tracker),
            get_summary_text(tracker),
            "Error: The updated assignment could not be saved. Check the file location and permissions.",
            assignment_id
        )


# Load saved records when the application starts. This is the app restart/retrieval step.
initial_tracker = StudyTracker(DATA_FILE)

# Blocks groups the interface components into one Gradio application.
with gr.Blocks(title="Student Assignment and Study Tracker") as demo:
    # gr.State keeps the same StudyTracker object available to button callbacks.
    tracker_state = gr.State(initial_tracker)

    gr.Markdown(
        "# Student Assignment and Study Tracker\n"
        "Organise your assignments, check due dates and track your progress. "
        "Saved records are stored in `assignments.json`."
    )

    with gr.Row():
        with gr.Column():
            gr.Markdown("### Add a new assignment")
            title_input = gr.Textbox(label="Assignment title", placeholder="e.g. Python Project")
            subject_input = gr.Textbox(label="Subject", placeholder="e.g. Introduction to Python")
            due_date_input = gr.Textbox(label="Due date (DD-MM-YYYY)", placeholder="e.g. 03-12-2026")
            add_button = gr.Button("Add assignment", variant="primary")

        with gr.Column():
            gr.Markdown("### Search assignments")
            search_input = gr.Textbox(label="Search keyword", placeholder="Enter a title or subject")
            search_button = gr.Button("Search assignments")
            gr.Markdown("### Mark an assignment as completed")
            assignment_id_input = gr.Textbox(label="Assignment ID", placeholder="e.g. A001")
            complete_button = gr.Button("Mark completed")

    view_button = gr.Button("View assignments")

    status_output = gr.Textbox(label="Status message", interactive=False)
    summary_output = gr.Markdown(get_summary_text(initial_tracker))
    assignments_table = gr.Dataframe(
        headers=TABLE_HEADERS,
        value=get_table_rows(initial_tracker),
        datatype=["str", "str", "str", "str", "str"],
        type="array",
        interactive=False,
        label="Assignments",
        wrap=True
    )

    add_button.click(
        fn=add_assignment_ui,
        inputs=[title_input, subject_input, due_date_input, tracker_state],
        outputs=[tracker_state, assignments_table, summary_output, status_output,
                 title_input, subject_input, due_date_input]
    )

    view_button.click(
        fn=view_assignments_ui,
        inputs=[tracker_state],
        outputs=[tracker_state, assignments_table, summary_output, status_output]
    )

    search_button.click(
        fn=search_assignments_ui,
        inputs=[search_input, tracker_state],
        outputs=[tracker_state, assignments_table, summary_output, status_output]
    )

    complete_button.click(
        fn=complete_assignment_ui,
        inputs=[assignment_id_input, tracker_state],
        outputs=[tracker_state, assignments_table, summary_output, status_output,
                 assignment_id_input]
    )


if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft())
