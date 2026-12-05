# Feature issue template

- Title: a short description of the user-visible outcome.
- Keep required outcome and acceptance sections; omit other sections when irrelevant.
- Settle consequential product decisions before publication; leave routine implementation choices to the factory.

```markdown
## Outcome
- <Who needs what capability, and why?>

## Acceptance criteria
- [ ] <Observable successful behavior.>
- [ ] <Meaningful failure or empty-state behavior, when applicable.>

## Constraints
- <Required boundary; leave implementation choices flexible.>
- <Existing behavior or invariant to preserve.>

## Feasibility findings
- <Verified capability or constraint, supporting source or probe result, and material verification limit.>

## Examples
- Desired: <Representative input and useful output or behavior.>
- Undesired: <Counterexample and why it misses the outcome.>

## UX references
![<Screen or state>](https://raw.githubusercontent.com/<owner>/<repo>/<full-commit-sha>/<filename>)
[View mockup file](https://github.com/<owner>/<repo>/blob/<full-commit-sha>/<filename>)
- <Chosen behavior; distinguish illustrative details.>

## Dependencies
- Blocked by <issue URL> — <what it must deliver>.

```
