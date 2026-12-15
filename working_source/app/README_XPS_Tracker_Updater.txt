XPS Tracker Updater v114
========================

Current status (December 15, 2026)
----------------------------------
- Require a valid nonfuture date for every Pipe, Cleaning, Manhole and
  Trouble Ticket row before any spreadsheet update; recheck after review.
- Highlight missing dates and identify affected rows in the blocking message.
- Preserve overnight work orders, existing date inference and OCR safeguards.
- Private customer OCR, Windows Tkinter and Excel COM require field testing.

Current status (November 25, 2026)
----------------------------------
- Reduce unnecessary MH verification using high-confidence literal OCR and
  targeted rereads. Conflicting, fuzzy and partial-only IDs remain reviewable.
- Preserve individual row dates in overnight work orders spanning two
  consecutive calendar dates. Fill missing dates when unambiguous; review
  unresolved midnight boundaries and conflicting dates.
- Date edits may apply to the selected row or explicitly to the whole group.
- Preserve existing future-date, scanned-table, length and new-asset safeguards.
- Linux CI does not verify private customer scans, interactive Windows Tkinter
  or Excel COM writes; these require separate field testing.
Version sections below are release history; later changes supersede earlier ones.

Purpose
-------
Reads scanned Xpert Pipe Services work-order packets, shows every work-order
confirmation popup first, then reviews and writes matched rows to a selected
master tracking workbook. Trouble-ticket pages are extracted into a separate
Trouble Tickets.xlsx beside the selected master.

Supported project layouts
-------------------------
1. Reno master: Pipes and Manholes worksheets. The established v14 pipe-list
   reader is preserved for this layout.
2. Year 15 master: Year15Pipes and Year15Manholes worksheets. Supports:
   - Pipe video, matched by UP_MH and DN_MH
   - Manholes, matched by MH_ID
   - Cleaning, matched by UP_MH and DN_MH

For Year 15 cleaning, Wheel Walk, Date, W/O, Truck, and Operator are written
to the CLEAN section (columns I:M). Video values remain in the VIDEO section.
3. B&C Small Diameter Phase 2 Year 1 master: Pipes and Phase 2 Year 1
   Manholes worksheets. Supports full-prefix UP_MH/DN_MH matching, cleaning
   fields W WALK through OPERATOR (I:M), and PANO fields PANO LGTH through
   OPERATOR (N:R).

Run
---
Double-click setup_and_run.bat. The first run creates a private Python
environment and installs the required packages. Tesseract OCR must also be
installed on the Windows computer.

Workflow and safety
-------------------
1. Select the scanned PDF and master spreadsheet.
2. Click Analyze PDF.
3. Confirm W/O, operator, and truck in the back-to-back popups.
4. Review the extracted rows and statuses.
5. Click Update Master.

Before writing, the program creates a timestamped copy in a Backups folder.
Update logs and the processed-PDF registry are stored in a Logs folder. Pages
that are irrelevant or cannot be associated with a work order are reported.
Existing target data is never replaced without a confirmation prompt.

Trouble Tickets.xlsx is created automatically when needed. Later runs append
new tickets to the existing workbook, skip duplicates, and back up the existing
ticket workbook before saving. Trouble tickets appear in the extracted-row
review table and can be edited by double-clicking before Update Master is used.

Version 27 reliability fix
--------------------------
If Excel temporarily rejects a workbook-reading request while it is starting,
calculating, or loading an add-in, the updater now waits and retries instead of
immediately displaying the technical "Call was rejected by callee" error.

Version 28 performance improvement
----------------------------------
The master worksheets are now transferred from Excel in bulk and indexed in
memory. This replaces tens of thousands of individual cell-reading requests.
The updater also reuses that index when writing, avoiding a second full scan.

Version 29 Year 15 packet fixes
--------------------------------
- Corrected the Year 15 W/O, operator, and truck popup image crops.
- Added a portrait Manhole Number reader for the Year 15 manhole list.
- Made cleaning detection tolerant of OCR punctuation and "Wheel Wal" scans.
- Added color-aware reading for cyan-highlighted UP_MH and DN_MH values.
- Changed the pipe-length difference warning threshold from 3.0 to 4.5 feet.

Version 30 full asset matching
------------------------------
- Preserves complete manhole IDs, including prefix, hyphen, and letter suffix.
- Matches Year 15 pipe video and cleaning with complete UP_MH + DN_MH pairs.
- Number-only OCR is used only when it identifies exactly one full master ID.
- Ambiguous prefixes or suffixes are flagged for review instead of guessed.
- Cleaning keeps every detected table row visible, including unmatched rows.

Version 31 multi-computer setup fix
-----------------------------------
- Detects Tesseract in both Program Files and the current user's LocalAppData.
- Rechecks immediately after winget installs Tesseract, preventing repeat installs.
- Automatically removes and rebuilds a copied or stale .venv that points to
  Python on a different computer or Windows user profile.

Version 32 Phase 2 Year 1 master support
-----------------------------------------
- Recognizes the Pipes and Phase 2 Year 1 Manholes sheet names.
- Maps Sewer_ID, UP_MH, DN_MH, W WALK, and PANO LGTH headers.
- Preserves full-prefixed pipe endpoints and manhole IDs.
- Keeps the Reno and earlier Year 15 project profiles unchanged.

Version 33 dynamic table columns and launcher
---------------------------------------------
- Detects UP_MH, DN_MH, Wheel Walk/video length, and Date columns from each
  scanned table's printed headers instead of assuming one fixed column order.
