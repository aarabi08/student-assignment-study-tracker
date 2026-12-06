# Student Assignment and Study Tracker

**Course:** Introduction to Python Programming (DBTE7556)  
**Programme:** Bachelor of Computer Applications | Year 1  
**Student:** Aarabi K R  
**PNR:** 26030321001

## Project overview
A Gradio application for adding, viewing, searching and completing student assignments. Records are saved in `assignments.json` and loaded when the app starts.

## Files
- `app.py` — Gradio interface and button callbacks.
- `study_tracker.py` — `Assignment` and `StudyTracker` classes.
- `assignments.json` — sample JSON data file.
- `requirements.txt` — Gradio package requirement.
- `tests/test_study_tracker.py` — Phase 2 unit tests.
- `tests/test_phase3.py` — Phase 3 Gradio callback and file-storage tests.
- `evidence/PHASE2_TEST_LOG.txt` and `evidence/PHASE3_TEST_LOG.txt` — test records.
- `Requirements_Sheet.docx` — project requirements.
- `progress_review.md` — project progress record.
- `Phase2_Implementation_and_Tests.ipynb` — Colab / Jupyter notebook showing Phase 2 implementation and tests.
- `Phase3_Colab_Launcher.ipynb` — optional notebook used to launch the Gradio app in Colab.
- `Final_Report_DRAFT.docx` — report draft (insert screenshot and GitHub URL before submission).

## Requirements
- Python 3.10 or newer
- Gradio 6.5.1

## Install and run locally
Open a terminal in this folder and run:
```bash
python -m pip install -r requirements.txt
python app.py
```
Open the local address printed by Gradio, normally `http://127.0.0.1:7860`. Keep `app.py`, `study_tracker.py` and `assignments.json` in the same folder.

## Open a saved record
1. Start the app.
2. Click **View assignments** to display records loaded from `assignments.json`.
3. Add an assignment or mark one Completed; changes are saved automatically.
4. Stop the app, start it again using `python app.py`, and click **View assignments**.
5. Confirm the same assignment ID and status are displayed. The JSON file must stay in the project folder.

## Run automated tests
From the repository root run:
```bash
python -m unittest discover -s tests -v
```

## Google Colab note
Colab runtime storage is temporary. Download the latest `assignments.json` after testing so you retain a copy of the saved records.

## Evidence to add before final upload
- Add the actual application screenshot as `evidence/screenshot.png`.
- Insert the screenshot into Section 4 of the final report.
- Replace the GitHub URL placeholder on the report cover with the repository link.

## AI-use declaration
ChatGPT (OpenAI) assisted with brainstorming, code drafting and explanation, test planning, troubleshooting and report preparation. The student ran the tests and application and checked the observed results, and should be prepared to explain the submitted code during the viva.
