"""LIT10 · IDT10 Architecting a Fulfilling Life. Illustrative leadership learning design."""
from lit_content import BASE_ROLES, SRC

CODE = "LIT10"
CR = "FUL10"
RG = "Fulfilment programme role"
SLUG = "fulfilling-life"

STAGES = ["What fulfils me", "Energy and recovery", "Meaningful work", "Strengths at work", "Progress and small wins",
          "Health and rest", "Life beyond work", "Sustainable pace for the team", "Fulfilment role model", "A fulfilling life"]

TEMPLATES = {
 0: ["Write the moments in the last month with {seg} when you felt most alive at work.",
     "Notice what drains you and what fills you up.",
     "Ask {seg2} what makes their work feel worthwhile.",
     "After {event}, write what felt meaningful and what felt empty."],
 1: ["Notice your energy across a working day and plan hard work for your best hours.",
     "Take short breaks between meetings with {seg}.",
     "Plan real recovery after {event}, not just more work.",
     "Notice early signs that you are running on empty."],
 2: ["Link one task each week to the people it helps among {seg}.",
     "Share a real story of impact with {seg2} in {chan}.",
     "Remove one task from your week that adds no value.",
     "Ask {seg3} which part of their work they would miss most."],
 3: ["Name your top three strengths and use one more often this month.",
     "Help someone in {seg} find and use a strength.",
     "Match one task in {seg2} to a person's strength.",
     "Notice when you push people to fix weaknesses instead of using strengths."],
 4: ["Write one small win each day.",
     "Celebrate progress with {seg}, not only finished goals.",
     "Break a big goal for {seg2} into steps people can see.",
     "After {event}, name what the team achieved together."],
 5: ["Protect sleep, movement and meals in a busy week, as far as your life allows.",
     "Take your full leave and switch off.",
     "Respect the rest time of {seg} after {event}.",
     "Point people to qualified help when health concerns come up; do not advise."],
 6: ["Keep time each week for one interest outside work.",
     "Be fully present at one family or friends event a week.",
     "Notice which life dimension you neglect, and give it time.",
     "Talk with {seg} about life beyond work, if they want to."],
 7: ["Check whether workloads for {seg} are sustainable, and act if they are not.",
     "Plan recovery time for {seg2} after {event}.",
     "Agree team norms that protect rest under {rule}.",
     "Notice who in {seg3} never takes leave, and check in privately."],
 8: ["Show {seg} that a fulfilled leader rests, learns and has a life outside work.",
     "Share one way you protect your energy.",
     "Talk openly about pace and limits, without oversharing.",
     "Ask {seg3} what you do that helps or hurts their wellbeing."],
 9: ["Write what a fulfilling life means for you, in all five dimensions.",
     "Review it each quarter and adjust.",
     "Help someone else think about their own fulfilment.",
     "Each year, choose one change that makes your life more fulfilling."],
}
VIEWS = ["what fulfils them", "how they manage energy and recovery", "how they link work to impact", "how they use strengths",
         "how they celebrate progress", "how they protect rest", "their life beyond work", "how they keep a sustainable team pace",
         "the example they set", "their picture of a fulfilling life"]
STAGE_ACTION = ["name what fulfils them", "plan energy and recovery", "link work to impact", "use their strengths more",
                "celebrate small wins", "protect rest", "give time to life beyond work", "keep a sustainable team pace",
                "model a fulfilled life", "write their fulfilment picture"]

