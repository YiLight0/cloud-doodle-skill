---
name: cloud-doodle
description: Turn a user-supplied cloud photograph into an original cute-animal cloud doodle by reading the cloud silhouette, choosing the best-fitting character, and adding only sparse hand-drawn lines while preserving the photograph. Use for cloud-animal recognition, prompt construction, or direct cloud-photo illustration edits; do not use for replacing the sky or fully repainting the cloud.
---

# Cloud Doodle

Transform a real cloud photograph through visual discovery, not by painting a complete cartoon over it. The cloud remains the character's body and texture; added lines only reveal a form already suggested by the silhouette.

## Workflow

1. Identify the user's cloud photo as the **edit target**. Treat bundled images as **style-analysis references**, never as edit targets. If the target is a local file not yet visible in context, inspect it with `view_image` first.
2. Read [references/style-analysis.md](references/style-analysis.md) to classify the silhouette and choose line anchors. Read [references/animal-library.md](references/animal-library.md) to broaden the candidate set. Consult [references/reference-catalog.md](references/reference-catalog.md) only when selecting example panels.
3. Generate 4–6 plausible original characters. Unless the silhouette strongly identifies one family, draw candidates from at least three families and include at least one non-pet animal. Rank them by:
   - silhouette fit: 40%
   - fewest added strokes: 25%
   - readable pose and expression: 15%
   - compatibility with the surrounding scene: 10%
   - distinctive species clarity: 10%
4. Choose the highest-scoring character. Diversity is a tie-breaker, not a reason to ignore the cloud: when candidates score within five points, prefer the less repetitive species. If no ordinary animal fits naturally, use a simple original cloud creature. Never force complex anatomy.
5. Read [references/embellishments.md](references/embellishments.md) and select one decoration theme that supports the pose, mood, or surrounding scene. Prefer a few meaningful accents over many unrelated cute symbols.
6. Read [references/edit-prompt.md](references/edit-prompt.md), adapt the master prompt to the chosen character and decoration theme, and edit with the built-in image generation tool. When useful, include only 2–4 visually relevant files from `assets/references/`; label the target and every reference by role in the prompt.
7. Inspect the result. Accept only if the photograph is preserved, the character is understandable, and decorations remain subordinate to the cloud. If one invariant fails, retry once with a targeted correction that repeats all invariants. Do not enter an open-ended retry loop.

## Non-negotiable invariants

- Preserve the original crop, sky, cloud pixels and texture, lighting, color, buildings, wires, perspective, and photographic imperfections.
- Add only doodle strokes and, when justified, tiny restrained color accents. Do not reshape, replace, enlarge, recolor, or repaint the cloud.
- Let natural cloud edges do most of the contour work. Do not trace the entire cloud perimeter.
- Use the smallest set of semantic marks needed for recognition: usually eyes plus 2–4 anchors such as nose, mouth, ear, paw, tail, fin, or motion line.
- Express species identity with no more than two distinctive cues such as a beak, flipper, horn, trunk, round ear, curled tail, shell arc, or tentacle. Avoid adding complete anatomy merely to prove the species.
- Do not default to cat, dog, or bear when an aquatic animal, bird, reptile, uncommon mammal, or original sky creature fits the silhouette equally well.
- Prefer one main character. Use multiple characters only when the photograph has clearly separated cloud masses.
- Use one coherent decoration theme by default. Choose either one small anchored accessory or 2–5 tiny floating marks; combine both only when the image has generous negative space and the result remains restrained.
- Decorations must support the character's mood or action, stay away from important cloud texture, and never become more visually prominent than the eyes and face.
- Restrict decorative color to at most two soft accent colors. Keep black or dark-gray linework dominant.
- Create an original character. Do not copy named cartoon characters, signatures, watermarks, text, or exact compositions found in the references.
- Do not add captions or lettering unless the user explicitly asks for exact text.

## Reference use

The 17 cropped panels are evidence for line-placement principles, not a character library to imitate. Select examples by structural similarity—horizontal, vertical, compact, protruding, clustered, or partially outlined—rather than by wanting the same animal.

For new montage sheets, use `scripts/crop_reference_grid.py`; this is asset preparation, not part of ordinary image editing.