- Installs Python packages only when the environment is new or needs repair.
- Creates a desktop shortcut named XPS Tracker Updater.
- The shortcut uses the lightweight run_xps_tracker.bat launcher for normal use.

Version 34 faster unhighlighted cleaning lists
------------------------------------------------
- Uses a focused grayscale/threshold OCR path for future unhighlighted cleaning
  tables instead of running multiple color-isolation passes on every cell.
- Retains dynamic header-based columns and full-prefix UP_MH + DN_MH matching.
- Leaves the Reno, pipe-video, and manhole readers unchanged.

Version 35 uppercase master entries
-----------------------------------
- Normalizes all text at the Excel-writing boundary.
- Writes W/O, Truck, and Operator in uppercase for cleaning, pipe video, and
  manhole updates regardless of OCR or manual-entry capitalization.
- Writes newly added length-difference notes in uppercase.

Version 36 strict dynamic asset columns
---------------------------------------
- Tries multiple possible header bands and OCR modes to locate UP_MH, DN_MH,
  Wheel Walk/video length, and Date cells.
- Recognizes common scans such as UP_MA, DN_NH, and Wheel Wal.
- Removes the unsafe fixed-column fallback for pair-based project tables.
- If required headers cannot be resolved, shows COLUMN HEADERS NOT RESOLVED
  and blocks updates from that page instead of creating false asset names.

Version 37 universal work-order OCR and custom icon
---------------------------------------------------
- Uses value-only W/O crops and weighted OCR agreement for every project.
- Reads the supplied 12055 work order without letting a broad 49055 result win.
- Removes Operator, Perator, Erator, and Rator label fragments from names.
- Applies the same work-order rules to Reno, Year 15, and Phase 2 projects.
- Includes a multi-resolution XPS Tracker Updater icon for the desktop shortcut
  and optional EXE build.

Version 38 vertical-grid table detection
----------------------------------------
- Finds the full list table from long vertical grid rules before reading headers.
- Rejects repeated text strokes that do not remain dark through most table rows.
- Uses the detected grid boundaries to crop every header cell separately.
- Handles faint or broken upper horizontal rules without starting in a data row.
- Expands the true header crop upward so UP_MH and DN_MH are not clipped.

Version 39 cleaning length warnings
-----------------------------------
- Compares Wheel Walk with the matched pipe Length from the master.
- Uses the same 4.5-foot review threshold as pipe-video length checks.
- Shows LENGTH DIFF (WHEEL WALK) in a red review row.
- Recalculates the warning after manual Wheel Walk edits.
- Highlights the Wheel Walk master cell red and appends an uppercase Notes
  warning when the selected project master contains a Notes column.

Version 40 popup wording
------------------------
- Changes the confirmation popup label from Master operator to Operator.

Version 41 universal layout, confidence, cache, and validation
--------------------------------------------------------------
- Shows a layout confirmation screen before asset-row processing for every
  unique pipe or cleaning table format in the selected PDF.
- Allows correction of UP_MH, DN_MH, activity value, and activity date columns.
- Saves confirmed mappings by table-layout fingerprint and preselects them when
  the same format appears in a future PDF on that computer.
- Scores sampled endpoint-column pairs against valid pairs in the selected
  master when header OCR is incomplete.
- Tests grid/master evidence on an initially unclassified page after a work
  order so a damaged table title does not automatically cause the page to be ignored.
- Runs fast OCR first and escalates only unmatched, missing, or implausible cells.
- Caches rendered PDF pages plus Tesseract results by exact PDF fingerprint,
  crop pixels, and OCR settings under the current user's LocalAppData folder.
- Reuses cached page images and OCR on later runs of the same unchanged PDF.
- Validates printed row totals when present, duplicates, master-match rate,
  detected grid size, zero-row pages, and unexpected table structures.
- Reports page-level validation warnings without silently treating them as success.

Version 42 learned truck and operator values
--------------------------------------------
- Uses Truck and Operator values already present in the selected master as
  gentle OCR hints for every supported project type.
- Remembers the full operator names and truck codes confirmed in successful
  updates on that computer, even when a future project starts with a blank master.
- Uses frequency only to break close OCR matches; unrelated handwriting is never
  replaced merely because a name or truck was used often.
- Saves learned values only after Excel confirms that the master was saved.

Version 43 live analysis summary
--------------------------------
- Adds each completed asset row to the summary as soon as it is extracted.
- Keeps the newest row visible and shows a running count during PDF processing.
- Refreshes rows after packet-wide duplicate validation so late warnings remain accurate.

Version 44 true row-by-row summary updates
------------------------------------------
- Moves live summary updates inside each project's row-extraction loop.
- Reno, Year 15, and Phase 2 now publish pipe, cleaning, and manhole rows as
  soon as each row finishes OCR and master matching.
- Fixes long single-page Reno lists appearing all at once only after analysis.

Version 45 readable status and warning summaries
------------------------------------------------
- Places status and warning details on a dedicated full-width line below the buttons.
- Automatically wraps long messages as the program window is resized.
- Allows the complete analysis summary, validation counts, and OCR cache details
  to remain visible instead of being clipped at the right edge.

Version 46 forced live screen painting
--------------------------------------
- Processes a complete Windows/Tkinter event cycle after every summary-row insertion.
- Prevents native screen painting from remaining queued while the next OCR row runs.
- Keeps row-by-row updates visibly incremental across all supported projects.

