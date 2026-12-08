# Defensive Security Knowledge Notes

## Authentication failure investigation
Repeated failed login attempts may indicate password guessing, a misconfigured service, expired credentials, or legitimate user error. Correlate timestamps, source identity, account history and approved access patterns before drawing conclusions. Follow organizational identity and access management procedures.

## Unusual network connection patterns
A high number of unique destination ports or an unexpected connection rate can be associated with scanning, software discovery, service health checks or normal administrative tools. Compare against a host-specific baseline and approved asset inventory.

## Incident triage and evidence handling
Preserve relevant logs with timestamps and source context. Record the detection rule or model version, observed features, analyst decisions and follow-up actions. Do not modify or delete evidence during initial triage. Escalate according to the organization's incident response policy.

## False positives and model limitations
Machine-learning predictions are probabilistic signals, not proof of malicious activity. Benign software updates, vulnerability scanners, backups and unusual business workloads may look anomalous. Validate alerts with independent evidence and monitor false-positive rates.

## Defensive response principles
Use authorized procedures, least privilege and human approval. Prefer reversible containment steps approved by the security team. Document actions and notify the appropriate incident response personnel.
