# Unofficial English translation of Gintama: Gintoki vs. Hijikata!? Kabukichou Gintama Dai Soudatsusen!!

An unofficial English fan translation for Nintendo DS, shared for fans and educational use. Build a partially translated copy with your own legally obtained ROM, or help translate and proofread in the browser editor. 

I do not own the original game, Gintama, or their characters, story, artwork, music, text or trademarks. Those rights belong to their respective holders. No affiliation, endorsement or permission is implied. English adaptations are included; see [rights and project limits](RIGHTS.md).

Piracy is illegal, and if you want to play the game, use your own, legally obtained copy.

## Start here

- [I just want to play](#i-just-want-to-play)
- [I want to help translate (no code)](#i-want-to-help-translate)
- [I want to improve the tools](#i-want-to-improve-the-tools)
- [Check progress](#current-progress)


### I just want to play

Use Python 3.13 on Windows and your own legally obtained, unmodified ROM of the supported revision. Python 3.11 is also tested; 3.10 is too old for the current dependencies. No ROM is included or linked here. No Python? Follow the [short installation steps](docs/APPLY_PATCH.md#install-python-on-windows).

For this project, supply only a ROM you are lawfully allowed to use and modify. Owning a cartridge or matching a checksum does not prove that permission or how the file was obtained. The checksum checks compatibility only. If you are unsure, check before proceeding. Keep untouched backups of your original ROM and saves.

Do not request ROMs or unauthorized download links here, upload game files, or share the rebuilt `.nds`. See [rights and project limits](RIGHTS.md) for what the project includes and what its license covers.

1. Choose **Code → Download ZIP** and extract it. Rename the extracted folder to `gintama` and keep it somewhere with a short path, such as `C:/Games/gintama`, before running the commands. Long folder paths can stop Python dependencies from installing on Windows.
2. Open a terminal in the folder with `README.md` and `requirements.txt`. On Windows, type `powershell` in that folder’s File Explorer address bar and press Enter.
3. Copy these commands, replacing the example ROM path with yours:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tools/build_ui.py --rom "C:/Games/Gintama/original.nds" --out local/english.nds
```

Open `local/english.nds` in your emulator. The command applies the bundled English dialogue and graphics on your device and leaves the original unchanged. For another build, choose a new output filename.

GitHub Actions checks the project and builds the website and text exports. It has no game ROM and does not build a playable game.

See [installation](docs/APPLY_PATCH.md) for the supported ROM checksum, existing patch instructions and help with errors.

<details>
<summary>Or, let a local coding assistant set it up for you</summary>

You can give an assistant with local file access this request. A chat-only assistant cannot build the file on your computer.

```text
Set up https://github.com/zthegin/Gintama---Gintoki-vs-Hijikata-game-english-translation in a folder I choose. Ask me for the local path to my own legally obtained, unmodified ROM before building. If I am unsure whether I may use and modify that file, stop and let me check. Do not find or download game files or ask anyone else for a ROM.

Use Python 3.13 and a project-local virtual environment with requirements.txt. Run tools/build_ui.py with my ROM path and a new local/english.nds output. Keep the original and saves unchanged, never upload game or private files, and tell me the output path and which checks passed. Do not launch an emulator unless I ask.
```

The assistant must get the ROM path from you. Grant access to the project folder and that file only. For macOS/Linux, see [installation](docs/APPLY_PATCH.md).

</details>

### I want to help translate

You can suggest a line from your browser. Have your legally obtained ROM and a GitHub account handy.

1. Open the [dialogue editor](https://zthegin.github.io/) and select your own legally obtained ROM. It stays on your computer.
2. Choose a batch and a line, then write the English. Keep the page count shown above the text box; type `\f` for a page break.
3. Click **Suggest on GitHub**, sign in if needed, check the prepared suggestion and submit the issue.

I review the wording and test accepted edits in a local build. If your suggestion is accepted, the credits link back to your issue.

Maintainers can follow [Review and accept a website suggestion](docs/REVIEW_SUGGESTIONS.md) to take an issue through review, credit and publication.

Use [Cutscenes](https://zthegin.github.io/cutscenes.html) for scripts `s01`–`s05`, [Battle](https://zthegin.github.io/battle.html) for any of the 90 battle scripts, or [Images](https://zthegin.github.io/graphics.html) for name labels. Choose a script and load your original ROM to see the source text, review existing English or translate an unfinished entry. These pages also use **Suggest on GitHub**. To send several field lines or image labels together, use the [batch walkthrough](docs/START_HERE.md#submit-a-batch-or-image-label).

Download from `main` to play. Send translation pull requests to `staging`. Two approvals on the current version put a valid translation PR in the reviewed queue; I still check and merge it myself. See the [contribution rules](CONTRIBUTING.md) for details and credits.

### I want to improve the tools

Keep tool changes separate from translation edits. The [testing guide](docs/TESTING.md) covers the checks, including optional local tests with your own legally obtained ROM.

Tool contributors need Git, Node.js 22 and the Python dependencies. Players only need the Python setup above. Run this on Windows:

```powershell
.\.venv\Scripts\python.exe tools/verify.py --out ../verification-run
```

On macOS/Linux, use `.venv/bin/python` in the same command. Choose a new output folder each time. This checks the data, Python and browser code, website, exports and source ZIPs. The tests include randomized patch cases and checks that invalid inputs cannot replace existing files. GitHub runs the same verifier on Windows and Linux; it does not receive your game file.

## Current progress

The table counts records with English text. In-game proofreading is still underway.

| Category | Translated / indexed | Progress |
| --- | ---: | ---: |
| Field dialogue | 22,480 / 22,480 entries | 100.00% |
| Field batches | 114 / 114 complete | 100.00% |
| Battle dialogue | 53,816 / 53,816 editable entries | 100.00% |
| Cutscene dialogue | 4,064 / 4,064 editable entries | 100.00% |
| Graphical variants | 650 | Total not catalogued |
| Native UI text | 125 slots | Total not catalogued |

All 114 numbered field batches are filled. The 22,480 field records include dialogue, short menu labels and a few developer placeholders. See [field coverage](docs/FIELD_BATCHES.md) and the [research notes](docs/FIELD_RESEARCH.md).

All 4,064 supported cutscene records across `s01`–`s05` have English text. Another 48 records are read-only and remain unchanged; the `sub` script has no supported dialogue. Short message slots sometimes require abbreviated wording, so in-game proofreading still matters.

All 53,816 editable battle records across 90 scripts have English text. The [Battle editor](https://zthegin.github.io/battle.html) can still be used to suggest corrections. The full scripts contain 142,242 scanned records; the other 88,426 are outside the editable index and are not included in this completion figure. The translated count includes repeated lines and indexed test records, and in-game proofreading is still needed.

These are percentages of the indexed records, not of the whole game. Some strings may still need indexing, and complete in-game playtesting is pending. The graphics and native UI totals have no complete inventory to compare against.

Found an awkward line or a clipped letter? Use **Suggest on GitHub** in the relevant editor for wording fixes. For display problems, open an issue with the script or entry ID and a short description. Keep ROMs, saves and private file paths out of the report.

## More help

- [Installation and troubleshooting](docs/APPLY_PATCH.md)
- [First contribution walkthrough](docs/START_HERE.md)
- [Review and accept a website suggestion](docs/REVIEW_SUGGESTIONS.md)
- [Translation wording and names](docs/TRANSLATION_GUIDE.md)
- [Fonts and supported characters](docs/FONT.md)
- [Image workflow](docs/IMAGE_WORKFLOW.md)
- [Translators and contribution totals](TRANSLATORS.md)
- [Repository setup and automation](docs/MAINTAINER_SETUP.md)
- [Website source](https://github.com/zthegin/zthegin.github.io)

## Background

Banpresto released this single-player Nintendo DS adventure in Japan on 14 December 2006. Choose Gintoki or Hijikata to follow events in Kabukicho from their different viewpoints. Collectible **Gin Tama** are used in battles: some deliver verbal attacks, while others deal physical damage. Completing the collection is an optional goal. See [Nintendo's original listing](https://www.nintendo.co.jp/ds/software/avgj/index.html).

The game draws on Hideaki Sorachi's *Gintama* manga and anime, with the Yorozuya odd-jobs crew, samurai, aliens and absurd comedy. Read the [game and anime background](docs/ABOUT_THE_GAME.md) for more.

## Piracy and rights-holder requests

I do not support piracy and discourage it. Use only your own legally obtained ROM. Do not share game files or link to unauthorized downloads.

I take rights concerns seriously. If Bandai Namco, Hideaki Sorachi or another rights holder or authorized representative contacts me, I will promptly review the request and verify the sender's authority and the material concerned. For a verified request, I will remove or disable the affected material I control and stop the related work. If the concern covers the project as a whole, this may mean taking it offline. I will follow GitHub's takedown process and applicable legal requirements.

That response covers material I control. Other people's forks, clones and cached copies may remain. Removal does not resolve any earlier rights issue, and fan or educational intent does not establish permission.

## Rights and project limits

I do not own the game or any original Gintama content. Keep ROMs, rebuilt copies, extracted assets, source-script dumps, saves and game captures on your own computer. Do not attach them to issues or pull requests.

[Apache 2.0](LICENSE) covers the project’s code, original documentation and original lettering. It grants no rights to the game or franchise. Third-party terms and contribution details are in [RIGHTS.md](RIGHTS.md).