Version 47 Consor printed-count validation
------------------------------------------
- Reads Consor pipe counts beside "Number of surveys in this."
- Reads Consor manhole counts beside "Report Survey Count."
- Skips printed-count validation for cleaning reports because those reports do
  not provide a count for this purpose.
- Accepts the count on either side of its label because rotated-page OCR can
  reverse their text order.
- Rejects digits embedded in comma-formatted or decimal lengths, preventing
  7,106.2 feet from being misreported as a printed count of 7.

Version 48 project-aware count validation
-----------------------------------------
- Runs printed-count validation only for Consor/Reno pipe and manhole reports.
- Skips printed-count validation for all Brown and Caldwell Year 15 and Phase 2
  pipe, cleaning, and manhole reports because those formats do not provide an
  applicable total count.
- Continues match-rate, duplicate, grid, zero-row, and length validation on
  Brown and Caldwell reports.

Version 49 simplified user-facing summary
-----------------------------------------
- Removes OCR cache hit/miss counters from the visible analysis summary.
- Keeps persistent OCR and rendered-page caching fully enabled in the background.
- Leaves the summary focused on update rows, work orders, ignored pages, and
  warnings that may require user action.

Version 50 branded interface refresh
------------------------------------
- Replaces Tkinter's feather with the included XPS Tracker Updater icon on the
  main window, taskbar entry, confirmation dialogs, and edit window.
- Adds a branded header, cleaner source-file panel, clearer primary actions,
  improved spacing, modern colors, and a dedicated status panel.
- Improves table headers, row height, selection colors, and visual grouping
  while keeping the existing Analyze, review, and Update Master workflow.

Version 51 streamlined controls and cancellation
------------------------------------------------
- Removes the large XPS Tracker Updater title and subtitle banner from the top.
- Opens the same row editor when an extracted row is double-clicked or selected
  and Edit Selected is clicked.
- Adds Cancel Current Process during analysis and checks for cancellation between
  pages and individual row OCR attempts across every supported project type.
- Clears partial rows after cancellation so incomplete results cannot be updated.
- Clears the Extracted rows section immediately when a different PDF is selected.

Version 52 animated analysis control
------------------------------------
- Animates the Analyze button through "Analyzing" dot frames while OCR is active.
- Keeps the button at a fixed width so surrounding controls do not move.
- Disables repeated Analyze clicks during processing and restores the normal
  button text after success, cancellation, or an input error.

Version 53 scanline analysis animation
--------------------------------------
- Keeps the "1. Analyze PDF" text fixed and stationary throughout processing.
- Replaces the changing dot text with a cyan scanline moving horizontally back
  and forth across the blue Analyze button.
- Uses time-based motion so the scanline resumes at the correct position after
  a long OCR operation temporarily delays screen refreshes.

Version 54 scanline startup fix
-------------------------------
- Fixes the custom Analyze button overwriting Tkinter's reserved `_w` widget
  command attribute, which caused `invalid command name "145"` at startup.
- Uses non-reserved width and height fields while preserving the same scanline effect.

Version 55 Analyze-button progress fill
---------------------------------------
- Replaces the moving scanline with a gradual left-to-right button fill.
- Advances the fill at real processing checkpoints, so a pause reflects difficult
  OCR work instead of making a decorative animation appear laggy.
- Keeps the button label fixed and resets the fill when processing ends or is cancelled.

Version 56 visible application version
--------------------------------------
- Shows "XPS Tracker Updater v56" in the Windows title bar.
- Defines the application name and version separately so future builds can update
  the displayed version from one consistent location.

Version 59 native-DPI icons
---------------------------
- Declares per-monitor DPI awareness before Tkinter creates the window.
- Supplies every native ICO layer to Tkinter instead of letting iconbitmap
  choose and stretch a single layer.

Version 58 taskbar icon clarity
-------------------------------
- Uses a separate, clean hard-edged X icon for the title bar and taskbar.
- Keeps the full detailed XPS artwork for the desktop shortcut.
- Avoids shrinking glow, text, and fine artwork into Windows' tiny UI icon sizes.

Version 57 small-icon clarity
-----------------------------
- Rebuilds the ICO with native 16, 20, 24, 32, 40, 48, 64, 128, and 256 pixel layers.
- Uses a tightly framed XPS "X" mark for small title-bar and taskbar layers instead
  of shrinking the detailed full desktop artwork into unreadable pixels.
- Keeps the full supplied artwork for the larger desktop and shortcut layers.
- Uses a versioned Windows application identity so a stale taskbar icon is not reused.

Version 60 trouble-ticket tracking
----------------------------------
- Extracts every labeled field from Consor trouble-ticket pages instead of
  treating those pages as ignored.
- Shows trouble tickets live in the review table and supports double-click editing.
- Creates Trouble Tickets.xlsx beside the selected master, or appends to the
  existing workbook while preserving prior rows.
- Stores ticket date, reporter, pipe ID, location, service type, manholes,
  dimensions, description, confirmed work-order context, and source PDF/page.
- Uses a hidden stable ticket key to prevent duplicate rows on repeated runs.
- Creates a timestamped backup before changing an existing Trouble Tickets.xlsx.

Version 61 trouble-ticket history grouping
------------------------------------------
- Identifies duplicates by the actual scanned ticket page instead of pipe/manhole
  number or issue wording.
- Keeps new issues and follow-up tickets even when they concern the same asset or
  repeat much of a previous description.
- Inserts each new same-asset ticket immediately below that asset's existing
  ticket history instead of placing it at the unrelated end of the workbook.
- Migrates v60 duplicate keys when an existing Trouble Tickets.xlsx is first used.

