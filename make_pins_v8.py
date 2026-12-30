"""Pin batch v8 (2026-12-29): Jan 11 - Jan 27. National Puzzle Day (Jan 29), January indoors, new Whodunit books, Valentine's.

Output: dist/pins/v8-*.jpg plus pins_v8.json (title, description, link, board, date) for posting.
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
WH, W2, W3, LP, LP2, NO = ("cover_mysteries_front.png", "cover_wd2_front.png", "cover_wd3_front.png",
                           "cover_wdlp_front.png", "cover_wdlp2_front.png", "cover_nonograms_front.png")
BS, LJ, WI, BW, WM, FS = ("cover_bigsud_front.png", "cover_mem_front.png", "cover_cryptograms_front.png",
                          "cover_bws_front.png", "cover_wm_front.png", "cover_fs_front.png")
MYST, WORD, BIBLE = ("Murder Mystery Logic Puzzles", "Cryptograms and Word Puzzles",
                     "Large Print Bible Word Search and Puzzles")
NAVY, WINE, INK, BROWN = (22, 48, 74), (86, 26, 22), (18, 26, 44), (70, 34, 24)
PLUM, SLATE, FOREST, TEAL = (40, 22, 30), (36, 42, 52), (24, 60, 44), (22, 78, 76)
G = (240, 204, 120)

PINS = [
    ("01-11", "v8-castle-case.jpg", lambda f: puzzle_pin(f, INK, G, "CAN YOU SOLVE IT?", ["The Judge Is Dead", "on the Battlements"],
                                                        "whodunit-book-3-free-sample.pdf", 1, (0.04, 0.03, 0.97, 0.62), W3,
                                                        "Highland castle case • Free to print"),
     "Highland Castle Murder Mystery Logic Puzzle (Free Printable)",
     "Mr. Crombie's scoring card is torn in half and he will never announce the winner. Four suspects, six clues and a logic grid: name the killer and the weapon. A free printable case from Whodunit Logic Puzzles: Book 3.",
     SITE + "highland-castle-murder-mystery-puzzle-printable/", MYST),
    ("01-13", "v8-memory-lane.jpg", lambda f: puzzle_pin(f, TEAL, G, "FREE PRINTABLE • LARGE PRINT", ["Memory Lane", "Word Search"],
                                                        "lemonade-jukeboxes-free-sample.pdf", 2, (0.04, 0.03, 0.96, 0.80), LJ,
                                                        "For seniors and activity groups"),
     "Nostalgic Word Search for Seniors (Large Print, Free Printable)",
     "Bring back good memories with a large print word search about the good old days. Easy to read, free to print, and a nice conversation starter for activity groups. From Lemonade & Jukeboxes.",
     SITE + "nostalgic-word-search-large-print-printable/", WORD),
    ("01-15", "v8-ruth-esther.jpg", lambda f: puzzle_pin(f, PLUM, G, "FREE PRINTABLE • LARGE PRINT", ["Women of the Bible", "Word Search"],
                                                        "tea-with-ruth-free-sample.pdf", 2, (0.04, 0.03, 0.96, 0.80), WM,
                                                        "For Bible study groups • Answers included"),
     "Women of the Bible Word Search for Ladies' Groups (Free Printable)",
     "A quiet activity for a women's Bible study or a cup of tea at home: large print word searches from the stories of women in the Bible, with King James verses and answers. Print two free puzzles.",
     SITE + "women-of-the-bible-word-search-printable/", BIBLE),
    ("01-17", "v8-museum-case.jpg", lambda f: puzzle_pin(f, SLATE, G, "LARGE PRINT LOGIC PUZZLE", ["Who Silenced", "the Curator?"],
                                                        "whodunit-large-print-volume-2-free-sample.pdf", 1, (0.04, 0.02, 0.97, 0.72), LP2,
                                                        "16-point type • Easy case • Free to print"),
     "Large Print Logic Puzzle for Adults: A Museum Mystery (Free)",
     "The curator never finished her last tour. An easy murder mystery logic puzzle in big 16-point type, with four suspects and a large solving grid. Free to print, from Whodunit Logic Puzzles Large Print Volume 2.",
     SITE + "large-print-logic-puzzle-printable-museum-mystery/", MYST),
    ("01-19", "v8-puzzle-day.jpg", lambda f: covers_pin(f, NAVY, G, "JANUARY 29", ["National Puzzle Day", "Is Coming"],
                                                       [WH, BS, WI, LJ], "Free printable puzzles for every kind of mind"),
     "National Puzzle Day (January 29): Free Printable Puzzles for Adults",
     "National Puzzle Day is January 29. Get ready with free printable puzzles for adults: a murder mystery logic puzzle, large print sudoku, cryptograms and a nostalgic word search. No sign-up, just print.",
     SITE, WORD),
    ("01-21", "v8-scramble.jpg", lambda f: puzzle_pin(f, FOREST, G, "FREE PRINTABLE • LARGE PRINT", ["Bible Word", "Scramble"],
                                                     "fitly-spoken-free-sample.pdf", 2, (0.04, 0.03, 0.96, 0.80), FS,
                                                     "King James verses • Answers included"),
     "Bible Word Scramble for Adults and Seniors (Free Printable)",
     "Each verse has one scrambled word: can you put it right? Large print Bible word scrambles from favorite King James verses, with answers. Lovely for Sunday school, small groups or a quiet morning. Free to print.",
     SITE + "bible-word-scramble-printable/", BIBLE),
    ("01-23", "v8-date-night.jpg", lambda f: covers_pin(f, WINE, G, "VALENTINE'S NIGHT IN", ["Solve a Murder", "Together"],
                                                       [WH, W2, W3, NO], "Cozy, never gory • Free cases to print"),
     "At-Home Date Night: Solve a Murder Mystery Together",
     "A Valentine's night in with a twist: pour two drinks, print a free case and race each other to name the killer. Cozy murder mystery logic puzzles for couples who love detective stories.",
     SITE + "murder-mystery-logic-puzzle-printable/", MYST),
    ("01-25", "v8-secret-quote.jpg", lambda f: puzzle_pin(f, BROWN, G, "FREE PRINTABLE • LARGE PRINT", ["Can You Crack", "the Secret Quote?"],
                                                         "witty-cryptograms-free-sample.pdf", 2, (0.04, 0.03, 0.96, 0.80), WI,
                                                         "Cryptograms for adults • Free to print"),
     "Large Print Cryptograms for Adults: Crack the Secret Quote (Free)",
     "Every letter stands for another letter. Work out the code and reveal a witty quote. Large print cryptograms with room to write, free to print for National Puzzle Day or any January evening.",
     SITE + "cryptograms-large-print-printable/", WORD),
    ("01-27", "v8-activity-table.jpg", lambda f: covers_pin(f, TEAL, G, "FOR ACTIVITY DIRECTORS", ["Free Large Print", "Puzzles to Print"],
                                                           [LJ, BS, LP, BW], "Word search • Sudoku • Mysteries • Bible"),
     "Free Large Print Puzzles for Senior Activity Groups",
     "Stock the activity table for free: large print word searches, sudoku, an easy murder mystery and Bible word searches to print and share. Free for personal, classroom and activity-group use.",
     SITE, WORD),
]

records = []
for date, name, make, title, desc, link, board in PINS:
    make(name)
    shutil.copy(OUT / name, STAGE / name)
    assert len(title) <= 100 and len(desc) <= 500, name
    records.append({"date": date, "file": name, "title": title, "desc": desc, "link": link, "board": board})
(HERE / "pins_v8.json").write_text(json.dumps(records, indent=1), encoding="utf-8")
print(len(records), "pins")
