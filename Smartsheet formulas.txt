============================
SINGLE-CELL FORMULA FOR [Unchecked]
============================

=IF([Site]@row = "Site1", SUBSTITUTE(IF(NOT(CONTAINS("Camera1", [Site 1 Checked]@row)), ", Camera1", "") + IF(NOT(CONTAINS("Camera2", [Site 1 Checked]@row)), ", Camera2", "") + IF(NOT(CONTAINS("Camera3", [Site 1 Checked]@row)), ", Camera3", ""), ", ", "", 1), IF([Site]@row = "Site2", SUBSTITUTE(IF(NOT(CONTAINS("Site 2 Camera1", [Site 2 Checked]@row)), ", Site 2 Camera1", "") + IF(NOT(CONTAINS("Site 2 Camera2", [Site 2 Checked]@row)), ", Site 2 Camera2", "") + IF(NOT(CONTAINS("Site 2 Camera3", [Site 2 Checked]@row)), ", Site 2 Camera3", ""), ", ", "", 1), IF([Site]@row = "Site3", SUBSTITUTE(IF(NOT(CONTAINS("Site 3 Camera1", [Site 3 Checked]@row)), ", Site 3 Camera1", "") + IF(NOT(CONTAINS("Site 3 Camera2", [Site 3 Checked]@row)), ", Site 3 Camera2", "") + IF(NOT(CONTAINS("Site 3 Camera3", [Site 3 Checked]@row)), ", Site 3 Camera3", ""), ", ", "", 1), "")))


============================
HELPER-COLUMN ALTERNATIVE
============================

--- [S1 Missing] column formula ---

=IF([Site]@row = "Site1", SUBSTITUTE(IF(NOT(CONTAINS("Camera1", [Site 1 Checked]@row)), ", Camera1", "") + IF(NOT(CONTAINS("Camera2", [Site 1 Checked]@row)), ", Camera2", "") + IF(NOT(CONTAINS("Camera3", [Site 1 Checked]@row)), ", Camera3", ""), ", ", "", 1), "")


--- [S2 Missing] column formula ---

=IF([Site]@row = "Site2", SUBSTITUTE(IF(NOT(CONTAINS("Site 2 Camera1", [Site 2 Checked]@row)), ", Site 2 Camera1", "") + IF(NOT(CONTAINS("Site 2 Camera2", [Site 2 Checked]@row)), ", Site 2 Camera2", "") + IF(NOT(CONTAINS("Site 2 Camera3", [Site 2 Checked]@row)), ", Site 2 Camera3", ""), ", ", "", 1), "")


--- [S3 Missing] column formula ---

=IF([Site]@row = "Site3", SUBSTITUTE(IF(NOT(CONTAINS("Site 3 Camera1", [Site 3 Checked]@row)), ", Site 3 Camera1", "") + IF(NOT(CONTAINS("Site 3 Camera2", [Site 3 Checked]@row)), ", Site 3 Camera2", "") + IF(NOT(CONTAINS("Site 3 Camera3", [Site 3 Checked]@row)), ", Site 3 Camera3", ""), ", ", "", 1), "")


--- [Unchecked] column formula (using helpers) ---

=IF([Site]@row = "Site1", [S1 Missing]@row, IF([Site]@row = "Site2", [S2 Missing]@row, IF([Site]@row = "Site3", [S3 Missing]@row, "")))
