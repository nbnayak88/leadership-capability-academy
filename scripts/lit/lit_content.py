"""Leadership and Identity Transformation (LIT) content model: programmes and sector settings.

Source rule: company context and the 16 case-study personas come from the HR02 case pages in
learning-township (same fictional enterprises). Programme codes and names (LIT01-LIT12 / IDT1-IDT12) come from
the Notion "Leadership and Identity Transformation Capability Matrix" (07-LIT, Source Sunday).
LIT is product-independent: no software product is assumed. Each sector adds its industry setting.
Everything here is Illustrative learning design, not a validated assessment or a clinical service.
"""

_N = "Programme named in the Notion 'Leadership and Identity Transformation Capability Matrix' (2026-12-11)."
STREAMS = [
    # code, folder, wisdom code, programme name, focus line (shown where other series show a product), note
    ("LIT01", "LIT01-IDT1-Architecting-My-Purpose-Identity", "IDT1", "Architecting My Purpose & Identity", "Purpose and identity", _N),
    ("LIT02", "LIT02-IDT2-Architecting-a-Growth-Mindset-Life", "IDT2", "Architecting a Growth Mindset Life", "Growth mindset", _N),
    ("LIT03", "LIT03-IDT3-Architecting-Emotional-Freedom", "IDT3", "Architecting Emotional Freedom", "Emotional intelligence and composure", _N),
    ("LIT04", "LIT04-IDT4-Architecting-Authentic-Leadership", "IDT4", "Architecting Authentic Leadership", "Authentic leadership", _N),
    ("LIT05", "LIT05-IDT5-Architecting-an-Intentional-Life", "IDT5", "Architecting an Intentional Life", "Intentional living and priorities", _N),
    ("LIT06", "LIT06-IDT6-Architecting-Continuous-Learning", "IDT6", "Architecting Continuous Learning", "Continuous learning", _N),
    ("LIT07", "LIT07-IDT7-Architecting-a-Balanced-Digital-Life", "IDT7", "Architecting a Balanced Digital Life", "Digital balance and focus", _N),
    ("LIT08", "LIT08-IDT8-Architecting-Meaningful-Relationships", "IDT8", "Architecting Meaningful Relationships", "Trust and relationships", _N),
    ("LIT09", "LIT09-IDT9-Architecting-Integrity-Values", "IDT9", "Architecting Integrity & Values", "Integrity and values", _N),
    ("LIT10", "LIT10-IDT10-Architecting-a-Fulfilling-Life", "IDT10", "Architecting a Fulfilling Life", "Fulfilment and sustainable performance", _N),
    ("LIT11", "LIT11-IDT11-Architecting-Inner-Transformation", "IDT11", "Architecting Inner Transformation", "Inner change and self-leadership", _N),
    ("LIT12", "LIT12-IDT12-Architecting-a-Better-World", "IDT12", "Architecting a Better World", "Purpose-led impact", _N),
]

DIMENSIONS = ["Personal", "Professional", "Social", "Academic", "Spiritual"]


def _s(code, short, sector, lime, fs, prefix, a, b, pops, moments, values, setting, quotes, soft):
    return dict(code=code, short=short, sector=sector, lime=lime, folder_sector=fs, prefix=prefix, a=a, b=b,
                segs=pops, events=moments, rule=values, setting=setting, quote_l=sector + " · Leadership",
                quotes=quotes, soft=soft, chans=["the team huddle", "the one-to-one conversation", "the leadership circle"])


