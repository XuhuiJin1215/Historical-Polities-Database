# Change log (Stage 2 onward)

- `log.csv`: every scripted change to `data/`, one row per change, written by `scripts/edit_ops.py` (schema §2.13). Never edit it by hand.
- `Sxx_<topic>.py`: the script that made a session's changes. Run from the repo root (`py changes\Sxx_<topic>.py`), then `py scripts\validate.py`.

Merge and split rules: `docs/schema.md` §2.14. Session reports: `notes/sessions/` (outside the repository).
