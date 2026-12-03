# Security and quality gates

Deny by default; workload identity; project-scoped tools; isolated ephemeral sandboxes; egress allowlists; short-lived secrets outside prompts; treat tool output as untrusted; independent review; human production approval; quotas, kill switch, audit, tenant isolation, backup and recovery. Penetration testing only in authorized scope.

| Gate | S | M | L | XL |
|---|---|---|---|---|
| Unit/independent review/integration/SAST/SCA/secrets/SBOM | Required | Required | Required | Required |
| Coverage target | 70% | 80% | 85% | 90% |
| E2E | Basic | Required | Required | Required |
| DAST/performance | Risk-based | Basic/required | Required | Required |
| Chaos | Optional | Optional | Risk-based | Required |
| Threat model | Basic | Required | Required | Required |
| DR test | Risk-based | Risk-based | Required | Required |
| Production approval | Human | Human | Human | Human |

Coverage is not proof of quality. No known critical vulnerabilities at release; document exceptions and require authorized decision. Reference frameworks: ISO/IEC/IEEE 12207, 42010; ISO/IEC 25010, 27001, 42001, 23894; NIST AI RMF and SSDF; OWASP ASVS and LLM Top 10; SLSA, SPDX, CycloneDX, OpenAPI, AsyncAPI, OpenTelemetry. Verify applicable versions before claiming compliance.
