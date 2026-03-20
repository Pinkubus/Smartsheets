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
4. When the formula evaluates to **Archive**, the automation in Step 10 will automatically move that row to a separate Archive sheet.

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

## Step 10 — Create the automation that moves the older In Use row to the Archive sheet

> **Important:** Create a separate **Archive** sheet first. Give it the same column names as Sheet 1 so moved rows keep their data intact.

1. In Sheet 1, click **Automation** in the top menu bar.
2. Click **Create Workflow** (or **Create a workflow from scratch** if prompted with templates).
3. **Trigger:** Set to **When rows are changed**.
4. **Condition:** Column **Move to Hidden Group** — is equal to — **Archive**.
5. **Action:** Select **Move rows**. Choose the **Archive** sheet as the destination.
6. Save the workflow and give it a clear name like **Move Older In Use Rows to Archive**.
7. Confirm that when an older In Use row is flagged **Archive**, it disappears from Sheet 1 and appears in the Archive sheet automatically.

---

## Step 11 — (Optional) Add an alert so you know a row was archived

1. In Sheet 1, click **Automation** in the top menu bar → **Create Workflow**.
2. **Trigger:** Set to **When rows are changed**.
3. **Condition:** Column **Move to Hidden Group** — is equal to — **Archive**.
4. **Action:** Select **Send an alert** (under Notifications). Choose yourself or the person responsible as the recipient.
5. Use a clear message such as: **An older In Use row was automatically moved to the Archive sheet**.
6. Save the workflow.

---

## Step 12 — Test the full process

1. Submit a form entry with **Request Type** set to **In Use** for one employee.
2. Submit another form entry for that same employee with **Request Type** set to **On Hand**.
3. Confirm the new On Hand row is copied into Sheet 2.
4. Confirm the older In Use row is flagged with **Archive** and is automatically moved to the Archive sheet.
5. Open the Archive sheet and verify the older row arrived with all its data.
6. Confirm Sheet 1 now only shows the newer On Hand row for that employee.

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
- This native-only method can automatically **move** the older In Use row to the Archive sheet.
- Once the older row is moved out of Sheet 1, the Employee Count for the remaining row drops back to 1. This is expected and means the helper flags reset to blank, ready for the next duplicate.
- If both automations (Copy and Move) need to fire at the same time, Smartsheet processes them in the order they were created. Create the **Copy** workflow (Step 9) before the **Move** workflow (Step 10) so the On Hand row is copied to Sheet 2 first.
- Use **Bridge** or **Power Automate** if you need more complex sequencing or conditional logic beyond what native automations support.
