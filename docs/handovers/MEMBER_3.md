# Member 3 · Backend and cryptographic security

Session date 2026-12-30 (IST). Onboarding record initialized from M1's standalone workspace. Owner to update after inspecting their checkout.

## Role and responsibilities
Build Flask prediction and history routes, integrate M2, validate requests, enforce access controls, use parameterized SQLite and protect sensitive records. Test encryption round trips, fresh nonces, tamper rejection and authorization.

## Status and evidence
- Current development status unknown. backend/ absent from this workspace.
- Completed tasks and implemented features unknown. No owner progress inferred.
- Files created or modified here for this role are limited to this handover. No module edits.
- Commands and tests for this module were not run. No results or verified bugs available.

## Technical direction and limitations
Use Python cryptography ChaCha20-Poly1305 with unique nonces and external key management. Use Argon2id if accounts exist. No URL fetching or secret logging. Actual implementation decisions await owner confirmation.

## Dependencies, information needed and integration
Need M2 artifact and interface, M1 worker origin and privacy decisions, M4 history needs. Return validated predictions to M1 and owner-scoped history to M4. Review [v1 proposal](../API_CONTRACT.md) and [team workflow](../../HANDOVER.md). Coordinate shared fixtures and record actual results here.

## Pending and next step
Reconcile the responsibilities above with existing work. Review v1 examples and agree on identity, retention and model adapter before implementing routes.
