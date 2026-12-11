# Leadership and Identity Transformation Capability Academy · Source Sunday

SuccessLabs Academy series 07-LIT: twelve leadership and identity programmes (LIT01–LIT12, wisdom codes IDT1–IDT12),
each practised in 11 World of Work sectors on the same fictional enterprises as the HR, customer, finance, procurement,
supply chain and transformation series.

Live site: https://nbnayak88.github.io/leadership-capability-academy/

The programmes are product-independent: plain-language leadership design, with each sector adding its own industry setting.
Every case page carries an Enterprise Context, an ELIM5 story, a Programme Design across five life dimensions
(personal, professional, social, academic, spiritual), a Story, Practice Choices, 500 Leadership Outcomes, a Practice Pack
(personal commitments, practice checks, 12 AI coaching aids, 60 coaching prompts, a skill library and a practice workbook),
LIME 12 mapping, BootCamp levels (Self, Team, Organisation, Enterprise) and sources.

This is leadership development. It is not therapy, counselling, medical or financial advice.

## Structure

```
LIT01-IDT1-Architecting-My-Purpose-Identity/
  sectoral-case-studies/index.html            hub for the 11 sectors
  01-LIT01-ENE-energy/05-Ultimate/bootcamp/omniverse-purpose-identity/
     index.html, leadership-outcomes.csv, omniverse-practice-workbook.xlsx,
     ai-codex/ (coaching prompts .md/.csv), ai-skills/ (skill zip), case.spec.json
```

## Build

```
export HR_REPO=/path/to/learning-township     # company context, personas and page shell
LIT_STREAM=LIT01 python3 scripts/lit/build_lit_case.py
LIT_STREAM=LIT01 python3 scripts/lit/build_lit_hub.py
python3 <sla-bootcamp>/scripts/case_standard.py . LIT01-*/[0-9]*/
python3 scripts/lit/build_lit_landing.py
```

Programme content lives in `scripts/lit/litNN_content.py`; sector settings in `scripts/lit/lit_content.py`.
Context: Notion "Leadership and Identity Transformation Capability Matrix".
