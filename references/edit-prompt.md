# 图片编辑主提示词

根据目标图替换方括号内容。候选分析在内部完成，不需要把推理文字写入图片。

```text
Use case: precise-object-edit
Asset type: original cloud-animal doodle over a real photograph

Input roles:
- Image 1 is the edit target: the user's cloud photograph.
- Images 2–[N] are style-analysis references only. Learn their coherent partial contouring, medium-thick unified hand-drawn line weight, use of real cloud texture, and cute visual language. Do not copy their characters, poses, text, signatures, watermarks, or exact compositions.

Primary request:
Study the silhouette, protrusions, gaps, orientation, center of mass, and lighting of the main cloud. Reveal an original cute [CHOSEN CHARACTER] that already seems latent in this cloud. The real cloud itself must remain the character's body, volume, and texture. Add a coherent but restrained medium-thick hand-drawn contour so the head, back, belly, muzzle, and key limbs read as one connected character.

Story sentence:
The [CHOSEN CHARACTER] is [ACTION] with [HERO PROP]. The action must be readable from the pose, gaze, limb placement, and prop without any caption. Anchor the prop to [REAL LANDMARK OR BODY PART]. Use the prop only because its geometry and angle fit the cloud; do not paste a generic object over the cloud.

Silhouette registration plan:
- Before drawing, identify 6–10 real cloud-boundary landmarks. Map at least five of them explicitly: [LANDMARK 1 → BODY PART], [LANDMARK 2 → BODY PART], [LANDMARK 3 → BODY PART], [LANDMARK 4 → BODY PART], [LANDMARK 5 → BODY PART].
- Choose the character only because these existing landmarks already suggest its pose. If the character needs a generic circle, oval, or smooth body drawn inside the white cloud, reject it and choose another character.
- At least 80% of the perceived animal silhouette must be supplied directly by the untouched cloud boundary. Complete a contour-only checkpoint before adding any decoration.

Species identity:
- Communicate [CHOSEN CHARACTER] with 2–3 distinctive species cues: [CUE 1], [CUE 2], and optionally [CUE 3].
- Use the cloud's existing geometry for every other anatomical suggestion. Do not add full anatomy, patterns, scales, feathers, or fur rendering.
- Do not default to a generic cat, dog, or bear design when the selected species has a clearer silhouette match.

Line placement:
- Anchor facial features and body cues to existing cloud edges, protrusions, concavities, or visible light-shadow transitions.
- Place every added outer-contour stroke directly on or immediately beside the real cloud boundary. Follow its irregular bumps and turns instead of replacing them with idealized cartoon curves. Bridge only short ambiguous gaps.
- Trace roughly 35–60% of the actual cloud edge and preserve the remaining edge as natural unmodified cloud. Do not draw a second independent silhouette inside the cloud.
- Use 2–5 connected contour segments, prioritizing the head or forehead, back, belly, muzzle, and key limbs. Every paw, fin, tail, wing, or tentacle must connect logically to the body or a real cloud edge.
- Add rounded, slightly enlarged cute eyes and 4–8 useful structural marks such as a nose, mouth, ear, paw, tail, fin, or short action line. The result must not be a facial-only doodle.
- Draw with one coherent medium-thick black or dark-gray crayon/marker line family, clearly visible at thumbnail size. Use rounded line ends, slight natural wobble, and subtle grain.
- Keep primary contours, facial lines, and major limbs at similar visual weight. Secondary details may be only slightly thinner, approximately 75–85% of the primary line thickness.
- Keep the expression soft, friendly, and readable, with compact simplified limbs and a softened muzzle. Never make the linework look like clean digital vector art.
- Keep charcoal or dark-gray as the dominant line family. Normally add only 1–3 soft accent colors.
- Use 1–3 compact color blocks and keep total colored area about 6–8% or less of the cloud character.

Decoration theme:
- Add [SELECTED DECORATION THEME] because it supports the character's [MOOD / ACTION / SCENE RELATIONSHIP].
- Use a scale-aware decoration budget: 3–6 marks for a small/distant cloud, 5–9 for a medium cloud, and no more than 8–12 for a large close cloud. A hero prop is optional. Prefer one face cluster; add a small action cluster only when necessary.
- Split decorations into a face cluster and an action/negative-space cluster. Keep both subordinate to the cloud character and never cover important cloud texture.
- Keep all decorations visually lighter and smaller than the eyes and face. Do not draw characters or anatomy in empty blue sky; only very short action marks may enter negative space.
- Do not mix unrelated motifs. Music gets notes and rhythm lines; painting gets pigment dots and brush trails; travel gets map dashes and wind lines. Keep every mark inside the same story.

Mood and composition:
The expression is [MOOD]. The gaze and pose follow the cloud's natural direction and work with the existing negative space and environmental elements.

Strict invariants:
Change only by adding hand-drawn contour lines and restrained decorations. Preserve the exact original crop, resolution, sky, cloud pixels and texture, cloud shape, lighting, colors, buildings, wires, perspective, and photographic imperfections. Do not move, enlarge, redraw, smooth, recolor, replace, or repaint any cloud or background element.

Avoid:
white-canvas drawing inside the cloud, generic circle or oval body, smooth invented silhouette detached from the real cloud edge, any head/body/tail/fin/second character drawn in empty blue sky, transferable sticker-like character, fewer than five boundary correspondences, full opaque cartoon overlay, 100% closed perimeter outline, overly thin or faint lines, inconsistent line weight, facial-only sparse doodle, floating anatomy or floating prop, thick clean digital vector lines, dense coloring, photoreal animal, 3D character, complex clothing, oversized accessories, randomly scattered decorative symbols, mixed decoration themes, generic pet substitution, excessive species markings, forced anatomy, extra clouds, altered weather, changed sky color, captions, logos, signatures, watermarks, copied copyrighted characters, or any text not explicitly requested.
```

## 有环境互动时的补充句

只在原图确实存在电线、屋顶、飞鸟或其他可利用元素时添加：

```text
The existing [ENVIRONMENT ELEMENT] may inspire the action, but it must remain pixel-identical and must not be moved, repainted, or turned into a new object.
```

## 一次性纠偏句

若初稿改变了照片，只进行一次针对性重试：

```text
Correction: the previous version changed the photograph. Restore and preserve every original photographic pixel and the exact cloud silhouette. Change only the added doodle strokes; simplify them further and keep all other invariants unchanged.
```
