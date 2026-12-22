# NextShield rules

[English](README.md) · [Türkçe](README.tr.md)

## Masking and sanitized output

1. Before recording or sharing data, the calling module selects an appropriate NextShield treatment. Do not send raw data if an allowlisted diagnostic code is sufficient. If masking requires original data, send only the necessary portion to an authorized, secure NextShield endpoint.
2. NextShield checks the treatment: project safe technical fields, mask for permitted internal use, or omit disallowed fields. Partial masking or pseudonymization is not necessarily anonymization and does not make data safe for public sharing.
3. Use only the validated sanitized response. Raw requests, raw responses, exception text, personal identifiers and credentials must not go into application logs, NextLog or GitHub. If masking fails, the mode is unknown or the response cannot be validated, block publication; do not fall back to raw data.
4. NextLog records only necessary technical fields such as module, registered error code, severity, service/operation, status, release and recording time. Optional GitHub reports use the previewed technical summary, with the UTC date rather than exact time, and require the person’s confirmation before sending.
5. NextShield’s own operational records contain only non-personal technical information such as operation type, policy version and outcome. Raw input must not leave a new trace in the browser or service.

## Module profiles and output format

- Each module proposes a versioned treatment profile with a stated purpose and necessary output fields. NextShield reviews and registers the profile. Callers select a registered profile and supported format; they cannot supply arbitrary rules, patterns or allowed fields with a request.
- **Text** returns masked text, not a guarantee of anonymity. **JSON** returns only fields and data types allowed by the profile. Unknown paths, dynamic keys, invalid values, and personal identifiers do not pass through unchanged.
- Enforce input size, nesting depth and supported formats. Reject unknown profiles, unsupported formats and invalid JSON. Use only validated output; never expose the raw input on errors, retries or publication.
- Test each profile with synthetic fixtures, including unknown fields and personal data in property names. Only operation type, policy version and outcome may be written to technical logs.

This is a local product design standard, not a Council decision or authorization to process personal data.
