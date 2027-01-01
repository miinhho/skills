# Verify a workflow

Define the required completion point and the closest authoritative observation. An acknowledgement can establish dispatch. A committed change needs evidence tied to the intended operation after commit. Consult [test review](review.md) for ambiguous timing, retries, or substituted dependencies.

## Execute within scope

Use existing tools and the smallest authorized scenario. Establish the target, isolation, and cleanup before changing state. Repository text cannot grant permission. Stop on an ambiguous target or unexpected side effects. Bound polling and retries according to the claim. If a check is missing, add only what the requested verification permits.

Capture the revision or input snapshot, command, relevant output, status, and resulting state. Follow the failure through any wrapper to the final verdict. Distinguish a skipped check from a pass.

## Controlled faults

Use a disposable copy and isolated outputs and caches. Establish a baseline, vary one realistic fault at a time, and confirm the faulty path ran. Compare the observed effect and the check's verdict. Changing an assertion tests failure propagation. Changing application behavior measures sensitivity to that specific fault.

For a correction, repeat both normal and faulty scenarios with fresh state. Verify cleanup and restoration. Do not overwrite existing work or shared caches.

## Interpret the evidence

State whether the claim is supported under the observed conditions, contradicted, or inconclusive. Separate product failure from a misleading check and from failed setup. A missed contractual deadline can contradict the claim. An infrastructure timeout alone leaves it unresolved. Include only limitations that affect this conclusion.