Version 62 trouble-ticket tracker layout
----------------------------------------
- Uses one Operator field for both the ticket reporter and operator value.
- Renames Pipe ID to Pipe/MH ID and places the primary tracking fields first.
- Adds manual Status and Resolution / Follow-up Notes columns.
- Gives Status an Excel dropdown with Open, In Progress, Resolved, and
  No Action Needed; new tickets default to Open.
- Keeps Area / Major Intersection as the full location header.
- Changes the Trouble Tickets.xlsx header bar from blue to green.
- Automatically migrates v60/v61 ticket workbooks to the new layout while
  preserving all rows, source details, and hidden duplicate keys.

Version 63 split-pipe surveys
-----------------------------
- Allows the same pipe to appear on multiple video rows within one work order.
- Adds the surveyed lengths from all parts before comparing against the master.
- Writes one combined pipe update to the master instead of discarding later parts.
- Shows MSA DETECTED and the number of combined parts in the review feedback.
- Keeps missing part lengths visible for review rather than accepting a partial total.
- Does not change duplicate handling for cleaning rows, manholes, or separate work orders.

Version 64 new suffixed assets
------------------------------
- Recognizes a new manhole only when its ID is an existing master manhole ID plus
  exactly one trailing letter, such as DE-1234A when DE-1234 already exists.
- Recognizes a new pipe when either or both printed endpoints are new suffixed
  manholes, such as DE-1234A -> DE-1235 or DE-1234A -> DE-1235B.
- Preserves the complete printed IDs and shows NEW MANHOLE or NEW PIPE in feedback.
- Requests approval before adding each detected new asset to the master.
- Approved assets are inserted directly below their base manhole or pipe row,
  receive the current survey data, and are highlighted green across the row.
- Declined assets remain skipped and are labeled NOT APPROVED in feedback.
- Never substitutes or overwrites the nearest existing master asset.
- Keeps ordinary OCR correction and unmatched/ambiguous handling for IDs that do
  not follow the trailing-letter rule.

Version 65 automatic update foundation
--------------------------------------
- Checks a configured HTTPS release manifest before normal startup.
- Offers Update Now or Later only when a newer version is available.
- Downloads the release ZIP and verifies its SHA-256 checksum before installation.
- Verifies the version and required program files inside the downloaded package.
- Installs only after the current program has closed, then restarts automatically.
- Preserves the Python environment and all Local AppData settings, OCR caches,
  history, and layout profiles.
- Creates a program-file backup and restores it automatically if installation fails.
- Continues opening the installed version if the internet or update server is down.
- Does not update during PDF analysis or while an Excel workbook is being saved.
- Uses the official public release feed at:
  https://github.com/painguin11/xps-tracker-updater-releases

Version 68 R2 IDs and cleaning lengths
- IDs with digit-bearing prefixes retain their original structure (for example, R2-280 no longer becomes R-2280).
- Questionable Wheel Walk values are re-read with several border-free crops.
- OCR consensus selects the printed value; the master length is used only to break equal OCR votes.
- New crop pixels prevent stale border-touching OCR results from controlling corrected rows.

Version 69 R2 endpoint OCR recovery
-----------------------------------
- Re-reads unresolved R2 endpoint cells with a border-free, R2-focused OCR pass.
- Recovers scan artifacts such as 32-427, 2-417, and R2-414 followed by a grid-rule character.
- Accepts a recovered ID only when the complete endpoint already exists in the selected master and the full upstream/downstream pair matches one master pipe.
- Preserves joined one-letter suffixes such as R2-414A and R2-414S as possible new assets instead of reducing them to the base ID.
- Verified 8-17-2026(1).pdf as R2-427 -> R2-414 and R2-417 -> R2-427.

Version 67 work-order preview
- The confirmation popup now displays a wider, dedicated Work Order crop.
- The complete handwritten work-order number remains visible even when OCR uses a tighter crop.
- Work-order OCR and all extraction behavior are unchanged.
- Fallback table layouts no longer display a false blank Column 1.
- The final Cleaning Date column now appears as the tenth mapping option.

Version 66 tall cleaning-table headers
--------------------------------------
- Recognizes cleaning pages when Wheel, Walk, Cleaning, and Date are separated
  by OCR reading order inside a tall wrapped header.
- Allows one taller leading table-header band while retaining the stricter
  data-row limits everywhere else.
- Keeps ordinary-height cleaning, pipe, and manhole layouts unchanged.


Version 70 layout confidence, DPI, and cleaning headers
------------------------------------------------------
- Skips the PDF table-layout confirmation popup when native detection is 100%
  confident and all four required column roles are present.
- Makes the main UI DPI-aware so buttons, summary rows, and summary columns keep
  readable proportions on computers using different Windows display scaling.
- Allows Asset / Nodes and Status to use extra window width while retaining the
  horizontal scrollbar on smaller displays.
- Preserves confidently recognized partial table-header roles instead of
  discarding them when one role is missing.
- For B&C cleaning tables, recognizes the final Date column plus an immediately
  preceding Length-labelled column as Cleaning Date and Wheel Walk when OCR
  splits the narrow printed headers.


Version 71 length-total validation
----------------------------------
- Reads the printed PDF activity total independently from the individual row
  lengths and reconciles it against the lengths shown in the live summary.
- A mismatch is a blocking validation failure: affected rows are dark red and
  Update Master remains blocked until the totals reconcile.
- If the printed total itself was OCRed incorrectly, the user can enter the
  total they visually verify from the PDF; this changes only the expected PDF
  total and never changes an individual row length.
