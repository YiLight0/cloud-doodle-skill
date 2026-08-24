---
name: cloud-doodle
description: Turn a user-supplied cloud photograph into an original cute-animal story doodle by registering the real cloud silhouette, choosing the best-fitting character, and adding coherent medium-thick contours, playful props, and restrained multicolor marks while preserving the photograph. Use for cloud-animal recognition, prompt construction, or direct cloud-photo illustration edits; do not use for replacing the sky or fully repainting the cloud.
---

# Cloud Doodle

Transform a real cloud photograph through visual discovery, not by painting a complete cartoon over it. The cloud remains the character's body and texture; added lines clearly organize the head, back, belly, and key limbs while preserving part of the natural cloud edge.

## Workflow

1. Identify the user's cloud photo as the **edit target**. Treat bundled images as **style-analysis references**, never as edit targets. If the target is a local file not yet visible in context, inspect it with `view_image` first.
2. Read [references/style-analysis.md](references/style-analysis.md) to classify the silhouette and choose line anchors. Read [references/animal-library.md](references/animal-library.md) to broaden the candidate set. Consult [references/reference-catalog.md](references/reference-catalog.md) only when selecting example panels.
3. Read [references/silhouette-registration.md](references/silhouette-registration.md). Mark 6–10 real boundary landmarks before naming an animal: extrema, lobes, concavities, pointed tips, gaps, flat edges, and direction changes. Generate 4–6 plausible original characters and explicitly map at least five landmarks for each viable candidate. Rank them by:
   - exact cloud-boundary correspondence: 55%
   - economical but structurally complete contour: 15%
   - prop/action integration with real landmarks: 5%
   - readable pose and expression: 10%
   - compatibility with the surrounding scene: 10%
   - distinctive species clarity: 10%
4. Choose the highest-scoring character. Diversity is a tie-breaker, not a reason to ignore the cloud: when candidates score within five points, prefer the less repetitive species. If no ordinary animal fits naturally, use a simple original cloud creature. Never force complex anatomy.
5. Read [references/line-system.md](references/line-system.md) and plan a connected partial contour before adding details. Perform a contour-only checkpoint: temporarily omit every prop, color, and floating mark; if the character is not already readable and inseparable from this specific cloud, change the species or registration before continuing.
6. Read [references/story-props-and-color.md](references/story-props-and-color.md) and write one silent story sentence: “the [character] is [action] with [hero prop].” Anchor the prop to a real protrusion, gap, body part, or existing environmental relationship. Consult [references/preferred-patterns.md](references/preferred-patterns.md) only as a tie-breaker when the silhouette genuinely fits.
7. Read [references/embellishments.md](references/embellishments.md) and select one coherent decoration scene that supports the pose, mood, prop, or surroundings. Use enough related accents to create expression and story without covering the cloud.
8. Read [references/edit-prompt.md](references/edit-prompt.md), adapt the master prompt to the chosen character and decoration theme, and edit with the built-in image generation tool. When useful, include only 2–4 visually relevant files from `assets/references/`; label the target and every reference by role in the prompt.
9. Inspect the result. Accept only if the photograph is preserved, the character is understandable, the prop physically belongs to the pose, and decorations remain subordinate to the cloud. For revisions, compare with any user-approved earlier version: preserve its successful boundary mapping and change only the criticized density, prop, or local contour. If one invariant fails, retry once with a targeted correction that repeats all invariants. Do not enter an open-ended retry loop.

## Non-negotiable invariants

- Preserve the original crop, sky, cloud pixels and texture, lighting, color, buildings, wires, perspective, and photographic imperfections.
- Add only doodle strokes, compact props, and restrained color accents. Do not reshape, replace, enlarge, recolor, or repaint the cloud.
- The chosen animal must reuse the cloud's actual outer boundary as its body silhouette. Match at least five real boundary landmarks and reject any concept that could be moved unchanged onto a different white cloud.
- At least 80% of the perceived animal silhouette must come directly from the existing cloud boundary. Added outer-contour strokes must sit on or immediately beside that boundary, or bridge only a short ambiguous gap; never draw a new generic oval, circle, or smooth body shape inside the cloud.
- Do not draw any substantial head, torso, tail, fin, tentacle, or second character in empty blue-sky space. Empty sky may contain only short subordinate action marks whose combined span is smaller than the character's eye-to-eye width.
- Trace only the boundary portions needed for recognition, generally 35–60% of the actual cloud edge, while leaving substantial natural edge untraced. The added line may clarify the edge but must not replace it.
- Use 2–5 connected contour segments plus eyes and 4–8 meaningful structural marks. Avoid facial-only results and floating paws, fins, tails, or tentacles.
- Express species identity with 2–3 distinctive cues such as a beak, flipper, horn, trunk, round ear, curled tail, shell arc, or tentacle. Body contour segments do not count against this cue budget.
- Use one coherent medium-thick black or dark-gray hand-drawn line family. Primary contours and facial lines should have similar visual weight; secondary details may be only slightly thinner.
- Favor cute proportions and expressions: rounded eyes, compact limbs, a short or softened muzzle, and a clear single mood. Keep the character readable at thumbnail size.
- Do not default to cat, dog, or bear when an aquatic animal, bird, reptile, uncommon mammal, or original sky creature fits the silhouette equally well.
- Prefer one main character. Use multiple characters only when the photograph has clearly separated cloud masses.
- Give the character one readable action story only when the contour is already strong. A prop is optional, not mandatory. If used, it must be physically anchored and smaller than 12% of the cloud character.
- Use one coherent decoration scene with a scale-aware budget: 3–6 marks for small/distant clouds, 5–9 for medium clouds, and at most 8–12 for a large close cloud. Count a prop, hat, color block, note, bubble, sparkle, action line, and blush pair as marks; do not add everything at once.
- Decorations must support the character's mood or action, stay away from important cloud texture, and never become more visually prominent than the eyes and face.
- Keep charcoal or dark-gray linework dominant. Normally use 1–3 soft accent colors and 1–3 compact color blocks; colored areas together should remain about 6–8% or less of the cloud character and must preserve visible cloud texture.
- Reject an outline-only result when the cloud offers room for a prop or story interaction. The final image should read as “a cloud character doing something,” not merely “an animal face placed on white.”
- Create an original character. Do not copy named cartoon characters, signatures, watermarks, text, or exact compositions found in the references.
- Do not add captions or lettering unless the user explicitly asks for exact text.

## Reference use

The 17 cropped panels are evidence for line-placement principles, not a character library to imitate. Select examples by structural similarity—horizontal, vertical, compact, protruding, clustered, or partially outlined—rather than by wanting the same animal.

For new montage sheets, use `scripts/crop_reference_grid.py`; this is asset preparation, not part of ordinary image editing.
