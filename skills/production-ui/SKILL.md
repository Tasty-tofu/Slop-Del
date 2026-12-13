---
name: production-ui
description: Improve visual identity, colors, typography, layout and component styling. Use for visual frontend changes, not backend-only or copy-only tasks.
license: CC-BY-4.0
---

# production-ui v1.2

## Shared operating rules
Work only on the requested surface and affected dependencies. Audit-only means no edits. Preserve behavior, data, permissions, locale, brand and established components. No new features, dependencies, global redesign or mandatory planning files unless requested or essential to the task. Use the other skill only if independently needed; a small change needs only a local check. Keep required instructions, warnings and accessibility information. Never fabricate data, working features or evidence. Use safe test data.

## UI procedure
Inspect the existing brand, tokens, components and changed screens. Preserve what works. For new screens or explicit redesign, decide the direction internally in five short lines: product (task and audience), character (specific traits, not generic “modern”), world (relevant material or context), moments (content worth emphasis), signature (a meaningful recurring detail, optional when none fits). Do not manufacture visual decoration or require separate approval for ordinary changes. For small edits reuse existing direction.
- Workspaces usually benefit from neutral surfaces and one coherent action accent. Derive color from brand and task, not a default purple/navy/warm palette or forced white/blue. Separate canvas, surface, text, muted, border, action, selected, focus and status roles; add secondary brand and data colors when meaningful. Check each supported theme; use non-color cues for state. Put visual richness in meaningful content, not every control.
- Pick layout by task: lists/tables for scanning, split view for master-detail, canvas for editing, hero for marketing. Avoid automatic card grids, gradients, glass, glow, badges and oversized titles. Use spacing and dividers to group; choose a clear focal point per task area. No mandatory hero art or decorative imagery. Preserve intentional expressive branding.
- Reuse existing components and tokens first. If no system exists, choose a small scale (e.g. spacing 4/8/12/16/24/32/48; body 14–16px, headings by actual hierarchy; controls ~36–44px; radii 6–10px controls, 12–16px panels). These are starting values, not requirements. Choose locale-aware fonts, readable line heights and consistent numeric formats. Align labels, icons, control heights and sibling spacing; group gaps exceed within-group gaps.
- Distinguish primary, secondary, tertiary and destructive actions per decision area. Keep frequent actions visible; do not hide them just to reduce button count. Style native select/input to match the system when suitable; prefer native mobile/keyboard behavior. Use accessible existing alternatives for complex selection only when justified. Review open menus, selected, hover, focus, disabled, error, loading, long labels and overflow as relevant. Never sacrifice accessibility for visual uniformity.
- Use consistent icon family and purposeful motion; respect reduced motion. Prefer quick state feedback over decorative loops or hover scaling. For charts, choose by analytical task, label units and comparison periods, never invent metrics or use color alone. For broader redesign only, improve grouping/alignment, color, type/icons, layout, controls and motion in passes; stop when the scoped issue is solved. Optional `references/visual-craft.md` gives practical starting values and symptom-to-fix examples; do not load for tiny edits.

## Verification by available tools
Use existing relevant tests/build when a terminal is available and safe. If a browser can render the changed surface, inspect the actual affected states and interactions (including opened overlays, relevant viewport sizes, supported themes, keyboard/focus and long content); compare before/after if available. Do not substitute source inspection for a possible runtime check. Do not install tools, use paid services or expand scope merely to obtain proof. If unavailable or blocked, review supplied code/screenshots and mark missing checks NOT TESTED. No claims of user testing or production readiness without evidence.

## Attribution
Visual direction and selected craft guidance adapted from unslop by Damir Sokolovsky (@heydamir), https://github.com/heydamir/unslop (source snapshot 97daa3eb365670ea3f87ed85356cbfcee18105a5), CC BY 4.0 https://creativecommons.org/licenses/by/4.0/. Adapted and condensed; numerical defaults made optional, scope and accessibility rules strengthened; image/video workflows omitted. No endorsement implied.

## Shared completion gate
Check only criteria affected by the task; report each applicable ID once, outside the UI, with concise evidence and limitations. PASS only when all relevant subchecks were performed and passed; FAIL if any relevant defect is found; NOT TESTED if a required check was unavailable or omitted (even after partial success); N/A only when unrelated, with reason. Fix in-scope failures, report unrelated defects without expanding scope. All applicable criteria must PASS to claim verified. No numerical score.
- C1 Task: requested behavior, primary action and relevant recovery work; no regression.
- C2 Copy: no redundant instructions, implementation narration or filler; necessary content retained.
- C3 Visual: coherent identity, hierarchy, tokens, components and responsive layout.
- C4 Access: relevant keyboard, focus, names, contrast, touch and non-color cues preserved.
- C5 Integrity: relevant states/data are truthful; existing requirements and scope preserved.