- Editing an extracted length automatically recalculates its work-order/activity
  total validation.
- Cleaning-length OCR now escalates to the border-free focused reread when the
  first OCR result is blank or contains only impossible values, closing cases
  such as a printed 114 being read initially as 6114/36114.


Version 72 compact-table detection
----------------------------------
- Keeps the existing strict Year 15 / Phase 2 grid detector unchanged for normal
  pages.
- If the strict detector fails, isolates the largest connected table region and
  validates row/column rules relative to the table itself instead of the full
  scanned page.
- Handles smaller B&C pair tables such as the 8/26/2026 packet while still using
  detected grid boundaries and header roles rather than fixed column numbers.


Version 73 total/date reliability
---------------------------------
- Reads numeric totals inside the final detected grid row as well as totals below the grid.
- Removes table rules before total OCR so border-touching digits are not clipped.
- Rejects implausible lone-digit totals on multi-row tables instead of trusting them.
- Uses repeated B&C table-date evidence to correct weak OCR while preserving clearly read full dates.


Version 74 row filtering and date validation
--------------------------------------------
- A detected in-grid printed total is validation evidence only and is excluded
  from live-summary/master rows before row parsing.
- Header/footer OCR noise is rejected structurally before repeated-date repair can
  make it look like a valid data row.
- When the dominant table date agrees with the confirmed work-order date, an
  outlier row date requires three independent full-date OCR reads to remain
  different; weak outliers are corrected to the verified table date.


Version 75 cleaning OCR refresh
--------------------------------
- OCR cache namespace is advanced to v3 so older cached Tesseract strings do not
  survive OCR/parser changes on previously analyzed PDFs. Existing cache files
  are left untouched and are simply no longer reused by v75.
- Suspicious cleaning lengths now add a grid-rule-removed OCR pass to the existing
  border-free consensus, improving cases such as 275 -> 75 and 224 -> 274.
- Date tokenization repairs a digit split between printed date separators (for
  example 8/1 1/2026 -> 8/11/2026) before candidate voting.


Version 76 total-driven OCR and layout confirmation fixes
---------------------------------------------------------
- A complete 100% table layout, including a previously saved/confirmed layout, is accepted automatically without reopening the layout confirmation dialog.
- Cleaning rows retain their OCR-observed length candidates for a second-pass reconciliation against the printed PDF total.
- When a printed total or user-verified total does not match the summary, questionable cleaning cells are re-read with stronger border-free OCR and only OCR-observed candidate combinations may be selected.
- If the user corrects the PDF total in the verification dialog, the stronger OCR/reconciliation pass is run again using that verified total before manual row edits are required.
- Total-driven reconciliation never invents a length from the master spreadsheet.


Version 77 simple-first cleaning length OCR
-------------------------------------------
- Cleaning lengths now start with one conservative OCR read per cell.
- Stronger border-free and transformed OCR runs only when the work-order total does not reconcile.
- Total-driven correction requires repeated OCR support, changes at most three rows automatically, and fails closed on ambiguous alternatives.
- Weak one-off OCR garbage cannot be selected just because it makes the arithmetic match.
- Manual row edits remain authoritative and OCR cache advances to v4.


Version 78 cleaning OCR rollback
--------------------------------
- Reverts the v77 simple-first cleaning-length OCR strategy after it caused broad regressions on the 8/11 packet.
- Restores the proven v76 printed-value consensus and grid-rule-removal path for cleaning lengths.
- Keeps fail-closed total validation and manual review behavior.
- Uses OCR cache v5 so incorrect v77 cached reads are never reused.


Version 78 cleaning OCR recovery
--------------------------------
- Removes the v77 simple-first cleaning-length OCR strategy.
- Removes v76 automatic total-driven row reselection, which could change good OCR values just to force the arithmetic to match.
- Restores the v75 printed-value consensus and grid-rule-removal path that specifically handles border-touching digits such as 275 and 224.
- Keeps the saved-layout auto-accept improvement so confirmed table layouts do not prompt again unnecessarily.
- Total validation remains fail-closed: a mismatch blocks the master update but does not silently rewrite row lengths.
- Uses OCR cache v5 so incorrect v76/v77 cached reads are never reused.


Version 79 compact-layout performance fix
-----------------------------------------
- Compact B&C tables first detect uninterrupted vertical grid rules before any gap-joining repair.
- Repeated printed text strokes can no longer be promoted into dozens of fake table columns on clean scans.
- The older gap-joining grid repair remains available only when the clean raw-grid pass cannot resolve a plausible rule set.
- Master-assisted endpoint scoring refuses implausible layouts above 20 columns instead of launching hundreds of OCR calls.
- No cleaning-length OCR, total validation, matching, or master-write behavior is changed.


Version 80 OCR and total-review fixes
-------------------------------------
- Printed total OCR now trusts stable full-cell reads before destructive grid-removal or crop fallbacks.
- A suspicious aligned-column cleaning value is verified with conservative per-cell OCR before it remains a length-difference warning.
- Implausible far-future table years are rejected, and B&C work-order dates are preferred as the year anchor.
- Total-length failures are displayed once per work-order/activity group with a red outline instead of turning every row dark red.
- Individual rows whose measured length differs from the master remain highlighted red.
- OCR cache advances to v6 so stale total/length/date reads are not reused.