SECTORS = {
 "01-LIT01-ENE-energy": _s("OVE", "OmniVerse", "Energy", "sec_energy", "energy", "omniverse", "Michael Reed", "Dr. Leila Haddad",
    ["plant shift supervisors", "trading and commercial managers", "retail station managers"],
    ["a refinery turnaround", "a serious safety near-miss", "an energy-transition restructuring"],
    "the safety-first values and code of conduct", "on the refinery floor, in the trading room and at the retail forecourt",
    ["Lead the shift you would want your family to work on.", "Calm leaders make safe plants.", "Say stop when it is not safe."],
    ("I lead with safety and honesty.", "I see crews who speak up without fear.", "I am grateful for operators who tell the truth.", "Today I will ask one person what worries them.")),
 "02-LIT01-MAT-materials": _s("OMF", "OmniForge", "Materials", "sec_materials", "materials", "omniforge", "Thomas van Dijk", "Rohan Kulkarni",
    ["kiln and quarry shift leads", "dealer sales managers", "plant maintenance engineers"],
    ["a plant acquisition", "a monsoon production slowdown", "a new emissions target"],
    "the zero-harm values and code of conduct", "at the quarry face, in the kiln control room and with dealers on the road",
    ["Strong materials need strong people.", "Zero harm starts with how we talk.", "Lead the plant you would trust."],
    ("I lead with care and steadiness.", "I see plants where people grow.", "I am grateful for teams who keep each other safe.", "Today I will thank one person for speaking up.")),
 "03-LIT01-IND-industrials": _s("OW", "OmniWorks", "Industrials", "sec_industrials", "industrials", "omniworks", "Sofia Laurent", "Ravi Deshpande",
    ["assembly line supervisors", "project and engineering managers", "field service team leads"],
    ["a large project delay", "an export-control audit", "a new factory opening in India"],
    "the quality-first values and code of conduct", "on the assembly line in Germany, at the new plant in Pune and on customer sites",
    ["Build people the way you build machines: with care.", "Quality is a habit of leaders first.", "Promise what your team can deliver."],
    ("I lead with quality and respect.", "I see teams in two countries working as one.", "I am grateful for engineers who say no early.", "Today I will listen before I decide.")),
 "04-LIT01-CD-consumer-discretionary": _s("OVC", "OmniVibe", "Consumer Discretionary", "sec_discretionary", "consumer-discretionary", "omnivibe", "Adrian Tan", "Lin Chen",
    ["store managers", "buying and merchandising leads", "e-commerce squad leads"],
    ["a peak-season surge", "a store closure programme", "a marketplace launch"],
    "the customer-first values and code of conduct", "on the shop floor, in the buying office and in the online squads",
    ["Happy teams make happy customers.", "Lead the store, not just the sales.", "Every season tests who we are."],
    ("I lead with energy and kindness.", "I see stores where people want to stay.", "I am grateful for staff who carry the peak.", "Today I will notice one quiet effort.")),
 "05-LIT01-CS-consumer-staples": _s("ODG", "OmniDaily", "Consumer Staples", "sec_staples", "consumer-staples", "omnidaily", "James Whitfield", "Marcus Reed",
    ["plant and line supervisors", "key account managers", "quality and food-safety leads"],
    ["a product recall", "a retailer price dispute", "a plant automation project"],
    "the consumer-safety values and code of conduct", "on the packing line, in retailer negotiations and in the quality lab",
    ["Every pack carries our name; so does every decision.", "Trust is made daily.", "Lead the line you would buy from."],
    ("I lead with integrity and calm.", "I see safe products and proud teams.", "I am grateful for the people who feed families.", "Today I will name one thing we do well.")),
 "06-LIT01-HC-health-care": _s("OHS", "OmniHealth", "Health Care", "sec_healthcare", "health-care", "omnihealth", "Michael Chen", "Grace Patel",
    ["ward and theatre nurse leaders", "pharmacy and supply managers", "finance and billing team leads"],
    ["a winter patient surge", "a hospital merger", "a serious incident review"],
    "the patient-first values and code of conduct", "on the wards, in the pharmacy and in the billing office",
    ["Care for the carers so they can care.", "Speak up for the patient, always.", "Calm leaders make safer wards."],
    ("I lead with compassion and courage.", "I see wards where staff feel safe to speak.", "I am grateful for nurses and pharmacists.", "Today I will check in on one colleague.")),
 "07-LIT01-FIN-financials": _s("OCF", "OmniCapital", "Financials", "sec_financials", "financials", "omnicapital", "David Morgan", "Arjun Mehta",
    ["branch and relationship managers", "lending operations team leads", "risk and compliance managers"],
    ["a regulator inspection", "a bank acquisition", "a branch network redesign"],
    "the integrity values and code of conduct", "in the branches, the lending centre and the risk office",
    ["Trust is the product; leaders protect it.", "Targets never outrank integrity.", "Say the hard thing early."],
    ("I lead with integrity and fairness.", "I see a bank customers trust.", "I am grateful for colleagues who check each other's work.", "Today I will ask one question I have been avoiding.")),
 "08-LIT01-IT-information-technology": _s("OTS", "OmniTech", "Information Technology", "sec_it", "information-technology", "omnitech", "David Chen", "Ravi Patel",
    ["engineering team leads", "customer success managers", "partner and channel managers"],
    ["a major service outage", "a move to subscription pricing", "a restructuring of product teams"],
    "the trust-and-security values and code of conduct", "in the engineering squads, the customer success team and the partner network",
    ["Ship code, grow people.", "Blameless reviews build brave teams.", "Lead the release, not the blame."],
    ("I lead with curiosity and trust.", "I see teams that learn from every outage.", "I am grateful for engineers who share early.", "Today I will ask what slowed someone down.")),
 "09-LIT01-COM-communication-services": _s("OCN", "OmniConnect", "Communication Services", "sec_communication", "communication-services", "omniconnect", "David Chen", "Marcus Okoro",
    ["network field supervisors", "retail store and contact-centre managers", "content and media producers"],
    ["a network outage", "a network-sharing deal", "a flagship device launch"],
    "the always-connected service values and code of conduct", "on the network towers, in the stores and contact centres and in the content studio",
    ["We connect people; leaders connect teams.", "Listen like the network depends on it.", "Calm voices carry furthest."],
    ("I lead with clarity and warmth.", "I see teams connected as well as our customers.", "I am grateful for field crews and agents.", "Today I will explain one decision clearly.")),
 "10-LIT01-UT-utilities": _s("OGU", "OmniGrid", "Utilities", "sec_utilities", "utilities", "omnigrid", "David Chen", "Priya Shah",
    ["field crew supervisors", "control-room shift managers", "customer service team leads"],
    ["a major storm", "a regulator price review", "a smart meter rollout"],
    "the public-service values and code of conduct", "with field crews, in the control room and on the customer phone lines",
    ["Keep the lights on and the people well.", "Public service is a leadership calling.", "Steady leaders steady the grid."],
    ("I lead with service and steadiness.", "I see crews who come home safe.", "I am grateful for people who work through storms.", "Today I will thank one crew by name.")),
 "11-LIT01-RE-real-estate": _s("OSP", "OmniSpace", "Real Estate", "sec_realestate", "real-estate", "omnispace", "David Chen", "Thomas van Dijk",
    ["site and project managers", "property and leasing managers", "facilities team leads"],
    ["a portfolio acquisition", "a construction delay", "a building-safety review"],
    "the safe-buildings values and code of conduct", "on construction sites, in leasing meetings and with facilities teams",
    ["Build places and people that last.", "A safe site starts with an honest leader.", "Lead like your name is on the building."],
    ("I lead with honesty and patience.", "I see buildings and teams we are proud of.", "I am grateful for site teams who raise risks.", "Today I will walk the site and listen.")),
}

