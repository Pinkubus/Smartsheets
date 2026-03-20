# Smartsheet Native-Only Workaround

**Keep old rows in Sheet 1 by moving them into a collapsed hidden section instead of deleting them**

> **Beginner note:** Smartsheet cannot truly hide individual rows forever with a formula. The usual native-only workaround is to move older rows into a grouped section, then collapse that group so it stays out of the way.

---

## Step 1 — Set up your two main sheets

1. Open Smartsheet and create or identify **Sheet 1** as your main intake sheet.
2. Create or identify **Sheet 2** as your separate destination sheet for rows you still want visible there.
3. Make sure both sheets use the same column names so row data can be copied cleanly.
4. Include at least **Employee Name** and **Request Type** in both sheets.
5. Add any other columns you want preserved, such as device name, date, comments, or status.

---

## Step 2 — Make sure the form submits into Sheet 1

1. Open **Sheet 1**.
2. In the top toolbar, click the **Forms** icon (it looks like a clipboard or form). If you don't see it, click the **+** (plus) button in the toolbar and select **Forms** from the dropdown.
3. Create a new form or edit your existing form.
4. Confirm the form writes all submissions into Sheet 1.
5. Confirm **Request Type** is a dropdown field in the form.
6. Confirm the dropdown includes both **In Use** and **On Hand** as choices.

---

## Step 3 — Add helper columns to Sheet 1

1. In Sheet 1, add three new columns named **Employee Count**, **Move to Sheet 2**, and **Move to Hidden Group**.
2. Set each helper column type to **Text/Number**.
3. Place the helper columns near the right side of the sheet so they do not clutter the main working area.
4. Leave the cells blank for now because formulas will be added in later steps.

---

## Step 4 — Create a hidden rows section inside Sheet 1

1. In Sheet 1, scroll to the bottom or to a place where old rows can be stored.
2. Insert one blank row that will act as the header for the hidden section.
3. In the **Employee Name** column of that row, type something obvious like **Hidden Archive Rows**.
4. Select several rows directly underneath that header row and keep them reserved for moved older records.
5. Use indentation so the rows under **Hidden Archive Rows** are children of that header row (see Step 5).
6. Collapse the parent row by clicking the small expand/collapse arrow next to it.
7. Leave that parent row collapsed during normal use so the older rows stay tucked away.

---

## Step 5 — Create a row group and collapse it

1. Click the row numbers for the rows you want to place under the header row.
2. Click the **Indent** button in the toolbar (the right-pointing arrow), or right-click the selected rows and choose **Indent**.
3. Check that the top header row now shows an expand/collapse arrow to its left.
4. Click the arrow next to the parent row to collapse or expand the group.
5. Keep the group collapsed whenever you want that section to stay mostly hidden from view.

---

## Step 6 — Add the Employee Count formula

1. Click the first data cell under **Employee Count**.
2. Enter the formula below. It counts how many times the current employee name appears across the entire sheet:

```
=COUNTIF([Employee Name]:[Employee Name], [Employee Name]@row)
```

3. To auto-fill for all existing and future rows: **right-click** the cell → select **Convert to Column Formula**. (Smartsheet may also prompt you automatically to apply it to all rows.)
4. Confirm that duplicate employee names now show a count greater than 1.

---

## Step 7 — Add the Move to Sheet 2 formula

1. Click the first data cell under **Move to Sheet 2**.
2. Enter the formula below. It flags the new row when Request Type is "On Hand" and the employee appears more than once:

```
=IF(AND([Request Type]@row = "On Hand", [Employee Count]@row > 1), "Move", "")
```

3. Right-click the cell → **Convert to Column Formula** so future rows evaluate automatically.
4. Confirm that only matching On Hand duplicate rows show the word **Move**.

---

## Step 8 — Add the Move to Hidden Group formula

1. Click the first data cell under **Move to Hidden Group**.
2. Enter the formula below. It flags older In Use rows for the same employee:

```
=IF(AND([Request Type]@row = "In Use", [Employee Count]@row > 1), "Archive", "")
```

3. Right-click the cell → **Convert to Column Formula**.
4. Use this as a flag for manual review because native-only Smartsheet does not reliably move a different matching row automatically.

---

## Step 9 — Create the automation that copies the new On Hand row to Sheet 2

> **Important:** Use **Copy rows** (not Move rows) for this automation. If you use Move rows, the On Hand row is deleted from Sheet 1, which causes Employee Count to drop back to 1 and the Archive flag on the older In Use row will disappear. Using Copy rows keeps both rows in Sheet 1 so the formulas continue to work correctly. You can add a helper column (e.g., **Copied to Sheet 2** = TRUE) and another automation or filter to clean up later.

1. In Sheet 1, click **Automation** in the top menu bar.
2. Click **Create Workflow** (or **Create a workflow from scratch** if prompted with templates).
3. **Trigger:** Set to **When rows are changed**.
4. **Condition 1:** Column **Move to Sheet 2** — is equal to — **Move**.
5. **Condition 2:** Column **Request Type** — is equal to — **On Hand**.
6. **Action:** Select **Copy rows**. Choose **Sheet 2** as the destination sheet.
7. Save the workflow and give it a clear name like **Copy On Hand Rows to Sheet 2**.

---

## Step 10 — Manually move the older row into the hidden group

1. In the left panel, click the **+** button and create a **Report** from Sheet 1.
2. Add a filter: **Move to Hidden Group** is equal to **Archive**.
3. Use this report as your cleanup list for older In Use rows that should be tucked away.
4. When a matching On Hand submission arrives, open the report.
5. Find the older In Use row for that same employee.
6. Go back to Sheet 1, locate that row, and drag it into the hidden grouped section under the **Hidden Archive Rows** parent row.
7. Indent it if needed so it stays inside the collapsed group.
8. Collapse the parent row again after moving the old row into place.

---

## Step 11 — Add an alert so you know cleanup is needed

1. In Sheet 1, click **Automation** in the top menu bar → **Create Workflow**.
2. **Trigger:** Set to **When rows are changed**.
3. **Condition:** Column **Move to Hidden Group** — is equal to — **Archive**.
4. **Action:** Select **Send an alert** (under Notifications). Choose yourself or the person responsible for sheet cleanup as the recipient.
5. Use a clear message such as: **Older In Use row needs to be moved into hidden archive group**.
6. Save the workflow.

---

## Step 12 — Test the full process

1. Submit a form entry with **Request Type** set to **In Use** for one employee.
2. Submit another form entry for that same employee with **Request Type** set to **On Hand**.
3. Confirm the new On Hand row is copied into Sheet 2.
4. Confirm the older In Use row is flagged with **Archive** in the helper column and appears in the cleanup report.
5. Move that older row into the hidden grouped section in Sheet 1.
6. Collapse the hidden group and confirm the sheet now looks clean during normal use.

---

## Step 13 — Optional improvement for duplicate names

1. Add an **Employee ID** column if two people might share the same name.
2. Update the COUNTIF formula to use Employee ID instead of Employee Name:

```
=COUNTIF([Employee ID]:[Employee ID], [Employee ID]@row)
```

3. Update the form so the unique ID is captured with every submission.
4. Test again to make sure matching works based on the unique ID rather than name alone.

---

## Step 14 — Know the limitations of the native-only version

- This native-only method can automatically **copy** the new On Hand row to Sheet 2.
- This native-only method **cannot** automatically find and move a different older row without Bridge or Power Automate.
- The hidden grouped section is the simplest beginner-friendly way to keep old rows out of the way without deleting them.
- Use **Bridge** or **Power Automate** later if you want the older matching row moved automatically too.