Version 80 conservative B&C cleaning OCR and review
----------------------------------------------------
- Reads the aligned Wheel Walk column with the least-destructive OCR path first.
- Runs targeted conservative rereads only after the work-order printed total fails.
- Uses the master only to identify suspicious rows; the master never supplies replacement OCR values.
- Preserves right-edge digits that touch table rules and uses a fresh v6 OCR cache.
- Reads printed totals from the clean full cell first, then uses gridless fallback only when needed.
- Rejects implausible OCR years and uses the confirmed work-order date as a safe packet anchor.
- Shows a total mismatch once at the work-order group level while individual large length differences remain highlighted.
- Writes MSA to the master Notes cell when a split pipe is detected and combined.

Version 81 structural header-row filtering and work-order outline
-----------------------------------------------------------------
- Carries the actual detected table-header band into pair-row parsing and excludes it before asset OCR/matching, preventing a header from becoming a false row even if OCR accidentally resolves it to a real master pair.
- Keeps printed total-row exclusion unchanged.
- Draws failed-total validation borders in Treeview-local coordinates so the top row is included correctly.
- Extends the visual total-validation border across the entire work-order group while leaving the arithmetic validation activity-specific.



Version 82 OCR reliability and master-derived asset formats
------------------------------------------------------------
- Skips the table-column confirmation popup when native layout confidence is above 80% and all required roles are present.
- Reads pipe/video lengths from the untouched full cell first with independent OCR agreement before using the established fallback pipeline.
- Scrutinizes one-letter new-asset suffixes with independent endpoint crops so OCR artifacts such as EC-1817A do not incorrectly create a new pipe.
- Filters unresolved cleaning/header noise before date inheritance so header text cannot become a fake data row or corrupt printed-total validation.
- Infers asset syntax automatically from the selected master for Pipe, Manhole, and Cleaning instead of project-name configuration. A single trailing letter remains a valid possible new-asset suffix even when the master has no suffixed examples.


Version 83 exact PDF numbers and length recovery
------------------------------------------------
- Preserves every PDF-derived numeric value without display, vote, or total rounding.
- Rejects individual Pipe/Cleaning lengths above 1700 feet or with more than two decimal places instead of truncating or rounding them.
- On a printed-total mismatch, rechecks rows far from the master first and then independently cross-checks every activity length if needed.
- Keeps the selected master as a reread priority only; it never supplies or manufactures a PDF value.


Version 84 production total-recovery fixes
-------------------------------------------
- Passes the printed table total into the same validation object used by the real application flow.
- Reads printed totals from higher-resolution independent views when the original total crop is unreliable.
- Preserves each physical PDF cell in split/MSA pipe records so rereading cannot replace a combined survey with only one part.
- Reconsiders every row during the second mismatch-recovery stage while retaining fail-closed manual review when OCR evidence remains unresolved.


Version 85 mandatory rows and field previews
---------------------------------------------
- Keeps every confirmed physical grid row between the detected header and total in the Live Summary, even when endpoint or date OCR needs review.
- Keeps duplicate-looking Cleaning rows in total arithmetic while protecting the master from duplicate writes.
- Improves independent OCR recovery for decimal points and subtle grid-line digit errors without manufacturing values from the printed total.
- Shows PDF image previews beside editable Activity Value, Date, W/O, Truck, and Operator fields.
- Shows "Preview unavailable — check PDF page X." when a field crop cannot be produced.


Version 86 endpoint OCR and editable assets
-------------------------------------------
- Adds a whole-column endpoint OCR pass so grid strokes no longer erase valid EC-, DN-, or R2- prefixes from otherwise readable rows.
- Allows Pipe/Cleaning upstream and downstream nodes to be edited directly in Edit Selected, with a PDF preview beside each field.
- Allows Manhole asset IDs to be edited directly in Edit Selected, with a PDF preview beside the field.
- Re-matches manually corrected asset/node IDs against the selected master immediately and updates the row review state.
- Preserves v85 physical-row retention, exact total reconciliation, split/MSA handling, and exact PDF-number safeguards.

Version 90 review workflow improvements
---------------------------------------
- Shows PDF ID image previews directly in the Add to Master / Ignore decision popup for unresolved assets.
- Pipe and Cleaning review shows upstream and downstream ID crops side-by-side; Manhole review shows the manhole ID crop.
- Preserves the current Live Summary vertical position and selected/focused row when Edit Selected rebuilds the summary.
- Preserves all v89 printed-pair identity, new-asset, continuation, total-validation, and OCR safeguards.


Version 91 review, endpoint, and work-order OCR improvements
-------------------------------------------------------------
- Shows PDF ID image previews in the existing Yes / No approval popup for suffixed NEW PIPE and NEW MANHOLE assets.
- Recovers a damaged Pipe/Cleaning endpoint only when numeric bodies were OCR-observed from both PDF cells and identify exactly one directional pipe in the master.
- Keeps legitimate non-master printed pairs unresolved for Add to Master / Ignore review instead of force-matching them.
- Reads the five-digit Work Order number as machine-typed pink/magenta text by isolating its color before OCR, removing green form rules and black labels from the primary OCR input.
- Keeps the established editable W/O confirmation popup and grayscale OCR only as a fallback for unusually faded/desaturated scans.


Version 92 four- or five-digit Work Order correction
------------------------------------------------------
- Extends the v91 pink/magenta Work Order color-isolation path to accept both 4-digit and 5-digit machine-typed Work Order numbers.
- Keeps the same color-first OCR design, editable confirmation popup, and grayscale fallback for faded/desaturated scans.
- Preserves all v91 new-asset preview, conservative endpoint recovery, continuation, total-validation, and matching safeguards.


