"""LIT05 · IDT5 Architecting an Intentional Life. Illustrative leadership learning design."""
from lit_content import BASE_ROLES, SRC

CODE = "LIT05"
CR = "INT05"
RG = "Intentional living programme role"
SLUG = "intentional-life"

STAGES = ["What matters most", "Where my time goes", "Choosing priorities", "Saying no well", "Energy, not just time",
          "Focus on the vital few", "Intentional teams", "Boundaries and rest", "Reviewing my choices", "A life by design"]

TEMPLATES = {
 0: ["Name the three things that matter most to you this year, at work and outside it.",
     "Write what you want {seg} to say your leadership made possible this year.",
     "Ask yourself which of your current commitments to {seg2} you would choose again today.",
     "After {event}, check whether what matters most has changed."],
 1: ["Track where your working time goes with {seg} for one week, honestly.",
     "Mark which meetings with {seg2} truly need you.",
     "Notice how much of your week is spent on other people's urgent work.",
     "Compare where your time goes with what you said matters most."],
 2: ["Choose the three priorities for leading {seg} this quarter, and write them down.",
     "Share your priorities with {seg2} so they know what you will say yes and no to.",
     "Drop or delegate one task that no longer fits your priorities.",
     "Check every new request from {seg3} against your three priorities."],
 3: ["Say no to one request from {seg} that does not fit your priorities, and explain why kindly.",
     "Offer an alternative when you say no to {seg2}.",
     "Notice the fear behind saying yes too often.",
     "Thank someone in {seg3} who says no to you clearly."],
 4: ["Notice when in the day you do your best thinking, and protect that time.",
     "Plan short breaks into long shifts or days with {seg}.",
     "Match hard tasks to high-energy times, and admin to low-energy times.",
     "Notice which activities drain or restore you, at work and outside it."],
 5: ["Block time each week for the one task that matters most for {seg}.",
     "Cancel or shorten one recurring meeting with {seg2} that no longer adds value.",
     "Turn off notifications during your focus time.",
     "Finish one important task before starting three urgent ones."],
 6: ["Agree the team's top three priorities with {seg} and stop one low-value activity together.",
     "Help each person in {seg2} name what matters most in their role.",
     "Make it normal in {chan} to ask 'is this a priority?'.",
     "Protect the team's focus during {event} by saying no on their behalf."],
 7: ["Set one clear boundary between work and rest, and keep it for a month.",
     "Respect the rest time of {seg}: no messages after hours unless it is truly urgent under {rule}.",
     "Take your full leave and hand over properly.",
     "Notice when a boundary slips, and reset it without guilt."],
 8: ["Each Friday, spend ten minutes reviewing your week against your priorities.",
     "Each quarter, ask a trusted person whether your choices match what you say matters.",
     "Celebrate one thing you chose not to do.",
     "Adjust your priorities for {seg} when life or work changes."],
 9: ["Write a one-page plan for the life you want in five years, across all five life dimensions.",
     "Choose one habit that moves you towards that life, and start it this week.",
     "Share your intentions with someone who will encourage you.",
     "Each year, review your life plan and rewrite it if it no longer fits."],
}
VIEWS = ["the three things that matter most to them", "where their time really goes", "their three priorities for {seg}",
         "how they say no kindly", "how they manage their energy", "how they protect focus time", "the team's top three priorities",
         "the boundary they keep between work and rest", "their weekly review", "their five-year life plan"]
STAGE_ACTION = ["name what matters most", "track where their time goes", "choose three priorities", "say no kindly",
                "manage their energy", "protect focus time", "agree team priorities", "keep a healthy boundary",
                "review their week", "plan the life they want"]

