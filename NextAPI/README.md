# NextAPI rules

[English](README.md) · [Türkçe](README.tr.md)

## Every module’s API contract belongs in NextAPI

1. List modules from canonical NextCatalog. Publish each supported contract with its module release. Mark modules with no API or missing documentation explicitly; never invent an endpoint or show a placeholder as live.
2. Document the operation, method and route template, required authorization and institution scope, input and output schemas, expected errors, version, source and last verification. Distinguish internal services, external APIs, examples and verified live behavior.
3. Use synthetic examples. Do not publish passwords, tokens, personal data, secret header values or private connectivity details. Do not expose restricted contracts or internal operations to unauthorized readers. Use NextShield’s safe output when appropriate.
4. NextAPI grants no permissions. Allow explicitly safe read-only checks; examples must never create real records. An HTTP response alone does not verify functional behavior or scope.
5. Update the contract with each API, authorization or schema change. Keep validation evidence distinct from release metadata and make missing documentation visible.

This is a local product standard, not a Council decision or access grant.

## Independent modules and automatic connections

- Each module owns its service, version and data, and can start independently. Modules do not read the database, files or internal classes of another module directly.
- Modules communicate through versioned API contracts listed in NextAPI. In an integrated deployment, NextSetup configures declared dependencies and narrowly scoped workload identities automatically. End users do not enter addresses or keys for each module.
- Verify the dependency and its authorization before using it. If a peer is absent or cannot be verified, only its dependent feature becomes unavailable. Independent functions keep working. Never invent records, silently reroute a submission or weaken access.
- Verify health, connection and successful operation separately. Record dependency failures without personal data, under the NextShield rule.
