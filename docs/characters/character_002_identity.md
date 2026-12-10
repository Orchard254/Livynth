# Character 002 — African male digital human

**Status: provisional identity recipe created; Blender build and visual acceptance NOT RUN.**

## Identity target

Create a distinct, realistic adult African male digital human. The first candidate uses the MPFB African race macro and male gender macro. The exact face, skin appearance, eyes, hair, grooming and wardrobe are visual acceptance decisions, not facts established by the recipe.

For the first rendered candidate, use this provisional art direction:
- Adult male, approximately late 20s to early 30s in appearance.
- Natural medium-to-deep brown skin tone with visible but restrained skin variation.
- Dark brown eyes.
- Short natural coiled hair.
- A short, neat beard may be used as a starting look, but should not be forced if the available asset degrades realism.
- Neutral expression and a simple dark crew-neck top for identity review.

This is one candidate, not a claim that there is a single African appearance or a representative look for African men. Refine the appearance from rendered evidence. Do not generate or imply a specific national, ethnic or tribal identity.

## Recipe

Canonical first-pass recipe: `character/recipes/character_002.json`.

It uses the existing `livynth.identity.recipe.v1` schema:
- `gender: 1.0` — male macro.
- `race.african: 1.0` — MPFB race macro; the other race weights are zero.
- Remaining continuous macros stay at neutral defaults until renders provide a reason to change them.

These are starting controls, not measurements from photographs. The recipe is not image reconstruction and does not encode skin shader, eye colour, hair geometry, beard geometry or detailed facial proportions.

## Required build and review

1. Run the recipe through the existing MPFB headless Blender exporter. Do not change MPFB defaults or the shared Character 001 recipe/assets.
2. Run `python tools/run_identity_ab.py --a character/recipes/demo_a.json --b character/recipes/character_002.json --out output/identity_ab/character_002`. The C002 GLB and audit report will be in that gitignored directory alongside the comparison report.
3. Verify the generated character has a skin, UVs, the expected 163-joint rig and 67 facial targets, with non-empty native neutral geometry and topology fingerprints.
4. Compare against `character/recipes/demo_a.json` only as a technical control. `demo_a` is not Character 001 and must never be labelled as such.
5. Render matching front, three-quarter and profile stills, plus neutral, blink and jaw-open expression previews. Inspect the actual images; do not infer appearance from a successful GLB export.
6. Record separate verdicts for structural compatibility, visible realism, skin/hair/eye quality and expression behavior. Keep any unrun gate explicitly NOT RUN.
7. If the current MPFB recipe system cannot produce the required skin, eye, hair or facial quality, report the limiting subsystem and propose the smallest evidence-backed next step. Do not silently add third-party assets, model weights or dependencies.

## Non-regression boundaries

- Character 001 remains unchanged: its identity definition, reference pack, assets, geometry, branches and pull requests are out of scope.
- Do not modify or merge Character 001 oral/anatomy PRs #30, #31 or #32.
- Do not merge this branch into `main` or another development branch.
- Do not claim photorealism, likeness or animation quality without independent inspection of rendered evidence.

## Acceptance status

| Gate | Status |
|---|---|
| Separate Character 002 recipe | CREATED |
| Recipe schema and parameter tests | PENDING |
| Windows Blender MPFB GLB export | NOT RUN |
| 163-joint / 67-target / UV structural audit | NOT RUN |
| Visible skin, eyes, hair and facial quality | NOT RUN |
| Neutral / blink / jaw-open review | NOT RUN |
| Character 001 non-regression | MUST VERIFY |