# AI roles are shared by every LIT programme: AI only supports reflection and practice; people decide.
AI_ROLES = [
 ("AI Reflection Companion Owner", "AI Architect", ["owning reflection-prompt rules and limits", "checking samples", "reviewing logs each week"]),
 ("AI Coaching Content Reviewer", "AI Architect", ["reviewing AI-drafted practice ideas", "rejecting weak ones", "reporting patterns"]),
 ("AI Progress Narrative Steward", "AI Architect", ["approving summary rules", "checking wrong summaries", "retiring rules that drift"]),
 ("Responsible AI and Fairness Auditor", "Security Architect", ["testing whether AI advice treats groups unfairly", "reporting findings", "tracking fixes"]),
 ("AI Privacy and Wellbeing Guardian", "Security Architect", ["keeping reflections private", "stopping AI from giving clinical advice", "pausing a use that breaks its limits"]),
 ("AI Governance, Prompt and Skill Lead", "AI Architect", ["keeping approved prompts and skills", "versioning changes", "retiring unused ones"]),
]

PROMPT_KINDS = [
 ("Explain", "Explain in plain words what this practice is for {seg}, and list what it must never do."),
 ("Reflect", "Ask me three short reflection questions about {offer}. Do not judge my answers or tell me what I feel."),
 ("Check", "Check my plan below against {rule}. List anything that conflicts, with the line it affects."),
 ("Summarise", "Summarise my notes below in two short paragraphs for my coach. Say what I did and what I only intend to do."),
 ("Escalate", "List anything in my notes that a person, not an AI, should help with, and why. Do not give advice on it."),
]

VERIFY = ["Reflection journal", "Conversation", "Peer feedback", "Observed practice", "Reflection journal",
          "Peer feedback", "Observed practice", "Conversation", "Portfolio evidence", "Portfolio evidence"]

