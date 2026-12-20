"""Pin batch v7 (2026-12-20): Dec 22 - Jan 9, after-Christmas and New Year, winter indoors, Bible and mystery.

Output: dist/pins/v7-*.jpg plus pins_v7.json (title, description, link, board, date) for posting.
Run after build_site.py, which wipes dist/.
"""
import json
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_pins_v2 import OUT, covers_pin, puzzle_pin  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
STAGE = pathlib.Path(r"C:\Users\hadoo\Downloads\10k-websites-skill\_kdp-upload-staging\pins")
SITE = "https://parlorpuzzlepress.netlify.app/"
WH, W2, LP, NO = "cover_mysteries_front.png", "cover_wd2_front.png", "cover_wdlp_front.png", "cover_nonograms_front.png"
WS, BS, LJ, RR, WI = ("cover_win_front.png", "cover_bigsud_front.png", "cover_mem_front.png", "cover_gar_front.png",
                      "cover_cryptograms_front.png")
BW, BC, PS, WM, HY, FS = ("cover_bws_front.png", "cover_bc_front.png", "cover_ps_front.png", "cover_wm_front.png",
                          "cover_hy_front.png", "cover_fs_front.png")
GIFT, MYST, WORD, BIBLE = ("Christmas Gifts for Puzzle Lovers", "Murder Mystery Logic Puzzles",
                           "Cryptograms and Word Puzzles", "Large Print Bible Word Search and Puzzles")
NAVY, WINE, INK, BROWN = (22, 48, 74), (86, 26, 22), (18, 26, 44), (70, 34, 24)
PLUM, SLATE, FOREST = (40, 22, 30), (36, 42, 52), (24, 60, 44)
G = (240, 204, 120)