Version 93 low-confidence W/O and new-asset notes
--------------------------------------------------
- Leaves the Work Order confirmation field blank when pink/magenta W/O ink is present but too faded, incomplete, or inconsistent for a trustworthy 4- or 5-digit read.
- Requires strong agreement across the isolated-color OCR passes plus the expected visible digit structure before auto-filling a Work Order number.
- Does not let the grayscale fallback override a low-confidence pink/magenta read; grayscale is reserved for scans where the color signal is genuinely absent/desaturated.
- Writes NEW PIPE in the master Notes column for every approved new pipe row, including Add to Master rows.
- Writes NEW MANHOLE in the master Notes column for every approved new manhole row, including Add to Master rows.
- Preserves the v92 4/5-digit Work Order support and all prior matching, continuation, new-asset, total-validation, and review safeguards.


Version 94 padded endpoint-cell recovery
----------------------------------------
- Adds a fallback for Brown & Caldwell pair tables where whole-column OCR skips an otherwise clean endpoint row.
- Builds a clean synthetic endpoint column by cropping each physical endpoint cell, adding white padding, and stacking the cells before digit-only OCR.
- Runs the stacked-cell pass only after normal endpoint matching has already failed, avoiding extra OCR work on rows that are already readable.
- Uses only numeric bodies actually observed from each PDF endpoint cell; the master is never allowed to supply a missing endpoint number.
- Resolves a damaged row only when both observed endpoint numbers identify exactly one existing directional master pipe.
- Keeps valid non-master pairs such as DN-777 -> DN-1762 and DN-1698 -> DN-1697 unresolved for Add/Ignore review instead of force-matching them.
- Preserves all v93 and earlier Work Order, new-asset, continuation, total-validation, R2, split-pipe, and review safeguards.
XPS Tracker Updater v95
- Recover faint/dashed compact-table row rules so the 8-28 page-2 style B&C table can be processed instead of skipped.
- Prefer exact endpoint numeric-body matches over tolerated leading-junk matches, fixing DN-1911 -> DN-1912 while preserving ambiguity safeguards.
- Preserve v94 stacked endpoint recovery, v93 Work Order confidence behavior and NEW PIPE/NEW MANHOLE notes, plus all existing continuation, matching, total, review, and safety behavior.
XPS Tracker Updater v96
- Harden Phase 2 Pipe/Cleaning OCR reconciliation so alternate reads can correct real PDF values without manufacturing measurements or worsening already-correct lengths.
- Preserve digit-bearing R2 IDs and printed upstream/downstream direction; opposite-direction master pairs remain unresolved instead of being force-matched.
- Route compact tables with usable geometry but incomplete automatic role mapping into the existing Layout Review instead of skipping or crashing.
- Preserve faint/interrupted compact-row recovery plus the post-v95 MSA review, NEW PIPE suffix-priority, and padded complete endpoint-ID safeguards.
- Verified against the 8-20, 8-21, 8-25, and 8-27 Phase 2 packet matrix and the full active regression suite.
XPS Tracker Updater v97
- Make Upstream ID, Downstream ID, and Length editable for both physical rows in MSA review.
- Save corrected rows without combining them when edited IDs no longer identify the same directed pipe.
- Protect manual MSA length corrections from later OCR retries.
- Fix the 8-26 Pipe split where printed 82.87 could degrade to 2.87.
- Refresh the persistent OCR cache generation so stale v96 OCR observations are not reused.
- Preserve all v96 OCR reconciliation, R2 direction, compact-layout, suffix, padded-endpoint, faint-row, and review safeguards.

XPS Tracker Updater v98
- Fix Cleaning Wheel Walk cells whose leading digit is clipped by one OCR view, including the 8-26 rows that printed 34 ft and 54 ft but could fall to 7 ft during total reconciliation.
- Require the complete replacement value to be independently observed by both the stacked-column and row-cell OCR paths; the master may only break ties between actual PDF observations.
- Preserve v97 editable MSA fields and all prior OCR, matching, row, total, and review safeguards.

XPS Tracker Updater v99
- Recognize very short Brown & Caldwell Pipe and Cleaning tables when the real table spans most of the page width but contains only a few rows.
- Keep the short-table relaxation narrow and preserve the existing grid, header-role, layout-review, total, matching, and OCR safeguards.
- Protect very short and one-row Manhole reports through the existing positioned-token Manhole parser without imposing a minimum table height or row count.
- Preserve v98 Cleaning clipped-digit recovery and all prior OCR, matching, continuation, MSA, new-asset, and review behavior.

XPS Tracker Updater v100
- Recover image-only Brown & Caldwell compact Pipe/Cleaning tables whose interior vertical grid rules scan unusually faint.
- Use the lighter vertical-grid retry only after normal detection fails and require strong long-rule height/width evidence.
- Preserve existing row, header-role, layout-review, total, OCR, matching, MSA, new-asset, continuation, and review safeguards.

XPS Tracker Updater v101
- Read Consor and Brown & Caldwell Trouble Tickets from detected labeled ruled cells instead of relying on one fixed page-relative layout.
- Preserve complete numeric, prefixed/suffixed, and pipe-pair IDs, wrapped descriptions, ticket dates, field previews, and explicit review flags for uncertain OCR.
- Tolerate the small bounded ruled-cell overlap caused by perspective/skew in scans such as the supplied 8-26-2026 packet while keeping unrecognized layouts fail-closed for review.
- Preserve Trouble Tickets.xlsx history, duplicate-page identity, workbook migration, Work Order/Truck inheritance, and all existing Pipe/Cleaning/Manhole safeguards.

