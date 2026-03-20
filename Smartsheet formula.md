I need you to help me build a Smartsheet formula/workflow, and I need you to be very careful not to hallucinate unsupported Smartsheet syntax.

Context:
- I have a Smartsheet form feeding a sheet.
- The form has a Site dropdown with values like Site1, Site2, Site3.
- Depending on the selected site, different device-check fields appear on the form.
- Right now I have separate checked-columns in the sheet:
  - [Site 1 Checked]
  - [Site 2 Checked]
  - [Site 3 Checked]
- I also have:
  - [Site]
  - [Unchecked]

Goal:
- In the [Unchecked] column, I want a formula that automatically lists whichever devices were NOT selected for that row.
- It must work per row automatically as new form submissions come in.
- For Site1, compare against:
  - Camera1
  - Camera2
  - Camera3
- For Site2, compare against:
  - Site 2 Camera1
  - Site 2 Camera2
  - Site 2 Camera3
- For Site3, compare against:
  - Site 3 Camera1
  - Site 3 Camera2
  - Site 3 Camera3

Important:
- Smartsheet kept returning #UNPARSABLE for several formulas.
- I need you to only use Smartsheet syntax that is actually supported.
- Do not use Excel syntax.
- Do not use unsupported array literals unless you are certain Smartsheet supports them in this exact use case.
- If a single-cell formula is not reliably possible in Smartsheet, say so clearly and give me the best helper-column design instead.

What I want from you:
1. First, explain WHY the previous nested IF/CONTAINS formula may be unparsable in Smartsheet.
2. Then give me the simplest working formula if one exists.
3. If no reliable one-cell formula exists, give me a helper-column solution with exact column names and formulas.
4. Keep the solution practical for auto-filled new rows from a form using a column formula.
5. Also tell me the cleanest way to set up conditional formatting so the checked/devices status cell turns pink when [Unchecked] is not blank, and green when it is blank.

Please return:
- a short diagnosis
- the exact formula(s)
- a helper-column alternative if needed
- step-by-step setup instructions in plain English