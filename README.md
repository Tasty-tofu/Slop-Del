# Production Core

Two lightweight Agent Skills for product-quality web interfaces. [한국어 안내](README.ko.md)

## Skills

- **production-ux** — user-facing copy, discoverability, task flows and interaction states. Flags redundant instructions and implementation leakage without removing essential guidance.
- **production-ui** — brand identity, semantic color roles, typography, layout, reusable components and visual craft. Avoids formulaic AI styling without banning particular aesthetics.

Both share C1–C5 completion gates. Use only the relevant skill, preserve existing behavior and validate the affected scope. No orchestrator or required runtime dependencies.

## Install

Run in your project (Node.js/npm required):

```sh
npx skills add Tasty-tofu/Slopjegeogi --list
npx skills add Tasty-tofu/Slopjegeogi
```

Choose a specific skill or target an agent:

```sh
npx skills add Tasty-tofu/Slopjegeogi --skill production-ui
npx skills add Tasty-tofu/Slopjegeogi -a claude-code
npx skills add Tasty-tofu/Slopjegeogi -a codex
```

See the [Skills CLI documentation](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for supported agents and options. Existing installations should be backed up before replacement.

Alternatively clone or download the repository and use the standard-library-only installer:

```sh
python install.py --project /path/to/project --agent claude --dry-run
python install.py --project /path/to/project --agent claude
```

## Chat models

Read or attach [UNIVERSAL-PROMPT.md](UNIVERSAL-PROMPT.md) or [CORE-PROMPT.txt](CORE-PROMPT.txt). Use [SOURCE-BUNDLE.txt](SOURCE-BUNDLE.txt) only to inspect the source; its code does not run automatically.

Example: “Apply production-ux to remove redundant copy without changing existing behavior. Verify the affected quality gates.”

## Local tests

```sh
python tests/test_core.py
```

The scanner is advisory and does not automatically delete copy. Tests cover patterns, shared gates and the installer; live agent performance and product quality have not been benchmarked.

## Attribution and licensing

See [NOTICE.md](NOTICE.md) for the adapted Unslop material and its CC BY 4.0 license. The license for original project material has not yet been selected; public availability is not a grant of unrestricted reuse.