ROLES = BASE_ROLES + [
 ("Fulfilment Coach", "Business Architect", ["running one-to-one sessions", "keeping sessions confidential", "referring people for extra support"]),
 ("Workload Analyst", "Data Architect", ["looking at team-level workload", "keeping data anonymous", "flagging unsustainable pace"]),
 ("Strengths Facilitator", "Business Architect", ["running strengths sessions", "matching tasks to strengths", "avoiding labels"]),
]
USECASES = [
 ("Fulfilment Reflection Prompter", "Draft", 0, "AI Reflection Companion Owner", "Asks questions about what fills and drains the leader.", "Diagnose burnout", "Reflection only."),
 ("Energy Planner", "Recommend", 1, "Fulfilment Coach", "Suggests how to plan a week around energy and breaks.", "Change calendars", "The leader decides."),
 ("Impact Story Helper", "Draft", 2, "AI Coaching Content Reviewer", "Helps write a short, true impact story.", "Invent stories", "Real stories only."),
 ("Strengths Conversation Prompter", "Draft", 3, "Strengths Facilitator", "Offers questions for a strengths conversation.", "Label people", "No fixed labels."),
 ("Small Wins Journal", "Draft", 4, "Peer Circle Host", "Prompts a daily small-wins note.", "Score wins", "Private by default."),
 ("Rest Boundary Prompter", "Draft", 5, "Wellbeing Partner", "Offers prompts for protecting rest.", "Give medical advice", "Points to qualified help."),
 ("Life Dimensions Check", "Recommend", 6, "Executive Mentor", "Helps the leader spot a neglected life dimension.", "Judge personal choices", "The leader decides."),
 ("Workload Trend Summariser", "Monitor", 7, "Workload Analyst", "Shows team-level workload and leave trends.", "Track individuals", "Team-level only."),
 ("Fair Workload Check", "Monitor", 7, "Responsible AI and Fairness Auditor", "Checks whether heavy workload falls unfairly on one group.", "Rank people", "Reports patterns, not people."),
 ("Progress Narrative Drafter", "Draft", 8, "AI Progress Narrative Steward", "Drafts an anonymous summary of changes the cohort made.", "Name individuals", "Anonymous by default."),
 ("Fulfilment Picture Prompter", "Draft", 9, "Leadership Development Lead", "Offers prompts for a fulfilment picture across five dimensions.", "Decide for the leader", "Reflection only."),
 ("Wellbeing Boundary Guard", "Monitor", 5, "AI Privacy and Wellbeing Guardian", "Spots signs of exhaustion or distress and points to qualified help.", "Give therapy or medical advice", "Refers to people."),
]
BENEFIT = ["the leader knows what fulfils them", "energy lasts through the week", "work feels meaningful", "strengths are used",
           "progress is noticed", "rest is protected", "life beyond work gets time", "team pace is sustainable",
           "others copy healthy habits", "the leader lives a fulfilling life"]

OFFERS = ["the energy plan", "the small-wins habit", "the sustainable team pace"]
TENSION = ("{a} wants leaders to push harder and skip leave until {event0} is over; "
           "{b} says {seg0} are already exhausted, that exhausted people make unsafe and poor decisions, and that pace must be sustainable.")