ROLES = BASE_ROLES + [
 ("Priorities Coach", "Business Architect", ["running one-to-one sessions", "keeping sessions confidential", "referring people for extra support"]),
 ("Ways of Working Lead", "Business Architect", ["setting meeting norms", "agreeing after-hours rules", "removing low-value routines"]),
 ("Workload Analyst", "Data Architect", ["looking at meeting load by team", "keeping data anonymous", "reporting trends"]),
]
USECASES = [
 ("What-Matters Prompter", "Draft", 0, "AI Reflection Companion Owner", "Asks questions that help a leader name what matters most.", "Decide what matters for the leader", "The leader chooses."),
 ("Time Audit Summariser", "Draft", 1, "Priorities Coach", "Summarises a week of time notes the leader shares into patterns.", "Read calendars without consent", "Uses only what the leader shares."),
 ("Priority Filter", "Recommend", 2, "Line Manager Partner", "Checks a new request against the leader's three priorities.", "Accept or refuse requests", "The leader decides."),
 ("Kind No Drafter", "Draft", 3, "AI Coaching Content Reviewer", "Drafts a kind 'no' with an alternative.", "Send messages for the leader", "The leader sends it."),
 ("Energy Pattern Prompter", "Draft", 4, "Wellbeing Partner", "Asks questions about when the leader has most and least energy.", "Give medical advice", "Reflection only."),
 ("Meeting Trim Suggester", "Recommend", 5, "Ways of Working Lead", "Suggests meetings to shorten or stop from a list the team shares.", "Cancel meetings", "The team decides."),
 ("Team Priority Planner", "Recommend", 6, "Leadership Development Lead", "Suggests an agenda for agreeing team priorities.", "Set targets", "The team agrees."),
 ("After-Hours Load Check", "Monitor", 7, "Workload Analyst", "Shows anonymous trends in after-hours messages by team.", "Track individuals", "Team-level trends only."),
 ("Weekly Review Prompter", "Draft", 8, "Peer Circle Host", "Offers five questions for a Friday review.", "Rate the leader", "Reflection only."),
 ("Life Plan Prompter", "Draft", 9, "Executive Mentor", "Offers prompts for a five-year life plan across the five life dimensions.", "Predict a person's future", "Reflection only."),
 ("Fair Workload Check", "Monitor", 6, "Responsible AI and Fairness Auditor", "Checks whether some groups carry more after-hours load.", "Rank people", "Reports patterns, not people."),
 ("Wellbeing Boundary Guard", "Monitor", 7, "AI Privacy and Wellbeing Guardian", "Spots signs of overload in a reflection and points to qualified help.", "Give therapy or medical advice", "Refers to people."),
]
BENEFIT = ["the leader knows what matters most", "time is seen honestly", "priorities are clear and shared", "no is said kindly and clearly",
           "energy is used well", "the vital few get done", "the team focuses on what matters", "rest is protected",
           "choices are reviewed and adjusted", "life is lived by design, not by default"]

OFFERS = ["the three priorities", "the kind no", "the Friday review"]
TENSION = ("{a} wants every leader available on every channel at all hours during {event0}; "
           "{b} says {seg0} are exhausted, the important work is being crowded out, and leaders need clear priorities and protected rest.")
