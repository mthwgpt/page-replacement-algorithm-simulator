"""Shared constants for the Page Replacement Simulator."""

ALGORITHMS = ["FIFO", "LRU", "Optimal"]
MAX_FRAMES = 10
MAX_REFS = 60

# ---------- About information ----------
APP_NAME = "Page Replacement Algorithm Simulator"
APP_VERSION = "1.0"
APP_COURSE = "Operating Systems - Topic 3 Project"
APP_CREDITS = "Abarquez, Clark John D. - IT-2105, Batangas State University (Alangilan)"  # edit/add team members here

ABOUT_DESCRIPTION = (
    "This program simulates how an operating system's virtual memory manager replaces pages "
    "when all page frames are full. Enter a page-reference string and a number of frames, and "
    "it shows a step-by-step trace of FIFO, LRU and Optimal replacement, marks every reference "
    "as a HIT or a FAULT, and compares the three algorithms."
)

# (name, explanation) pairs shown in the About tab
ABOUT_ALGORITHMS = [
    ("FIFO (First-In, First-Out)",
     "Replaces the page that has been in memory the longest. Simple, but it can evict pages "
     "that are still heavily used (and may suffer Belady's anomaly)."),
    ("LRU (Least Recently Used)",
     "Replaces the page that has not been used for the longest time, assuming recent past "
     "use predicts near-future use. Usually performs close to Optimal."),
    ("Optimal (OPT / MIN)",
     "Replaces the page that will not be used for the longest time in the future. It gives "
     "the fewest possible faults but needs future knowledge, so it is used as a benchmark."),
]

ABOUT_HOW_TO_USE = [
    "Type a reference string (pages separated by spaces or commas), e.g.  7 0 1 2 0 3 0 4.",
    f"Set the number of frames (1 to {MAX_FRAMES}); the string may hold up to {MAX_REFS} pages.",
    "Click Run Simulation (or press Enter) to see all results.",
    "Use Sample / Random to load example input, Clear to reset, and Export to .txt to save a report.",
    "Open the FIFO, LRU and Optimal tabs for the frame-by-frame trace, and Comparison for the summary.",
]

ABOUT_LEGEND = [
    ("Green row", "HIT - the page was already in a frame."),
    ("Red row", "FAULT - the page had to be loaded (and another page replaced if frames were full)."),
    ("Hit % / Fault %", "Hits (or faults) divided by total references x 100."),
]

ABOUT_FILES = [
    ("main.py", "entry point"),
    ("config.py", "constants and About text"),
    ("algorithms.py", "FIFO / LRU / Optimal simulation logic"),
    ("utils.py", "input validation, formatting, text report"),
    ("app.py", "Tkinter user interface"),
]
