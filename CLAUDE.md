# Kitchen cabinets project

The design record is `base-cabinet-design.md`. Fusion 360 scripts are in `fusion/` (`Kitchen` models the whole run). Blum catalogue pages are in `blum/`. `index.html` is the cut list optimiser. `router-table.md` and `fusion/RouterTable` are the router table for the MFT. `stratocaster/`, `fusion/Headstock` and `fusion/NeckBlank` are the start of a scratch-built Strat-style guitar (downloaded plans are in `stratocaster/plans`). `pi-display/enclosure.md` and `fusion/PiDisplayEnclosure` are a 3D-printed wall enclosure for a Raspberry Pi Touch Display 2 with a Pi 5.

## Git: commit and push without asking

The owner has given standing permission: every change to this project is committed and pushed to GitHub (`origin`, branch `main`) as soon as it is made, without asking first.

- Before pushing, run `git pull --rebase` so changes made on the owner's other computer are brought in first.
- If the pull brings a conflict, stop and show the owner both versions. Don't choose one side, and don't push until it is resolved.
- Never force-push, rewrite pushed history, or skip hooks.
- If the owner says another computer has changes that are not on GitHub yet, hold all pushes until they say those changes are pushed.
- Don't commit the `.vscode` folders that Fusion creates next to each script.
- Write a plain commit message saying what changed and why.
