# PHASE 6 — IMPLEMENTATION — Account and people registers

Implement the first version of account and people registers.

Goal:
Prepare real-time intelligence tracking for official and semi-official public communications.

Create:

```text
data/registries/accounts.json
data/registries/people.json
wiki/social-intelligence/account-register/index.md
wiki/social-intelligence/people-register/index.md
```

Do not populate with invented accounts.

The files should be structured and ready for future entries.

Account registry must support:

```yaml
id:
platform: facebook | x | linkedin | website | other
url:
owner_name:
linked_actor_id:
account_type: official_institution | public_official | adviser | agency_leader | partner | press | unknown
verification_status: pending | verified | rejected | outdated
monitoring_priority: critical | high | medium | low
source_classification:
sensitivity:
last_checked:
notes:
```

People registry must support:

```yaml
id:
name:
role:
linked_actor_id:
person_type: minister | dg | agency_leader | cabinet_member | adviser | project_coordinator | spokesperson | other
public_accounts:
monitoring_priority:
verification_status:
source_classification:
sensitivity:
notes:
```

Create markdown templates if missing:

```text
wiki/_templates/account.md
wiki/_templates/person.md
```

Update docs:

* `docs/DATA_MODEL.md`
* `docs/OPERATING_DOCTRINE.md`
* `docs/SOURCE_CLASSIFICATION.md`

Add rule:
A people-linked post should create a signal only if it contains one of:

* project announcement
* platform launch
* reform
* partnership
* donor meeting
* procurement hint
* ASIN involvement
* digitalization workshop
* training/capacity-building
* cybersecurity/data governance topic
* public-service modernization

Low-value political greetings, ceremonies, generic photos, and non-operational communication should be ignored unless they reveal a project, actor, partner, budget, reform, or opportunity.

Acceptance criteria:

* account registry exists
* people registry exists
* no fake accounts are invented
* documentation explains account verification
* Facebook, X, and LinkedIn are supported

At the end, report files created/modified.

---