PINS = [
    ("12-22", "v7-lp-mystery.jpg", lambda f: puzzle_pin(f, PLUM, G, "FREE PRINTABLE • LARGE PRINT", ["A Murder Mystery", "in Big, Clear Print"],
                                                       "whodunit-large-print-free-sample.pdf", 1, (0.04, 0.03, 0.96, 0.70), LP,
                                                       "16-point type • Easy case • Grid included"),
     "Large Print Murder Mystery Puzzle for Seniors (Free Printable Case)",
     "A cozy murder mystery logic puzzle set in big 16-point type, so the clues are easy to read. Four suspects, a logic grid and one right answer. Print the free easy case from Whodunit Logic Puzzles Large Print.",
     SITE + "large-print-murder-mystery-puzzle-printable/", MYST),
    ("12-24", "v7-quiet-week.jpg", lambda f: covers_pin(f, SLATE, G, "THE QUIET WEEK", ["Puzzles for the Week", "After Christmas"],
                                                       [WS, BS, LJ], "Large print • Free pages to print"),
     "Large Print Puzzles for the Quiet Week After Christmas",
     "The relatives have gone home and the house is quiet: settle in with large print winter sudoku, a big book of easy sudoku or a nostalgic word search. Print free sample pages from each.",
     SITE, WORD),
    ("12-26", "v7-psalms-new-year.jpg", lambda f: puzzle_pin(f, FOREST, G, "FREE PRINTABLE • LARGE PRINT", ["Start the New Year", "in the Psalms"],
                                                            "morning-psalms-free-sample.pdf", 2, (0.04, 0.03, 0.96, 0.80), PS,
                                                            "Big bold letters • Answers included"),
     "Psalms Word Search to Start the New Year (Large Print, Free Printable)",
     "Begin the new year with a quiet moment in the Psalms: large print word searches built from favorite Psalms, with bold letters and answers at the back. Print two free puzzles from Morning Psalms.",
     SITE + "psalms-word-search-large-print-printable/", BIBLE),
    ("12-28", "v7-mystery-shelf.jpg", lambda f: covers_pin(f, INK, G, "FOR MYSTERY FANS", ["Cozy Mysteries", "You Solve Yourself"],
                                                          [WH, W2, LP, NO], "Never gory • Free sample cases"),
     "Cozy Murder Mystery Puzzle Books for Adults",
     "Love a cozy mystery? Solve one yourself: Whodunit Logic Puzzles Books 1 and 2, a large print edition and picture-logic murder mysteries. Suspects, clues and full solutions. Print a free case from each.",
     SITE, MYST),
    ("12-30", "v7-brain-resolution.jpg", lambda f: covers_pin(f, NAVY, G, "A NEW YEAR'S RESOLUTION", ["A Puzzle a Day", "in the New Year"],
                                                             [BS, WI, LJ, WH], "Easy to hard • Free samples"),
     "A Puzzle a Day: An Easy New Year's Resolution for Seniors",
     "Make a new year's resolution you will actually enjoy: one puzzle a day. Large print sudoku, clever quote cryptograms, a nostalgic word search and cozy mystery puzzles. Free printable samples of each.",
     SITE, WORD),
    ("01-01", "v7-hymns-sunday.jpg", lambda f: puzzle_pin(f, BROWN, G, "FREE PRINTABLE • LARGE PRINT", ["Old Hymns", "Word Search"],
                                                         "how-sweet-the-sound-free-sample.pdf", 2, (0.04, 0.03, 0.96, 0.80), HY,
                                                         "Amazing Grace • Rock of Ages • Answers"),
     "Old Hymns Word Search for Seniors (Large Print, Free Printable)",
     "Large print word searches from beloved old hymns like Amazing Grace and Rock of Ages, each opening with the first line of the hymn. A peaceful activity for a Sunday afternoon. Print two free puzzles.",
     SITE + "hymns-word-search-large-print-printable/", BIBLE),
    ("01-03", "v7-winter-sudoku.jpg", lambda f: puzzle_pin(f, NAVY, G, "FREE PRINTABLE • LARGE PRINT", ["Winter Sudoku for", "Snowed-In Days"],
                                                          "woodstove-sudoku-free-sample.pdf", 2, (0.05, 0.03, 0.95, 0.76), WS,
                                                          "One puzzle per page • Answers included"),
     "Large Print Winter Sudoku for Snowed-In Days (Free Printable)",
     "Snowed in? Print large print winter sudoku with big, clear digits and thick box lines, one puzzle per page, with answers. A calm way to pass a cold January afternoon. From Woodstove Sudoku.",
     SITE + "winter-sudoku-large-print-printable/", WORD),
    ("01-05", "v7-bible-shelf.jpg", lambda f: covers_pin(f, (34, 54, 70), G, "FOR BIBLE STUDY GROUPS", ["Large Print", "Bible Puzzles"],
                                                        [BW, PS, WM, HY, BC, FS], "Word search • Cryptograms • Scrambles"),
     "Large Print Bible Puzzle Books for Seniors and Study Groups",
     "Six large print Bible puzzle books: Bible story word search, Psalms, women of the Bible, old hymns, verse cryptograms and verse word scrambles. Print free sample pages for your group or yourself.",
     SITE + "bible-word-search-large-print-printable/", BIBLE),
    ("01-07", "v7-book2-case.jpg", lambda f: puzzle_pin(f, INK, G, "CAN YOU SOLVE IT?", ["Who Did It,", "and With What?"],
                                                       "whodunit-book-2-free-sample.pdf", 1, (0.04, 0.03, 0.96, 0.62), W2,
                                                       "Free printable case • Logic grid included"),
     "Murder Mystery Logic Puzzle for Adults (Free Printable Case)",
     "A body at the film studio, four suspects and a handful of clues. Fill in the logic grid and name the killer and the weapon. A brand-new cozy case from Whodunit Logic Puzzles: Book 2, free to print.",
     SITE + "murder-mystery-logic-puzzles-book-2-printable/", MYST),
    ("01-09", "v7-seed-catalog.jpg", lambda f: puzzle_pin(f, FOREST, (244, 196, 200), "DREAMING OF SPRING", ["Garden Word Search", "for Winter Days"],
                                                         "robins-roses-free-sample.pdf", 2, (0.04, 0.03, 0.96, 0.80), RR,
                                                         "Large print • Answers included"),
     "Garden Word Search for Gardeners Dreaming of Spring (Free Printable)",
     "Seed catalogs on the table and snow outside? Large print word searches about spring bulbs, roses and songbirds at the feeder, with answers. Print two free puzzles from Robins & Roses.",
     SITE + "garden-word-search-large-print-printable/", WORD),
]

records = []
for date, name, make, title, desc, link, board in PINS:
    make(name)
    shutil.copy(OUT / name, STAGE / name)
    assert len(title) <= 100 and len(desc) <= 500, name
    records.append({"date": date, "file": name, "title": title, "desc": desc, "link": link, "board": board})
(HERE / "pins_v7.json").write_text(json.dumps(records, indent=1), encoding="utf-8")
print(len(records), "pins")
