# UIGuide Benchmark

**The first benchmark dataset for AI UI guidance systems.**

Most existing web UI benchmarks test autonomous agents that *complete* tasks. UIGuide tests systems that *guide humans* through tasks — a distinct and understudied problem.

## What's in the dataset

Each entry contains:
- A frozen HTML snapshot of the page
- A human-verified gold step list (natural-language instructions)
- A verified CSS selector for each step's target element
- A validation block with the expected success signal

## Sub-tasks

| Sub-task | Input | Output |
|---|---|---|
| Step planning | Goal + HTML snapshot | Ordered step list |
| Element grounding | Step instruction + HTML snapshot | CSS selector |
| Step validation | Filled HTML + criteria | valid / invalid |

## Domains

- `form` — registration forms, government-style forms
- `saas` — enterprise SaaS tools (CRM, project management)
- `onboarding` — product sign-up → first action flows
- `ecommerce` — add to cart → checkout

## Evaluation

```bash
python eval/score_grounding.py --task dataset/uiguide-001.json
```

Grounding is scored automatically: a selector is correct if it executes against the frozen HTML snapshot and targets the right element.

## Dataset format

```json
{
  "task_id": "uiguide-001",
  "domain": "form",
  "goal": "...",
  "steps": [
    {
      "step_index": 1,
      "instruction": "Type your first name in the First Name field.",
      "action": "type",
      "selector": "#firstName",
      "value": "John"
    }
  ],
  "validation": {
    "success_signal": "...",
    "success_selector": "..."
  }
}
```

## Citation

Coming soon — paper in preparation.

## License

Dataset: [CC BY 4.0](LICENSE)