PHASES = [("1 Discover", "Listening sessions, leadership pulse, purpose of the programme", "Sponsor agreement"),
          ("2 Design", "Learning journey, practices, cohort plan, coaching pairs", "Design review"),
          ("3 Pilot", "One cohort per business unit, feedback, adjustments", "Pilot review"),
          ("4 Practise", "Cohorts at all levels, peer circles, on-the-job experiments", "Midpoint review"),
          ("5 Embed", "Leaders teach leaders, rituals in team routines, recognition", "Embed review"),
          ("6 Sustain", "Annual reflection, alumni circles, refreshed practices", "Annual review")]
PLAN = [("1 Discover", "Listening sessions with each leader population", "Sponsor agreement"),
        ("1 Discover", "Baseline leadership pulse (voluntary, anonymous)", "Sponsor agreement"),
        ("2 Design", "Learning journey across the five life dimensions", "Design review"),
        ("2 Design", "Coaching pairs and peer circles", "Design review"),
        ("2 Design", "Privacy and wellbeing guardrails for reflections and AI use", "Design review"),
        ("3 Pilot", "First cohort in one business unit", "Pilot review"),
        ("3 Pilot", "Pilot feedback and changes", "Pilot review"),
        ("4 Practise", "Cohorts for every leader population", "Midpoint review"),
        ("4 Practise", "On-the-job leadership experiments", "Midpoint review"),
        ("5 Embed", "Leaders-teach-leaders sessions", "Embed review"),
        ("5 Embed", "Team rituals and recognition", "Embed review"),
        ("6 Sustain", "Annual reflection and alumni circle", "Annual review")]
RAID = [("Risk", "Reflections shared beyond the person who wrote them", "High", "Private by default; share only by choice"),
        ("Risk", "The programme is seen as a performance rating tool", "High", "Keep programme evidence out of ratings"),
        ("Risk", "Senior leaders skip the programme they sponsor", "Medium", "Sponsors join the first cohort"),
        ("Risk", "AI tools give advice on personal or health matters", "High", "AI limits and referral to qualified people"),
        ("Assumption", "Leaders can give two hours a month to practice", "Medium", "Agree time with line managers"),
        ("Assumption", "{event0} will not stop the programme", "Medium", "Re-plan cohorts around it"),
        ("Issue", "Shift and field leaders struggle to join classroom sessions", "High", "Short sessions on site and on mobile"),
        ("Dependency", "Trained coaches and peer-circle hosts", "High", "Agree in Design"),
        ("Dependency", "An employee assistance service for anyone who needs more support", "High", "Confirm in Discover"),
        ("Risk", "One group is under-represented in cohorts", "Medium", "Track participation and invite fairly"),
        ("Assumption", "Practices fit {rule}", "Low", "Check in Design"),
        ("Dependency", "Sponsor time at each review", "Medium", "Agree in Discover")]

SUPPORT_NOTE = ("This programme is leadership development. It is not therapy, counselling, medical or financial advice. "
                "Anyone who needs more support is guided to qualified people, such as an employee assistance service.")