SCOPE = "Intentional living and priorities for {seg0}, {seg1} and {seg2}: what matters most, time, energy, focus and boundaries, linked to {rule}."
SOFT = {}
Q = ["Decide what matters, then defend it.", "A kind no protects a good yes.", "Manage energy, not just time.", "Rest is part of the work."]
PRACTICES = [
 ("Three priorities", "Three priorities per quarter, written and shared", "core", "Core practice", "Check every request against them.", "People know what the leader will say yes to."),
 ("Time audit", "One honest week of where time goes", "core", "Core practice", "Private to the leader.", "Leader drops or delegates one task."),
 ("The kind no", "Say no with a reason and an alternative", "core", "Core practice", "One a week.", "Fewer low-value commitments."),
 ("Focus time", "Protected time for the most important task", "core", "Core practice", "Notifications off; agreed with the team.", "Important work gets finished."),
 ("Friday review", "Ten minutes reviewing the week", "core", "Core practice", "Five simple questions.", "Priorities adjusted each month."),
 ("Energy mapping", "Notice when energy is high and low", "opt", "Optional", "Match tasks to energy.", "Leaders report better days."),
 ("Life plan", "One page across the five life dimensions", "opt", "Optional", "Private; shared only by choice.", "Leader starts one supporting habit."),
 ("After-hours rules", "Agreed rules for messages outside hours", "care", "Needs care", "Urgent safety work under {rule} is always allowed.", "After-hours messages drop."),
 ("Workload data", "Looking at meeting and message load", "care", "Needs care", "Team-level only; never to judge individuals.", "Data used to fix load, not blame."),
 ("AI reflection prompts", "AI offers questions, never decisions", "care", "Needs care", "Private by default; no health advice.", "AI use is logged and reviewed."),
 ("Always-on availability", "The programme does not ask leaders to be always on", "limit", "Limit noted", "Cover rotas instead.", "Leaders take full leave."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [SRC["energy"], SRC["measure"], SRC["maketime"], SRC["ccl"]]

NARR = dict(
 topic="intentional living and priorities",
 hero_p="From busy to intentional: a leadership programme that helps {seg0}, {seg1} and {seg2} choose what matters most, protect focus and rest, and lead by design rather than by default, at the same fictional enterprise as the other series.",
 card2=("From busy to intentional", "Ten stages from what matters most to a life by design."),
 story_title="The Leader Who Was Always On",
 story_choose="Ask every leader to be available at all hours, let each leader switch off whenever they like, or agree clear priorities, a cover rota for urgent work and protected rest?",
 story_reveal="During {event0}, leaders answer messages at midnight and the important work slips. With the third way, {a} agrees three priorities with every team and a cover rota for anything urgent under {rule}. {b} makes sure leaders take their rest. The vital work gets done, and fewer people are exhausted.",
 story_counter="A full calendar is not proof of good leadership; it may only show that nobody chose what not to do.",
 arch_lead="The programme starts with what matters most, then makes time visible, sets priorities and the kind no, then energy, focus, team priorities and boundaries, with regular reviews towards a life by design.",
 flow=[("Matter", "What counts"), ("See", "Time audit"), ("Choose", "Three priorities"), ("No", "Said kindly"), ("Focus", "Vital few"), ("Rest", "Boundaries"), ("Review", "Adjust")],
 dims=["What matters most in your own life.", "Leading {seg0} with clear priorities and focus.", "Time for family, friends and community.",
       "Making time to learn.", "Living by intention and meaning (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors model rest and priorities"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Private by default; shared only by choice"),
         ("Meeting and message norms", "Ways of working lead", "Urgent safety work always allowed"),
         ("Workload data", "Workload analyst", "Team-level, anonymous"),
         ("AI coaching aids", "AI governance lead", "AI asks questions; people decide")],
 arch_note="Being available and being effective are different things. Cover rotas handle the urgent; priorities protect the important.",
 levels=["Name what matters most and track where your time really goes.",
         "Agree team priorities, say no kindly and protect focus time.",
         "Change meeting and message norms across teams, with protected rest.",
         "Design an intentional-living programme for the enterprise, with norms, guardrails, measures and a story."],
 next=[("Pre-Foundation", "Write the three things that matter most to you."),
       ("Foundation", "Track one honest week of where your time goes."),
       ("Essentials", "Agree three priorities with your team and stop one activity."),
       ("Advanced", "Change one meeting or message norm across several teams."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, norms, guardrails, measures and story. No change is claimed merely by completing a lesson.")],
 biz="Leaders who choose priorities and protect rest get the important work done and keep their teams well. The programme asks for honest time audits and new norms; it does not promise a number.",
 quote_t=["Choose.", "Focus.", "Say no kindly.", "Rest.", "Review."],
 utility=[("priority-fit-check", "Check a new request against the leader's three priorities."),
          ("after-hours-rule-check", "Check a planned message against the team's after-hours rule."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: the midnight message", "A senior leader sends non-urgent messages at midnight. Talk through how a peer raises it."),
        ("Leadership moment: everything is a priority", "A team has twelve priorities. Talk through how the leader gets to three."),
        ("Leadership moment: AI over-plans", "An AI aid fills every free hour with tasks. Talk through how the leader and the AI owner respond.")],
 search_ph="e.g. priorities, focus, rest",
)
HUB_QUOTES = ["Eleven sectors, one choice: decide what matters.", "Context changes by industry; priorities travel.", "Learn from every sector and copy none blindly.",
              "A kind no protects a good yes.", "Compare cases to sharpen your own judgement.", "Every sector needs leaders who rest.", "Live by design, not by default."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there protect what matters.", "I choose what matters most.",
              "I see rested, focused leaders in every sector.", "I am grateful for the people who make my rest possible.")
