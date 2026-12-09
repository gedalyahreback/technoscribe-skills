---
name: vector-drawing-geometric-inference
description: Interpret annotated drawings and refine existing logos, lettering, silhouettes, and illustrations using localized vector edits, inferred Bezier curvature, typographic preservation, and visual verification. Use for rough markup, shape transitions, smooth joins, negative space, SVG, and Figma vector editing.
---

# Vector Drawing & Geometric Inference

## Purpose
Translate the user's visual intent into precise, editable geometry. Treat a rough annotation as evidence of desired shape, not as artwork to reproduce literally. Preserve the approved design and change only the requested geometry.

## 1. Establish the source of truth
- Use the latest user-approved artwork, including user-made edits, as the master. An annotated screenshot supersedes an earlier generated design where they differ.
- Separate artwork from markup, interface chrome, and background. Register reference images in a common coordinate system before comparing.
- Identify whether the source is editable vector geometry or raster pixels. Never claim a raster is editable vector artwork. When necessary, trace the relevant shapes into paths; retain the original image as a locked reference.
- Identify the edit region, affected paths, fixed landmarks, intentional gaps, letterforms, and protected regions. Do not normalize away distinctive proportions or typography.
- Infer the operation from both the user's wording and markings: extend, retract, rotate, bend, thicken, taper, merge, subtract, replace, or reposition. An arrow usually specifies displacement, not a new stroke. Color has no fixed meaning unless established by the user.

## 2. Interpret geometry before drawing
For each requested edit, identify its source and destination, the centerline or boundary being indicated, desired direction, endpoints, entry and exit tangents, width, and whether a join should be connected or remain separate. Distinguish a replacement of an existing stroke from adding a second stroke. Prefer the smallest change that satisfies the request. Where a mark crosses an unrelated shape, do not edit that shape unless intended.

Use local extrapolation from the original curve plus the annotation to infer missing segments. Follow the intended trend rather than every hand-drawn wobble. Preserve corners, cusps, hooks, and serifs when they are purposeful. If the evidence supports multiple materially different solutions, present a concise choice or explicitly label the chosen assumption; otherwise proceed.

## 3. Construct vector paths
- Use cubic Bezier segments for smooth organic contours. A cubic is defined by P0, P1, P2, P3; the endpoint tangents follow P1-P0 and P3-P2.
- At a smooth join, enforce G0 (coincident endpoints) and G1 (aligned, forward-pointing tangents). For C1 continuity in equally parameterized cubic segments, match the incoming and outgoing derivative vectors. When visually appropriate, also approximate G2 curvature continuity; do not enforce it at deliberate corners.
- For a join at J, with incoming handle A and outgoing handle B, choose B = J + k(J-A), k > 0. Set handle lengths by the neighboring curvature, not by arbitrary symmetry. Inspect for overshoot, flat spots, inflections, and unintended cusps.
- Construct variable-width strokes as closed contours with independently controlled edges, or use editable strokes where constant width suffices. Taper widths gradually. Preserve optical weight, not merely mathematical width. Use minimal anchors while retaining accuracy.
- Merge shapes with Boolean union only when a continuous filled silhouette is intended; use subtraction or compound paths for intentional negative space. Retain an editable pre-Boolean copy when feasible. Avoid self-intersections, slivers, stray points, and unintended holes.
- When moving an anatomical endpoint such as a paw, keep its local shape and orientation unless requested otherwise; reconnect it to the fixed root by adjusting the intervening contours. Preserve contact with ground or rock when specified.

## 4. Execute locally, not by global regeneration
Prefer existing SVG paths or Figma vector nodes. Do not use whole-image regeneration as a substitute for a targeted vector edit. If the user explicitly asks for a generated image or stylistic raster edit, use the appropriate image tool and explain that exact geometric preservation is not guaranteed. If vector tools are unavailable, produce an editable SVG when feasible, or clearly state the limitation.

### Figma workflow
1. Use the available Figma integration when authorized. Load its required Figma skills before invoking relevant tools; do not assume file access.
2. Open the specified file or create a new design only when requested. Duplicate the approved version into a clearly named working frame; lock or preserve the source reference.
3. Inspect actual node types, vector networks or paths, local transforms, dimensions, fills, and grouping. Convert between coordinate spaces correctly. Do not assume that imported images or Boolean results expose editable original curves.
4. Edit only the affected vector nodes; if path-level editing is unsupported, construct replacement SVG paths and import them into the working frame. Preserve editable originals and all unaffected nodes. Keep the working artwork separate from annotations.
5. Name components meaningfully (e.g. Pe / outer contour, Yud / raised paw, Aleph / tail). Keep vector geometry editable; do not flatten the entire design unless requested.
6. Read back the result and render the working frame for comparison. Provide the verified design link when available.

### SVG workflow
- Preserve the original viewBox, coordinate system, fill rules, transforms, and unaffected path data. Resolve inherited transforms before calculating geometry when necessary.
- Use stable path IDs and named groups. Modify only specified paths or subpaths. Keep original and revised SVG versions.
- For raster-only sources, trace or manually reconstruct with a registered reference; report that tracing is approximate. Verify the silhouette against the source before making subsequent edits.
- Render the SVG and inspect it; do not deliver untested source as a verified result.

## 5. Typography and silhouette rules
- Preserve letter identity, relative placement, characteristic terminals, counters, and direction of reading. For Hebrew, preserve right-to-left reading order and distinguish regular from final forms according to the supplied design.
- When turning letters into objects, the letter stroke becomes the object contour. Do not draw a complete object around a letter or add an independent duplicate appendage unless asked.
- Treat negative space as designed geometry. Do not restore intentionally removed eyes, teeth, facial details, decoration, or outlines.
- Keep intentional angular letterheads and serifs; smooth only the transition into the organic contour.

## 6. Verification and delivery
- Compare before/after at matched scale, ideally with an overlay or difference render. For SVG, confirm unaffected path data or geometry is unchanged; for raster comparisons use registered images and allow for antialiasing differences.
- Inspect joins at high zoom and the full artwork at small logo size. Check tangent alignment, width continuity, contour closure, unwanted gaps, overlap, leg/paw count, and typography legibility.
- Confirm requested movement against the marked direction and intended amount. If an edit necessarily affects another region, disclose it.
- Deliver the revised editable artwork and a preview when possible; retain a reversible source version. State any unverified aspects, approximation, or tool limitations. Do not claim perfect preservation without checking.

## Regression example: Hebrew lion monogram
The source is the user's latest approved version of אי״פ, read right to left, with the lion facing left. The Pe outer curve becomes the grounded foreleg on the crag; the inner branch becomes the simplified face profile. Yud becomes a raised forepaw. Aleph forms two grounded rear paws and its upper-right arm becomes the tufted tail. Preserve angular letterheads and intentional negative space. A request to smooth the Yud-to-paw transition must result in one coherent connected stroke, not a detached decorative paw or a regenerated lion. A request to smooth the Aleph letterhead must preserve the other branches and tail. Never add facial features removed by the user. Use this example only for this project, not as a default for other designs.
