# Optional visual craft reference
Read for new screens or a scoped visual redesign, not routine local fixes. Existing effective design systems and user requirements take priority. Values are candidate defaults in CSS px, not acceptance criteria.

| Role | Starting point |
|---|---|
| Spacing | 4, 8, 12, 16, 24, 32, 48, 64; optically adjust when needed |
| Dense rows / controls | 32–36 on desktop where appropriate; touch-friendly controls around 44–48; check actual targets and spacing |
| Type | body 14–16, supporting 12–14 where legible, page title 24–32; use rem and support zoom; choose weights for the actual typeface |
| Radius | compact 4–6, controls 6–10, panels 12–16; align nested corners by geometry |
| Motion | feedback 120–180 ms, overlays 160–220 ms; no delay if not useful; honor reduced motion |
| Palette | one neutral surface ramp, primary/secondary text, action accent, focus, semantic status and data roles; validate contrast instead of copying hex values |

For WCAG 2.2 AA-oriented review, normal text generally needs 4.5:1 contrast, large text 3:1, relevant non-text controls/state indicators 3:1; target size (minimum) 24 CSS px or an applicable exception. This is not an exhaustive accessibility checklist or a conformance claim. Larger touch targets are often helpful. Existing accessible controls are preferable to untested custom widgets.

| Symptom | Consider instead |
|---|---|
| Purple/blue wash or yellow cast unrelated to brand | Neutral background with product-derived accent; keep intentional palettes |
| All actions filled with color | One salient action per decision area; secondary outline/text, contextual danger |
| Browser select looks foreign | Style native control's closed state; retain platform menu where sensible; test open state and accessible alternatives if required |
| Cards nested inside cards | Group with alignment, spacing, headers or separators |
| Generic centered hero in app | Put the primary work on screen; only use a hero if the page's role warrants it |
| Icon before every label | Keep icons that help recognition or meaning; use one existing family |
| Repeated tiny uppercase English eyebrows | Use meaningful localized hierarchy; keep technical terms when needed |
| Decorative charts / invented KPI | Show meaningful measure, unit, date, source and appropriate chart or table |
| Excess animation | Limit to state feedback, motion preference and meaningful transitions |

Direction examples (not templates): a study timer can emphasize a legible time display and consistent subject markers; a monitoring tool can emphasize current state and time-series data; a literary site may legitimately use warm paper tones and expressive type. Do not force an image, signature or special visual on a utilitarian screen.

## Attribution
Visual direction and selected craft guidance adapted from unslop by Damir Sokolovsky (@heydamir), https://github.com/heydamir/unslop (source snapshot 97daa3eb365670ea3f87ed85356cbfcee18105a5), CC BY 4.0 https://creativecommons.org/licenses/by/4.0/. Adapted and condensed; numerical defaults made optional, scope and accessibility rules strengthened; image/video workflows omitted. No endorsement implied.