# Programme roles shared by LIT02-LIT12; each programme adds three roles of its own (ROLES = BASE_ROLES + its own).
BASE_ROLES = [
 ("Programme Sponsor", "Enterprise Architect", ["setting the reason for the programme", "joining the first cohort", "removing blockers"]),
 ("Leadership Development Lead", "Business Architect", ["designing the learning journey", "choosing practices", "reporting progress"]),
 ("Peer Circle Host", "Domain Architect", ["hosting peer circles", "keeping the space safe", "inviting quieter voices"]),
 ("Line Manager Partner", "Domain Architect", ["making time for practice", "noticing growth", "keeping programme evidence out of ratings"]),
 ("Inclusion Lead", "Business Architect", ["checking who takes part", "making practices fit different cultures", "inviting under-heard voices"]),
 ("Wellbeing Partner", "Security Architect", ["setting wellbeing guardrails", "linking to the employee assistance service", "watching for overload"]),
 ("Learning Experience Designer", "UI-UX Architect", ["making short practice formats", "making them work on shift and on mobile", "testing them with users"]),
 ("Programme Evaluation Analyst", "Data Architect", ["running the voluntary pulse", "keeping results anonymous", "reporting what changed"]),
 ("Executive Mentor", "Enterprise Architect", ["mentoring senior leaders", "sharing their own story", "role-modelling the practice"]),
]
SRC = {
 "ccl": ("Center for Creative Leadership — Leadership articles", "https://www.ccl.org/articles/"),
 "dweck": ("Harvard Business Review — What Having a 'Growth Mindset' Actually Means (Dweck)", "https://hbr.org/2016/01/what-having-a-growth-mindset-actually-means"),
 "goleman": ("Harvard Business Review — What Makes a Leader? (Goleman)", "https://hbr.org/2004/01/what-makes-a-leader"),
 "agility": ("Harvard Business Review — Emotional Agility (David and Congleton)", "https://hbr.org/2013/11/emotional-agility"),
 "auth": ("Harvard Business Review — Discovering Your Authentic Leadership (George et al.)", "https://hbr.org/2007/02/discovering-your-authentic-leadership"),
 "ibarra": ("Harvard Business Review — The Authenticity Paradox (Ibarra)", "https://hbr.org/2015/01/the-authenticity-paradox"),
 "goffee": ("Harvard Business Review — Why Should Anyone Be Led by You? (Goffee and Jones)", "https://hbr.org/2000/09/why-should-anyone-be-led-by-you"),
 "energy": ("Harvard Business Review — Manage Your Energy, Not Your Time (Schwartz and McCarthy)", "https://hbr.org/2007/10/manage-your-energy-not-your-time"),
 "measure": ("Harvard Business Review — How Will You Measure Your Life? (Christensen)", "https://hbr.org/2010/07/how-will-you-measure-your-life"),
 "maketime": ("Harvard Business Review — Make Time for the Work That Matters (Birkinshaw and Cohen)", "https://hbr.org/2013/09/make-time-for-the-work-that-matters"),
 "failure": ("Harvard Business Review — Strategies for Learning from Failure (Edmondson)", "https://hbr.org/2011/04/strategies-for-learning-from-failure"),
 "argyris": ("Harvard Business Review — Teaching Smart People How to Learn (Argyris)", "https://hbr.org/1991/05/teaching-smart-people-how-to-learn"),
 "garvin": ("Harvard Business Review — Is Yours a Learning Organization? (Garvin et al.)", "https://hbr.org/2008/03/is-yours-a-learning-organization"),
 "focused": ("Harvard Business Review — The Focused Leader (Goleman)", "https://hbr.org/2013/12/the-focused-leader"),
 "humane": ("Center for Humane Technology", "https://www.humanetech.com/"),
 "trust": ("Harvard Business Review — The Neuroscience of Trust (Zak)", "https://hbr.org/2017/01/the-neuroscience-of-trust"),
 "social": ("Greater Good Science Center — Social Connection", "https://greatergood.berkeley.edu/topic/social_connection"),
 "purpose": ("Greater Good Science Center — Purpose", "https://greatergood.berkeley.edu/topic/purpose"),
 "ethics": ("Harvard Business Review — Ethical Breakdowns (Bazerman and Tenbrunsel)", "https://hbr.org/2011/04/ethical-breakdowns"),
 "ungc": ("UN Global Compact — The Ten Principles", "https://unglobalcompact.org/what-is-gc/mission/principles"),
 "sustain": ("Harvard Business Review — Creating Sustainable Performance (Spreitzer and Porath)", "https://hbr.org/2012/01/creating-sustainable-performance"),
 "who": ("World Health Organization — Mental health at work", "https://www.who.int/news-room/fact-sheets/detail/mental-health-at-work"),
 "crucible": ("Harvard Business Review — Crucibles of Leadership (Bennis and Thomas)", "https://hbr.org/2002/09/crucibles-of-leadership"),
 "kegan": ("Harvard Business Review — The Real Reason People Won't Change (Kegan and Lahey)", "https://hbr.org/2001/11/the-real-reason-people-wont-change"),
 "sdg": ("United Nations — The 17 Sustainable Development Goals", "https://sdgs.un.org/goals"),
 "shared": ("Harvard Business Review — Creating Shared Value (Porter and Kramer)", "https://hbr.org/2011/01/the-big-idea-creating-shared-value"),
 "wef": ("World Economic Forum — The Future of Jobs Report 2025", "https://www.weforum.org/publications/the-future-of-jobs-report-2025/"),
}
