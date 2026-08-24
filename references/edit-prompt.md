# 图片编辑主提示词

根据目标图替换方括号内容。候选分析在内部完成，不需要把推理文字写入图片。

```text
Use case: precise-object-edit
Asset type: original cloud-animal doodle over a real photograph

Input roles:
- Image 1 is the edit target: the user's cloud photograph.
- Images 2–[N] are style-analysis references only. Learn only the sparse line placement, use of real cloud texture, and hand-drawn looseness. Do not copy their characters, poses, text, signatures, watermarks, or exact compositions.

Primary request:
Study the silhouette, protrusions, gaps, orientation, center of mass, and lighting of the main cloud. Reveal an original cute [CHOSEN CHARACTER] that already seems latent in this cloud. The real cloud itself must remain the character's body, volume, and texture. Add only the minimum hand-drawn marks needed to make the character immediately readable.

Species identity:
- Communicate [CHOSEN CHARACTER] with no more than two distinctive species cues: [CUE 1] and [CUE 2].
- Use the cloud's existing geometry for every other anatomical suggestion. Do not add full anatomy, patterns, scales, feathers, or fur rendering.
- Do not default to a generic cat, dog, or bear design when the selected species has a clearer silhouette match.

Line placement:
- Anchor facial features and body cues to existing cloud edges, protrusions, concavities, or visible light-shadow transitions.
- Let unmodified cloud edges form most of the silhouette.
- Add simple eyes and only 2–4 useful cues such as a nose, mouth, ear, paw, tail, fin, or one short motion line.
- Use local partial contours only where the form is ambiguous; never trace the whole cloud.
- Draw with slightly uneven black or dark-gray crayon/pencil/marker lines, with natural wobble and modest variation in weight.
- Optional soft accent colors may be used for inner ears, cheeks, paw pads, or the selected decoration theme. Use no more than two accent colors.

Decoration theme:
- Add [SELECTED DECORATION THEME] because it supports the character's [MOOD / ACTION / SCENE RELATIONSHIP].
- Use either one small accessory anchored to the character or 2–5 tiny floating marks. Combine them only if the photograph has generous negative space.
- Keep all decorations visually lighter and smaller than the eyes and face. Cluster them near the action or expression instead of scattering them across the frame.
- Do not mix unrelated motifs. For example, choose hearts or stars or music notes, not all three.

Mood and composition:
The expression is [MOOD]. The gaze and pose follow the cloud's natural direction and work with the existing negative space and environmental elements.

Strict invariants:
Change only by adding sparse doodle strokes. Preserve the exact original crop, resolution, sky, cloud pixels and texture, cloud shape, lighting, colors, buildings, wires, perspective, and photographic imperfections. Do not move, enlarge, redraw, smooth, recolor, replace, or repaint any cloud or background element.

Avoid:
full opaque cartoon overlay, complete perimeter outline, sticker appearance, thick digital vector lines, dense coloring, photoreal animal, 3D character, complex clothing, oversized accessories, scattered decorative symbols, mixed decoration themes, generic pet substitution, excessive species markings, forced anatomy, extra clouds, altered weather, changed sky color, captions, logos, signatures, watermarks, copied copyrighted characters, or any text not explicitly requested.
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
