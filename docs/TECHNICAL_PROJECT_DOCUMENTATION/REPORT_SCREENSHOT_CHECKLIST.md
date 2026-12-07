# Technical Project Report Screenshot Checklist
## Offline Hindi-English Neural Machine Translator

> **Application Root:** `D:\YATIN FOLDER`  
> **Standalone Executable:** `dist\HindiEnglishTranslator\HindiEnglishTranslator.exe`  
> **Report Target:** `COMPLETE_TECHNICAL_PROJECT_REPORT.pdf` & `.docx` & `.md`  

---

## Instructions for the Reader & Developer

To maintain strict technical authenticity, the technical documentation contains dedicated, clearly marked screenshot placeholders with descriptive captions.

Follow the step-by-step checklist below to capture real screenshots from your running standalone application (`HindiEnglishTranslator.exe`). Once captured, save the images into `D:\YATIN FOLDER\docs\TECHNICAL_PROJECT_DOCUMENTATION\REPORT_ASSETS\` using the exact filenames below.

---

## Required Screenshot Inventory

### 1. Main Application Interface (Default Initial State)
- **Target Filename:** `Screenshot_1_Main_Window_Default.png`
- **Location in Report:** Chapter 17 (Figure 17.1)
- **How to Capture:**
  1. Open folder: `D:\YATIN FOLDER\dist\HindiEnglishTranslator\`.
  2. Double-click `HindiEnglishTranslator.exe`.
  3. Ensure both text boxes are empty and the direction reads "English -> Hindi".
  4. Press `Alt + PrintScreen` (or `Windows Key + Shift + S`) to capture the active window.
  5. Save as `Screenshot_1_Main_Window_Default.png`.
- **Purpose:** Demonstrates the dual-card Tkinter interface, action buttons, clean typography, and empty history panel.

---

### 2. English to Hindi Translation with Proper Name Handling
- **Target Filename:** `Screenshot_2_English_to_Hindi_Translation.png`
- **Location in Report:** Chapter 17 (Figure 17.2)
- **How to Capture:**
  1. In the "Source Text" input card, type:  
     `My name is Yatin. I love learning Python.`
  2. Click the blue **"Translate"** button.
  3. In ~0.24 seconds, verify that the target box displays:  
     `मेरा नाम यतिन है। मुझे पायथन सीखना बहुत पसंद है।`
  4. Capture the active window.
  5. Save as `Screenshot_2_English_to_Hindi_Translation.png`.
- **Purpose:** Proves personal name transliteration ("Yatin" -> "यतिन"), technical vocabulary preservation ("Python" -> "पायथन"), and rapid CPU inference.

---

### 3. Hindi to English Reverse Translation
- **Target Filename:** `Screenshot_3_Hindi_to_English_Translation.png`
- **Location in Report:** Chapter 17 (Figure 17.3)
- **How to Capture:**
  1. Click the **"Swap Direction"** button.
  2. Notice the top indicator changes to **"Hindi -> English"**.
  3. Type into the Source Text card:  
     `मेरा नाम यतिन है। मैं स्कूल जा रहा हूँ।`
  4. Click **"Translate"**.
  5. Verify the target box outputs:  
     `My name is Yatin. I am going to school.`
  6. Capture the active window.
  7. Save as `Screenshot_3_Hindi_to_English_Translation.png`.
- **Purpose:** Proves full bidirectional translation capability and accurate tense mapping.

---

### 4. Editable Target Output (Human-in-the-Loop Post-Editing)
- **Target Filename:** `Screenshot_4_Editable_Target_Output.png`
- **Location in Report:** Chapter 17 (Figure 17.4)
- **How to Capture:**
  1. Keep the previous translation in the target box:  
     `My name is Yatin. I am going to school.`
  2. Click your mouse cursor directly into the target box.
  3. Edit the text to append:  
     `My name is Yatin. I am going to school with my friends.`
  4. Ensure the blinking text cursor is clearly visible inside the white `#FFFFFF` target area.
  5. Capture the active window.
  6. Save as `Screenshot_4_Editable_Target_Output.png`.
- **Purpose:** Demonstrates that the output text container is not read-only, highlighting the CAT (Computer-Assisted Translation) post-editing workflow.

---

### 5. Save Edit Functionality & History Updating
- **Target Filename:** `Screenshot_5_Save_Edit_Functionality.png`
- **Location in Report:** Chapter 17 (Figure 17.5)
- **How to Capture:**
  1. With the edited text in the target box, click the **"Save Edit"** button.
  2. Notice the status bar confirms the edit and the corresponding entry in the bottom History list updates immediately.
  3. Capture the active window.
  4. Save as `Screenshot_5_Save_Edit_Functionality.png`.
- **Purpose:** Proves SQLite persistence and database `UPDATE` execution.

---

### 6. Translation History Table Panel
- **Target Filename:** `Screenshot_6_Translation_History_View.png`
- **Location in Report:** Chapter 17 (Figure 17.6)
- **How to Capture:**
  1. Perform 3 to 4 varied translations so that multiple rows appear in the bottom history view.
  2. Capture the active window, ensuring the history panel shows columns: Timestamp, Direction, Source Text, and Translated Text.
  3. Save as `Screenshot_6_Translation_History_View.png`.
- **Purpose:** Confirms local SQLite 3 thread-safe persistence and user auditability.

---

### 7. Packaged Standalone Executable Running on Windows Desktop
- **Target Filename:** `Screenshot_7_Packaged_EXE_Running.png`
- **Location in Report:** Chapter 22 (Figure 22.1)
- **How to Capture:**
  1. Position the open `HindiEnglishTranslator` window on the Windows Desktop alongside the File Explorer window showing `dist\HindiEnglishTranslator\`.
  2. Capture the desktop view showing `HindiEnglishTranslator.exe` in the folder alongside the running application window.
  3. Save as `Screenshot_7_Packaged_EXE_Running.png`.
- **Purpose:** Proves standalone executable deployment without an active Python IDE or console.

---

## Summary Checklist Table

| # | Screenshot Description | Target Filename | Status |
| :---: | :--- | :--- | :---: |
| 1 | Main Application Window (Default / Empty) | `Screenshot_1_Main_Window_Default.png` | [ ] Pending Capture |
| 2 | English-to-Hindi Translation with Name | `Screenshot_2_English_to_Hindi_Translation.png` | [ ] Pending Capture |
| 3 | Hindi-to-English Reverse Translation | `Screenshot_3_Hindi_to_English_Translation.png` | [ ] Pending Capture |
| 4 | Editable Target Area (Cursor Editing) | `Screenshot_4_Editable_Target_Output.png` | [ ] Pending Capture |
| 5 | Save Edit Feature Committing to Database | `Screenshot_5_Save_Edit_Functionality.png` | [ ] Pending Capture |
| 6 | Translation History Table View | `Screenshot_6_Translation_History_View.png` | [ ] Pending Capture |
| 7 | Packaged Standalone EXE Running on Desktop | `Screenshot_7_Packaged_EXE_Running.png` | [ ] Pending Capture |
