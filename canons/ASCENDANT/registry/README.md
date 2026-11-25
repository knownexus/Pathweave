# Scene, location and body registry

**BRANCH GUARD:** ASCENDANT persistent canon only.

One place to fix where things are. The loader's `SCENE_UNRESOLVED` errors came from the same place being written differently in different fields; the registry gives every place and character one ID and one list of accepted spellings.

| File | What it is | Edit by hand? |
|---|---|---|
| `locations.yaml` | every known place: ID, name, aliases, parent, kind, status, source | **Yes** — correct names, add aliases, add places |
| `characters.yaml` | character IDs, names, aliases and their sheets | **Yes** |
| `bodies.yaml` | where each body of Phill is, with a history of moves | **Yes** (or use `--move`) |
| `LOCATION_LOOKUP.md` | readable table of all locations and where each body is | **No** — generated |
| the **Scene IDs** block in `00_CURRENT_STATE.md` | the machine-readable scene (checkpoint, location ID, focus body, Present IDs, endpoint) | **No** — generated |

## Everyday use
```bash
python3 control/tools/scene_registry.py --where                 # where is every body?
python3 control/tools/scene_registry.py --lookup "Valhal Gate"  # name -> ID (places and characters)
python3 control/tools/scene_registry.py --move BODY-bill LOC-hearth-hall --cp ALT-CP-20261125-074 --note "why"
python3 control/tools/scene_registry.py --write                 # regenerate the Scene IDs block and the lookup
python3 control/tools/scene_registry.py --check                 # validate (CI runs this)
```

## When you change a scene (the checklist)
1. Move the body in `bodies.yaml` (or `--move`), set exactly one body to `focus`, and update its `with:` list.
2. Update that body's roster row in `00_CURRENT_STATE.md` (**Where**, **Mode**, **Last message**) using the registry **name or an alias**.
3. Write the **same place name** in the checkpoint line, Saved endpoint, Location and Exact endpoint.
4. Run `--write`, then `--check`. A mismatch is reported with the field and the ID it resolved to.

## What `--check` enforces
- IDs are unique and well-formed; no alias belongs to two places or characters; parents exist and do not loop; every sheet exists.
- The state's checkpoint line, Saved endpoint, Location and Exact endpoint all resolve to **the scene's location ID**.
- The Present line resolves, name by name, to exactly one character ID each, and matches the block.
- Every roster row matches a body (label, threads, bodies, place, mode, last message); exactly one `focus`; the focus body is in the scene's location; total threads ≤ 491,520.
- `LOCATION_LOOKUP.md` is up to date.

## Statuses
`established` = on page; `design` = adopted design not yet on page; `inferred` = best reading, correct if wrong; `unstated` = the story never says. Fix `inferred` and `unstated` entries as you learn better (several are flagged in `note`).
