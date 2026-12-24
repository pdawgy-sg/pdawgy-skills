# Verify the affected workflow

Start with the scoped project guide and existing end-to-end checks. Choose the
shortest supported path through the real UI, API or CLI that exposes the change.
Reuse an automated run if it shows the required outcomes. Exercise only uncovered
steps manually or with existing tools. A mock or a successful build alone cannot
show what the user experienced.

## Plan the cases

In the existing checklist, name the guide or entry point, mapped working
directory, prerequisites, disposable data, steps and cleanup. Stay within
authorization and avoid live side effects. Specify the observable normal result
and any relevant failure or recovery result, including state that must survive.
For example, after a timed-out save, retry with the same request ID and check
that exactly one record exists. A success message alone could hide a duplicate.

For **each performance claim**, even alongside a functional change, agree on
the metric, measurement boundaries and target before readiness. Resolve a
missing target as a material question. Compare identified baseline and changed
builds with the same fixture, environment, cache conditions, sampling procedure
and summary statistic. Retain raw measurements for both. Skip benchmarking
when performance is out of scope.

## Check the results

During authorized implementation, run the planned cases in the mapped worktree.
Record each expected and actual outcome, tested inputs, status and redacted
evidence, then restore the fixture. One run may support several checks when
each result is visible. Keep functional, recovery and measurement verdicts
separate. A wrong diagnostic or missed target is FAIL. A missing prerequisite,
absent baseline or incomparable measurement is BLOCKED with a next action.
Follow the [recovery loop](recovery-loop.md) to restore or repair, invalidate
stale results and rerun affected cases. Require current passes alongside all
other project checks.