SCOPE = "Fulfilment and sustainable performance for {seg0}, {seg1} and {seg2}: energy, meaning, strengths, progress, rest and life beyond work, linked to {rule}."
SOFT = {}
Q = ["Sustainable beats heroic.", "Rest is part of the work.", "Notice small wins.", "Use your strengths."]
PRACTICES = [
 ("Energy plan", "Hard work in best hours; real breaks", "core", "Core practice", "Plan the week around energy.", "Leaders report more energy."),
 ("Small wins", "A daily note of progress", "core", "Core practice", "Celebrate progress, not only results.", "Teams see progress."),
 ("Impact link", "Link tasks to the people they help", "core", "Core practice", "Use real stories.", "Work feels meaningful."),
 ("Strengths use", "Use a strength more often", "core", "Core practice", "Match tasks to strengths.", "People do more of what they do well."),
 ("Sustainable pace", "Workload and rest checked after peaks", "core", "Core practice", "Plan recovery under {rule}.", "Leave is taken."),
 ("Life beyond work", "Time for one interest outside work", "opt", "Optional", "Private.", "Leader reports better balance."),
 ("Fulfilment picture", "Five-dimension picture of a fulfilling life", "opt", "Optional", "Shared only by choice.", "One change made."),
 ("Exhaustion and health", "Signs of burnout or illness", "care", "Needs care", "Point to qualified help; leaders do not diagnose.", "People know where help is."),
 ("Workload data", "Team-level workload and leave", "care", "Needs care", "Never used to judge individuals.", "Pace fixed, not blamed."),
 ("AI reflection prompts", "AI offers questions only", "care", "Needs care", "Never gives health advice.", "AI use is logged and reviewed."),
 ("Heroic overwork", "The programme never praises endless overwork", "limit", "Limit noted", "Praise sustainable results.", "No hero stories of skipped leave."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [SRC["sustain"], SRC["measure"], SRC["who"], SRC["purpose"]]

NARR = dict(
 topic="fulfilment and sustainable performance",
 hero_p="From running on empty to sustainable performance: a leadership programme that helps {seg0}, {seg1} and {seg2} manage energy, find meaning, use strengths and protect rest, at the same fictional enterprise as the other series.",
 card2=("From running on empty to sustainable performance", "Ten stages from what fulfils me to a fulfilling life."),
 story_title="The Hero Who Burned Out",
 story_choose="Push harder and praise people who skip leave, slow everything down, or keep the goal and plan a sustainable pace with real recovery after the peak?",
 story_reveal="During {event0}, the leader everyone calls a hero quietly runs out of energy and makes a costly mistake. With the third way, {b} plans the peak with breaks and recovery, and {a} keeps the goal. The work gets done, nobody is praised for skipping leave, and the team recovers afterwards.",
 story_counter="A team that always works through the night is not committed; it is being used up.",
 arch_lead="The programme starts with what fulfils the leader, then energy, meaning and strengths, then progress and rest, then life beyond work, a sustainable team pace and the leader's example.",
 flow=[("Fulfil", "What matters"), ("Energy", "Recover"), ("Meaning", "Impact"), ("Strengths", "Use them"), ("Progress", "Small wins"), ("Rest", "Protect it"), ("Life", "Fulfilling")],
 dims=["Energy, rest and what fulfils you.", "Leading {seg0} at a sustainable pace.", "Family, friends and community time.",
       "Growing strengths and interests.", "Meaning, gratitude and inner peace (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors take their leave"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Private by default"),
         ("Workload view", "Workload analyst", "Team-level only"),
         ("Wellbeing", "Wellbeing partner", "Qualified help for health concerns"),
         ("AI coaching aids", "AI governance lead", "AI never gives health advice")],
 arch_note="A fulfilling life is not the same as wellbeing treatment. The programme builds habits; health concerns go to qualified help.",
 levels=["Name what fulfils you, plan your energy and keep a small-wins note.",
         "Keep a sustainable pace in your team, with recovery after peaks and strengths in use.",
         "Change workload norms across teams so pace stays sustainable.",
         "Design a fulfilment and sustainable performance programme for the enterprise, with guardrails, measures and a story."],
 next=[("Pre-Foundation", "Write one moment this month when you felt fulfilled at work."),
       ("Foundation", "Plan your week around energy for two weeks."),
       ("Essentials", "Plan recovery for your team after the next peak."),
       ("Advanced", "Review workload across teams and fix one unsustainable pattern."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, guardrails, measures and story. No change is claimed merely by completing a lesson.")],
 biz="Exhausted people make more mistakes and leave sooner; teams with a sustainable pace perform well for longer. The programme asks for planned recovery and changed norms; it does not promise a number.",
 quote_t=["Sustainable beats heroic.", "Rest.", "Use strengths.", "Notice wins.", "Live fully."],
 utility=[("recovery-plan-check", "Check a peak period plan includes breaks and recovery time."),
          ("team-level-data-check", "Check workload data is shown only at team level."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: the hero story", "Someone is praised for skipping leave. Talk through how the leader changes the story."),
        ("Leadership moment: signs of exhaustion", "A team member looks exhausted. Talk through how the leader checks in and points to help."),
        ("Leadership moment: AI health advice", "An AI aid suggests a health treatment. Talk through why the programme stops it.")],
 search_ph="e.g. energy, rest, strengths",
)
HUB_QUOTES = ["Eleven sectors, one truth: sustainable beats heroic.", "Context changes by industry; energy matters everywhere.", "Learn from every sector and copy none blindly.",
              "Rest is part of the work.", "Compare cases to sharpen your own judgement.", "Every sector needs leaders who last.", "Notice small wins."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there keep a sustainable pace.", "I lead at a pace I can sustain.",
              "I see fulfilled, rested leaders in every sector.", "I am grateful for the people who remind me to rest.")