Version 102 selective work-order review controls
-----------------------------------------------
- Adds Discard Work Order(s) during review, including multi-selection.
- Update Master can ignore complete problem work orders and continue with only
  the clean work orders, while preserving the existing review flow as an option.
- Discarded/ignored work orders are removed from pending extracted rows, Trouble
  Tickets, total/count validation blockers, and unprocessed-page blockers.
- Enlarges the Manhole expected-count Description of Work preview for easier
  reading of small handwriting.
- Core OCR/table parsing behavior remains unchanged from v101.

Version 103 Manhole OCR count recovery
--------------------------------------
- Compares positioned-token Manhole results with physical ruled-row parsing so
  partially read B&C reports can recover rows missed by whole-page token OCR.
- If the user-confirmed expected Manhole count does not match the first pass,
  automatically rereads every Manhole page in that work order using slower
  alternate row, crop, padding, and OCR segmentation passes.
- Count-driven recovery accepts only IDs actually observed in the PDF and still
  subject to the existing strict matching/new-suffix safeguards.
- The expected count never fabricates IDs, deletes first-pass rows, or chooses an
  arbitrary subset merely to force the count to match; unsafe over-recovery stays
  in review.
- Preserves the full v102 work-order review controls and all earlier OCR, matching,
  continuation, MSA, Trouble Ticket, total, and master-write safeguards.

Version 104 reordered Manhole table support
------------------------------------------
- Reads the printed Manhole table header to locate Manhole Number and Date cells
  instead of assuming Manhole Number is always first and Date is always last.
- Supports the B&C layout Date | Manhole Number | Street | Drainage Area while
  preserving the established v103 Manhole Number-first layout as a safe fallback.
- Extends Manhole ruled-row detection far enough down the page to retain long
  tables whose final row appears below the old 72-percent scan limit.
- Uses the same detected Manhole/Date cells during expected-count retry.
- Preserves strict asset-ID matching, expected-count safeguards, and all v103 and
  earlier OCR, review, continuation, MSA, Trouble Ticket, total, and master-write
  behavior.

Version 105 confirmed NEW MANHOLE suffix preservation
-----------------------------------------------------
- When a B&C Manhole cell yields both an existing base ID and a one-letter
  suffixed ID, the suffix is retained only if it survives independent physical
  cell rereads using the established multi-crop confirmation safeguard.
- A confirmed suffix remains NEW MANHOLE instead of being collapsed to the base
  asset, including during user-confirmed expected-count retry.
- On equal row counts, ruled-row OCR wins over whole-page token OCR when it
  contains an independently confirmed new suffix.
- Generic unmatched IDs and unconfirmed suffixes remain conservative review cases.
- Preserves all v104 and earlier OCR, review, continuation, MSA, Trouble Ticket,
  total, and master-write behavior.

Version 106 physical-row review and single-row removal
------------------------------------------------------
- Once table geometry establishes a Pipe, Cleaning, or Manhole data row, failed
  ID OCR or failed master matching cannot silently delete it from Live Summary.
- Unmatched rows remain review-only with PDF previews and can be corrected with
  Edit Selected, which immediately rechecks matching.
- Rotated Pipe tables get a structured-header retry when the fast OCR pass misses
  Length Surveyed / Upstream MH / Downstream MH, preventing false Cleaning
  classification from an orientation-sensitive first pass.
- Remove Selected Row lets the reviewer explicitly remove one false extra
  extracted Pipe, Cleaning, or Manhole row after analysis without discarding the
  rest of the work order.
- Single-row removal requires confirmation, preserves all other rows and Trouble
  Tickets, and recalculates Manhole expected counts, Pipe/Cleaning total checks,
  and duplicate/MSA review state. It does not auto-merge or delete another row.
- Preserves the v105 NEW MANHOLE suffix safeguards and all earlier OCR, review,
  continuation, MSA, Trouble Ticket, total, and master-write behavior.

Version 107 ruled-header OCR fallback
---------------------------------------
- The normal fast page classifier remains unchanged for clear/high-confidence pages.
- Only ambiguous B&C table pages pay for the existing 2.5x structured-header retry.
- If the normal high-resolution header OCR is still inconclusive, a second OCR-only
  copy suppresses long horizontal/vertical table rules before rereading the header.
- The original rendered page is never line-stripped for row/column geometry.
- Damaged header text may identify Pipe only when Surveyed appears with endpoint
  evidence and normal table context; endpoint/master matching remains strict.
- Preserves all v106 row-retention, review, MSA, continuation, Trouble Ticket,
  total-validation, and master-write safeguards.

Version 108 compact-table contextual OCR hardening
---------------------------------------------------
- Compact Brown & Caldwell Pipe tables may use a contextual whole-table numeric
  read when narrow ruled Length Surveyed cells are damaged by grid lines.
- Contextual Pipe values are trusted only when independent PSM 6 and PSM 11 reads
  agree on the same physical row; isolated-cell OCR remains the fallback.
- Comma-like decimal marks are normalized only inside otherwise valid numeric
  tokens, and contextual values remain PDF observations rather than values
  inferred from the master or printed total.
- Manhole header detection tolerates bounded scan damage around the Date label,
  including a leading grid-attached glyph such as IpDate.
- Existing Manhole IDs require corroborating PDF evidence before one damaged
  crop may override another complete existing ID, while disagreements remain
  fail-closed for review.
- Preserves all v107 matching, row-retention, MSA, continuation, Trouble Ticket,
  total-validation, new-asset, and master-write safeguards.
