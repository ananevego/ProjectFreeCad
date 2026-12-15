# Project context for Claude Code

## How to work with the user

- The user prefers Russian and concise, practical answers.
- Work in this repository. Inspect the existing implementation and docs before proposing changes; prefer implementing the requested change over giving generic advice.
- Do not ask the supervisor to resend information or files when the repository can be inspected first.
- Run tests/checks when the user asks. The project suite uses `unittest`; see commands below.
- Do not send messages to the supervisor or publish/push changes unless the user explicitly asks.

## Project

This repository develops a one-way KiCad-to-FreePCB2/Schemator conversion workflow. It includes KiCad footprint and symbol readers, FPL/CDS writers, batch and bundle tooling, STL model linking, and a separate STEP-to-STL script. Read `README.md` and the relevant `docs/` pages before changing conversion behavior.

Useful references:

- `README.md` — project scope, capabilities, limitations, and commands.
- `docs/PROJECT_PLAN.md` — project history and next technical stages.
- `docs/SYMBOL_POWER.md` — Power symbols, zero-length pins, and known losses.
- `docs/SYMBOL_BODY.md` — symbol graphics and duplicate-record behavior.
- `docs/SYMBOL_UNITS.md` — multi-unit symbol behavior and limitations.
- `docs/MASS_COMPONENTS.md` and `docs/COMPONENT_BUNDLE.md` — linked symbol/footprint/model workflow.
- `разбор_комментариев_руководителя.md` — notes on broader project/supervisor feedback.

## Conversation handoff: converter feedback

The supervisor tested the symbol converter with KiCad 9.0.9 and discussed trying KiCad 10. Feedback included Power symbols not converting, zero pin `length`, similar but not identical 74x library structures, duplicate-looking op-amp graphics, and some pins that look as if they float. He also asked how linked 3D models are handled.

Work already in the repository:

- Commit `27481d6` adds opt-in export for standalone KiCad global Power symbols. With `--power-symbol-policy visible-terminal-with-loss`, a zero-length Power pin gets a short 0.254 mm native stub while its external connection point stays at the exact KiCad coordinate. The implicit global-net behavior is not transferred; the report records this loss. This does not enable zero-length pins on ordinary components.
- Commit `437aeae` emits an exact repeated graphic record only once within the same source unit and records `SYMBOL_EXACT_DUPLICATE_GRAPHIC_OMITTED` in the report. Original source data remains in the report. Do not automatically deduplicate graphics between different logical units: they can be different sections of one physical component.
- The source-to-CDS batch readback checks each emitted pin's external endpoint against the KiCad source connection point, including declared unit placement. No speculative pin offsets have been added to address visual “floating” pins; first inspect the affected source symbol and output.
- Modern KiCad symbol libraries and legacy `.lib` files are supported within documented parser profiles. Inspect `tests/fixtures/symbols/74xGxx.kicad_sym` and parser limitations before assuming a separate format fix is needed.
- Footprint references can link already prepared STL models. STEP-to-STL conversion is a separate workflow; do not claim that symbol conversion performs mass STEP conversion. Check current bundle/model docs for exact behavior.

Known verification boundary: the latest full test run passed 545 tests using `python3 -m unittest discover -s tests -q`. `pytest` is not installed in the current Python environment. Automated tests and source readback do not prove GUI behavior in KiCad or Schemator; do not claim that GUI verification happened unless it is performed.

## Repository state at handoff

- Repository: `https://github.com/ananevego/ProjectFreeCad`
- Branch: `master`
- Implementation baseline before this handoff note: `437aeae` (`Deduplicate repeated symbol graphics`).
- The tree was clean at that baseline; this handoff file and its README link are follow-up documentation changes.

Start by checking `git status -sb` and the latest commit; the state may have changed since this note was written.
