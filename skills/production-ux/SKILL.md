---
name: production-ux
description: Improve user-facing copy, task flows, discoverability and interaction states. Use for UX changes, not backend-only or purely cosmetic work.
---

# production-ux v1.2

## Shared operating rules
Work only on the requested surface and affected dependencies. Audit-only means no edits. Preserve behavior, data, permissions, locale, brand and established components. No new features, dependencies, global redesign or mandatory planning files unless requested or essential to the task. Use the other skill only if independently needed; a small change needs only a local check. Keep required instructions, warnings and accessibility information. Never fabricate data, working features or evidence. Use safe test data.

## UX procedure
Identify the user's task, next action, necessary information and recovery. Use a workspace, editorial, onboarding or marketing pattern according to purpose. In an existing product inspect nearby controls and wording first.
- For each changed visible string, ask: does it convey unique information necessary for this task? Does an adjacent label, control or status already convey it? If redundant, remove or merge; if the interaction is unclear, fix the affordance before adding instructions. Move implementation notes to developer docs; retain user-relevant consequences. Move optional help to contextual, keyboard-accessible help, not hover-only if needed for operation.
- Remove filler, repeated subtitles, generic promotion and obvious operation instructions. Use specific action labels, not sentences advertising the action. E.g. “저장 버튼을 눌러 저장하세요”, “저장을 클릭하세요”, “Click Save to save” next to Save → remove instruction; “과목을 선택할 수 있습니다” next to labeled selector → remove. “localStorage를 사용합니다” → remove or retain the actual local-only storage limitation. Never delete user-authored content as UI filler.
- Retain unusual gestures, prerequisites, constraints, costs, consent, error recovery, accessibility names, requested tutorials and domain terms. “전원 버튼을 5초간 눌러 초기화하세요” conveys otherwise unknowable timing. “저장 버튼을 눌러도 저장되지 않습니다” may be diagnostic help. Do not delete by keyword; distinguish operational labels, instructions, errors and help by context.
- Prefer familiar controls, clear labels, logical navigation and visible focus. Keep frequent actions discoverable; group secondary actions only when helpful. Show truthful loading, success, failure and empty states. Preserve input on failure; confirm consequential irreversible actions. No fake controls or invented metrics.
- Review rendered text in changed views and relevant states/locales. If a text snapshot and Python exist, optionally run `python <skill-dir>/scripts/scan_copy.py snapshot.txt` and review candidates in context. It is advisory, not a deletion tool; zero hits does not prove C2. Otherwise review manually. Do not scan private or secret text unnecessarily.

## Verification by available tools
Use existing relevant tests/build when a terminal is available and safe. If a browser can render the changed surface, inspect the actual affected states and interactions (including opened overlays, relevant viewport sizes, supported themes, keyboard/focus and long content); compare before/after if available. Do not substitute source inspection for a possible runtime check. Do not install tools, use paid services or expand scope merely to obtain proof. If unavailable or blocked, review supplied code/screenshots and mark missing checks NOT TESTED. No claims of user testing or production readiness without evidence.

## Shared completion gate
Check only criteria affected by the task; report each applicable ID once, outside the UI, with concise evidence and limitations. PASS only when all relevant subchecks were performed and passed; FAIL if any relevant defect is found; NOT TESTED if a required check was unavailable or omitted (even after partial success); N/A only when unrelated, with reason. Fix in-scope failures, report unrelated defects without expanding scope. All applicable criteria must PASS to claim verified. No numerical score.
- C1 Task: requested behavior, primary action and relevant recovery work; no regression.
- C2 Copy: no redundant instructions, implementation narration or filler; necessary content retained.
- C3 Visual: coherent identity, hierarchy, tokens, components and responsive layout.
- C4 Access: relevant keyboard, focus, names, contrast, touch and non-color cues preserved.
- C5 Integrity: relevant states/data are truthful; existing requirements and scope preserved.
