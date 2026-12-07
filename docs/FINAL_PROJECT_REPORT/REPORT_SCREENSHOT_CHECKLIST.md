# College Project Report Screenshot Checklist
## Offline Hindi-English Neural Machine Translator

> **Project Root:** `D:\YATIN FOLDER`  
> **Standalone Executable:** `dist\HindiEnglishTranslator\HindiEnglishTranslator.exe`  
> **Target Report Document:** `docs\FINAL_PROJECT_REPORT\COMPLETE_PROJECT_REPORT.docx` / `.pdf` / `.md`  

---

## Instructions for the Student

To maintain academic authenticity, the final project report includes dedicated, clearly marked screenshot placeholders with formal academic captions. 

Follow the step-by-step checklist below to capture real screenshots from your running application. Once captured, save the image files into `D:\YATIN FOLDER\docs\FINAL_PROJECT_REPORT\REPORT_ASSETS\` using the exact filenames listed below.

---

## Screenshot Inventory & Step-by-Step Capture Guide

### Screenshot 1: Main Application Interface (Default State)
- **Target Filename:** `Screenshot_1_Main_Application_Window.png`
- **Location in Report:** Chapter 14 (Figure 14.1)
- **How to Capture:**
  1. Navigate to `D:\YATIN FOLDER\dist\HindiEnglishTranslator\`.
  2. Double-click `HindiEnglishTranslator.exe`.
  3. When the window opens, ensure both text boxes are empty.
  4. Press `Alt + PrintScreen` (or `Windows Key + Shift + S`) to capture the active window.
  5. Save as `Screenshot_1_Main_Application_Window.png`.
- **Examiner Purpose:** Demonstrates clean dual-card layout, top direction indicator ("English -> Hindi"), control buttons, and empty history panel.

---

### Screenshot 2: English to Hindi Translation with Name Handling
- **Target Filename:** `Screenshot_2_English_to_Hindi_Translation.png`
- **Location in Report:** Chapter 14 (Figure 14.2)
- **How to Capture:**
  1. In the "Source Text" box, enter:  
     `My name is Yatin. I love learning Python.`
  2. Click the blue **"Translate"** button.
  3. Wait ~0.25 seconds for the translation to appear in the target box:  
     `मेरा नाम यतिन है। मुझे पायथन सीखना बहुत पसंद है।`
  4. Capture the active window.
  5. Save as `Screenshot_2_English_to_Hindi_Translation.png`.
- **Examiner Purpose:** Proves proper-name transliteration ("Yatin" -> "यतिन"), technical vocabulary preservation ("Python" -> "पायथन"), and rapid CPU inference.

---

### Screenshot 3: Hindi to English Reverse Translation
- **Target Filename:** `Screenshot_3_Hindi_to_English_Translation.png`
- **Location in Report:** Chapter 14 (Figure 14.3)
- **How to Capture:**
  1. Click the **"Swap Direction"** button.
  2. Notice the top indicator changes to **"Hindi -> English"**.
  3. In the Source Text box, enter:  
     `मेरा नाम यतिन है। मैं स्कूल जा रहा हूँ।`
  4. Click **"Translate"**.
  5. Verify the target box outputs:  
     `My name is Yatin. I am going to school.`
  6. Capture the active window.
  7. Save as `Screenshot_3_Hindi_to_English_Translation.png`.
- **Examiner Purpose:** Proves full bidirectional translation capability and accurate tense mapping.

---

### Screenshot 4: Editable Target Translation (Human-in-the-Loop)
- **Target Filename:** `Screenshot_4_Editable_Target_Output.png`
- **Location in Report:** Chapter 14 (Figure 14.4)
- **How to Capture:**
  1. Keep the previous translation in the target box:  
     `My name is Yatin. I am going to school.`
  2. Click your mouse cursor directly into the target box.
  3. Edit the text to add a clause, e.g.:  
     `My name is Yatin. I am going to school with my friends.`
  4. Leave the text cursor visible inside the white editable target area.
  5. Capture the active window.
  6. Save as `Screenshot_4_Editable_Target_Output.png`.
- **Examiner Purpose:** Demonstrates that the output text box is not read-only, highlighting the CAT (Computer-Assisted Translation) post-editing capability.

---

### Screenshot 5: Save Edit Functionality & History Updating
- **Target Filename:** `Screenshot_5_Save_Edit_Functionality.png`
- **Location in Report:** Chapter 14 (Figure 14.5)
- **How to Capture:**
  1. With the edited text in the target box, click the **"Save Edit"** button.
  2. Notice the status bar confirms the edit and the corresponding entry in the bottom History list updates immediately.
  3. Capture the active window.
  4. Save as `Screenshot_5_Save_Edit_Functionality.png`.
- **Examiner Purpose:** Proves SQLite persistence and database `UPDATE` execution.

---

### Screenshot 6: Translation History Table Panel
- **Target Filename:** `Screenshot_6_Translation_History_View.png`
- **Location in Report:** Chapter 14 (Figure 14.6)
- **How to Capture:**
  1. Perform 3 to 4 varied translations so that multiple rows appear in the bottom history view.
  2. Capture the active window, ensuring the history panel shows columns: Timestamp, Direction, Source Text, and Translated Text.
  3. Save as `Screenshot_6_Translation_History_View.png`.
- **Examiner Purpose:** Confirms local SQLite 3 thread-safe persistence and user auditability.

---

### Screenshot 7 (Optional / Bonus): Proof of 100% Offline Operation
- **Target Filename:** `Screenshot_7_Offline_Airplane_Mode_Proof.png`
- **Location in Report:** Appendix B (Figure B.1)
- **How to Capture:**
  1. Click the Windows Network / Wi-Fi icon in the system tray.
  2. Turn on **Airplane Mode** or disconnect Wi-Fi.
  3. Capture the screen showing the active translation window alongside the disconnected network flyout.
  4. Save as `Screenshot_7_Offline_Airplane_Mode_Proof.png`.
- **Examiner Purpose:** Conclusive proof that zero outbound requests or external APIs are used.

---

### Screenshot 8 (Optional / Bonus): Automated Pytest Verification Suite
- **Target Filename:** `Screenshot_8_Pytest_Suite_Passing.png`
- **Location in Report:** Chapter 15 (Figure 15.1)
- **How to Capture:**
  1. Open PowerShell or Command Prompt in `D:\YATIN FOLDER`.
  2. Run: `pytest -v`
  3. When all 52 tests finish with `52 passed in 26.25s`, capture the terminal window.
  4. Save as `Screenshot_8_Pytest_Suite_Passing.png`.
- **Examiner Purpose:** Verifies engineering rigor and software quality assurance.

---

## Summary Checklist Table

| # | Screenshot Description | Target Filename | Status |
| :---: | :--- | :--- | :---: |
| 1 | Main Application Window (Empty / Default) | `Screenshot_1_Main_Application_Window.png` | [ ] Pending Capture |
| 2 | English-to-Hindi Translation with Name | `Screenshot_2_English_to_Hindi_Translation.png` | [ ] Pending Capture |
| 3 | Hindi-to-English Reverse Translation | `Screenshot_3_Hindi_to_English_Translation.png` | [ ] Pending Capture |
| 4 | Editable Target Area (Cursor Editing) | `Screenshot_4_Editable_Target_Output.png` | [ ] Pending Capture |
| 5 | Save Edit Feature Committing to Database | `Screenshot_5_Save_Edit_Functionality.png` | [ ] Pending Capture |
| 6 | Translation History Table View | `Screenshot_6_Translation_History_View.png` | [ ] Pending Capture |
| 7 | Offline / Airplane Mode Proof | `Screenshot_7_Offline_Airplane_Mode_Proof.png` | [ ] Optional |
| 8 | Automated Pytest Suite (52/52 Passed) | `Screenshot_8_Pytest_Suite_Passing.png` | [ ] Optional |
