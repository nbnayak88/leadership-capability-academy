"""LIT07 · IDT7 Architecting a Balanced Digital Life. Illustrative leadership learning design."""
from lit_content import BASE_ROLES, SRC

CODE = "LIT07"
CR = "DIG07"
RG = "Digital balance programme role"
SLUG = "balanced-digital-life"

STAGES = ["Noticing my digital habits", "Attention and focus", "Notifications and interruptions", "Meetings and messages",
          "Being present with people", "Digital boundaries", "Using AI wisely", "Digital wellbeing for the team",
          "Digital role model", "A balanced digital life"]

TEMPLATES = {
 0: ["Notice how often you check your phone in a working day with {seg}, without judging it.",
     "Write which apps give you energy and which drain it.",
     "Ask {seg2} how your digital habits affect them.",
     "After {event}, notice how your screen time changed and how you felt."],
 1: ["Work for one focused hour a day with no messages or alerts.",
     "Notice how long it takes you to refocus after an interruption.",
     "Plan deep work for {seg} at the time of day you focus best.",
     "Close tabs and apps you do not need for the task in front of you."],
 2: ["Turn off all non-essential notifications for one week.",
     "Agree with {seg2} which alerts are truly urgent under {rule}.",
     "Batch email and chat into set times of the day.",
     "Keep safety-critical alerts on and everything else under your control."],
 3: ["Replace one recurring meeting with {seg} with a short written update.",
     "Write messages that are short and clear so {seg2} do not need to reply.",
     "Agree in {chan} which channel is used for what.",
     "Cut one group chat or mailing list you no longer need."],
 4: ["Put your phone away in one-to-one conversations with {seg}.",
     "Make eye contact and listen fully in one meeting a day.",
     "Hold one walking or standing meeting without screens.",
     "Notice when you are physically present but mentally elsewhere with {seg3}."],
 5: ["Set one daily time when work devices go off.",
     "Keep phones out of the bedroom for a month.",
     "Respect the digital rest time of {seg} after hours.",
     "Take one screen-free day a week, if your role allows."],
 6: ["Use AI tools to save time on drafts, and always check the result yourself.",
     "Never paste private or confidential information about {seg} into AI tools that are not approved.",
     "Tell {seg2} when AI helped with something you share.",
     "Notice when AI makes you think less, and choose when to do the thinking yourself."],
 7: ["Talk with {seg} about digital overload, without blame.",
     "Agree team norms for replies, channels and quiet hours.",
     "Make sure field and shift workers in {seg3} are not left out by digital-only tools.",
     "Notice who seems always online in {seg2}, and check in privately."],
 8: ["Model good digital habits in front of {seg}: present, focused, offline when resting.",
     "Share one digital habit you changed and how it helped.",
     "Avoid sending non-urgent messages outside hours, even if they wait in the outbox.",
     "Ask {seg3} for honest feedback on your digital behaviour."],
 9: ["Write a personal digital charter: what technology is for in your life.",
     "Review your digital habits each quarter.",
     "Help someone outside work build healthier digital habits.",
     "Each year, choose one digital habit to keep, one to change and one to stop."],
}
VIEWS = ["their digital habits", "their focused hour", "which alerts they keep and why", "the team's channel rules",
         "how they stay present with {seg}", "their daily digital boundary", "how they use AI wisely", "the team's digital norms",
         "the digital example they set", "their personal digital charter"]
STAGE_ACTION = ["notice their digital habits", "protect a focused hour", "cut non-essential alerts", "simplify meetings and messages",
                "be present without devices", "keep a digital boundary", "use AI wisely", "agree team digital norms",
                "model good digital habits", "write a digital charter"]

ROLES = BASE_ROLES + [
 ("Digital Wellbeing Coach", "Business Architect", ["running one-to-one sessions", "keeping sessions confidential", "referring people for extra support"]),
 ("Collaboration Tools Owner", "Technology Architect", ["setting channel rules", "configuring quiet hours", "keeping safety alerts on"]),
 ("Responsible AI Use Lead", "AI Architect", ["setting rules for AI at work", "explaining what data must never go into AI", "checking AI use"]),
]
USECASES = [
 ("Habit Reflection Prompter", "Draft", 0, "AI Reflection Companion Owner", "Asks questions about digital habits the leader wants to look at.", "Track device use without consent", "Uses only what the leader shares."),
 ("Focus Block Planner", "Recommend", 1, "Digital Wellbeing Coach", "Suggests focus blocks in a week the leader describes.", "Change calendars", "The leader decides."),
 ("Alert Triage Helper", "Recommend", 2, "Collaboration Tools Owner", "Helps sort alerts into urgent, batchable and unneeded.", "Turn off safety alerts", "Safety alerts always stay on."),
 ("Short Message Rewriter", "Draft", 3, "AI Coaching Content Reviewer", "Rewrites a message to be shorter and clearer.", "Send messages for the leader", "The leader sends it."),
 ("Channel Rules Drafter", "Draft", 3, "Leadership Development Lead", "Drafts team rules on which channel is used for what.", "Impose rules", "The team agrees."),
 ("Presence Reflection Prompter", "Draft", 4, "Peer Circle Host", "Offers prompts about being present in conversations.", "Rate the leader", "Reflection only."),
 ("AI Use Checker", "Monitor", 6, "Responsible AI Use Lead", "Checks a planned AI use against the rules on private and confidential data.", "Approve AI use", "Flags risks; people decide."),
 ("Quiet Hours Load Check", "Monitor", 7, "Programme Evaluation Analyst", "Shows team-level trends in after-hours messages.", "Track individuals", "Team-level only."),
 ("Digital Inclusion Check", "Monitor", 7, "Responsible AI and Fairness Auditor", "Checks whether field and shift workers are left out by digital-only tools.", "Rank people", "Reports patterns, not people."),
 ("Charter Prompter", "Draft", 9, "Executive Mentor", "Offers prompts for a personal digital charter.", "Decide for the leader", "Reflection only."),
 ("Progress Narrative Drafter", "Draft", 8, "AI Progress Narrative Steward", "Drafts an anonymous summary of digital habits the cohort changed.", "Name individuals", "Anonymous by default."),
 ("Wellbeing Boundary Guard", "Monitor", 5, "AI Privacy and Wellbeing Guardian", "Spots signs of distress or compulsive use in a reflection and points to qualified help.", "Give therapy or medical advice", "Refers to people."),
]
BENEFIT = ["the leader sees their digital habits clearly", "deep work gets protected time", "interruptions drop",
           "messages and meetings get simpler", "people get the leader's full attention", "rest is free of screens",
           "AI saves time without risking privacy or thinking", "the team shares healthy digital norms",
           "others copy good digital habits", "technology serves a balanced life"]

OFFERS = ["the focused hour", "the team channel rules", "the digital boundary"]
TENSION = ("{a} wants every leader to answer messages within ten minutes, day and night, during {event0}; "
           "{b} says {seg0} are drowning in alerts, missing the ones that matter, and need clear channels and real time off.")
SCOPE = "Digital balance for {seg0}, {seg1} and {seg2}: attention, notifications, messages, presence, boundaries and wise AI use, linked to {rule}."
SOFT = {}
Q = ["Own your attention.", "Fewer alerts, better focus.", "Be where your feet are.", "AI helps; you decide."]
PRACTICES = [
 ("Focused hour", "One hour a day without alerts", "core", "Core practice", "Same time each day.", "Important work gets finished."),
 ("Alert triage", "Urgent, batch or off", "core", "Core practice", "Safety alerts under {rule} always stay on.", "Fewer interruptions reported."),
 ("Channel rules", "Agreed use of chat, email and calls", "core", "Core practice", "Written by the team.", "Fewer duplicate messages."),
 ("Phone-free conversations", "Devices away in one-to-ones", "core", "Core practice", "Leader goes first.", "People say they feel heard."),
 ("Wise AI use", "Check AI output; never share private data", "core", "Core practice", "Follow the company AI rules.", "No private data in unapproved tools."),
 ("Screen-free day", "One day a week offline", "opt", "Optional", "Where the role allows.", "Leaders report better rest."),
 ("Personal digital charter", "What technology is for in your life", "opt", "Optional", "Private; shared only by choice.", "One habit changed."),
 ("Message and screen data", "Looking at after-hours or screen-time data", "care", "Needs care", "Team-level only; never to monitor individuals.", "Data used to fix norms, not blame."),
 ("Compulsive use", "When digital habits feel out of control", "care", "Needs care", "Point to qualified help; leaders do not diagnose.", "People know where help is."),
 ("Digital inclusion", "Field and shift workers without desk tools", "care", "Needs care", "Offer non-digital options too.", "Nobody is left out."),
 ("Device monitoring", "The programme never monitors personal devices", "limit", "Limit noted", "Self-reported habits only.", "Trust in the programme stays high."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [SRC["focused"], SRC["humane"], SRC["energy"], SRC["ccl"]]

NARR = dict(
 topic="digital balance and focus",
 hero_p="From always on to intentionally connected: a leadership programme that helps {seg0}, {seg1} and {seg2} own their attention, simplify messages, stay present with people and use AI wisely, at the same fictional enterprise as the other series.",
 card2=("From always on to intentionally connected", "Ten stages from noticing habits to a balanced digital life."),
 story_title="The Alert That Got Lost",
 story_choose="Demand ten-minute replies to every message, ban phones at work, or agree clear channels, keep safety alerts loud and turn the rest down?",
 story_reveal="During {event0}, an important alert is missed because it arrived among hundreds of routine messages. With the third way, {b} helps the team agree which alerts are urgent under {rule} and which can wait. {a} sees that fewer, clearer messages make people faster when it matters.",
 story_counter="Fast replies to everything are not the same as good responses to what matters.",
 arch_lead="The programme starts with honest noticing, then attention, alerts and messages, then presence with people and healthy boundaries, then wise AI use, team norms and the leader's example.",
 flow=[("Notice", "Habits"), ("Focus", "Attention"), ("Alerts", "Urgent only"), ("Messages", "Clear channels"), ("Present", "With people"), ("AI", "Used wisely"), ("Balance", "For life")],
 dims=["Your own attention, sleep and screen habits.", "Leading {seg0} with clear channels and focus.", "Being present with family, friends and colleagues.",
       "Learning to use digital and AI tools wisely.", "Stillness and reflection away from screens (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors model offline rest"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Self-reported; never monitored"),
         ("Channels and quiet hours", "Collaboration tools owner", "Safety alerts always on"),
         ("AI at work", "Responsible AI use lead", "No private data in unapproved tools"),
         ("AI coaching aids", "AI governance lead", "AI asks questions; people decide")],
 arch_note="Being reachable and being responsive are different things. Keep safety alerts loud and turn the rest down.",
 levels=["Notice your digital habits and protect one focused hour a day.",
         "Agree team channel rules and quiet hours, and stay present in conversations.",
         "Change digital norms across teams, including wise AI use and digital inclusion.",
         "Design a digital balance programme for the enterprise, with norms, guardrails, measures and a story."],
 next=[("Pre-Foundation", "Notice how often you check your phone for one day."),
       ("Foundation", "Protect one focused hour a day for two weeks."),
       ("Essentials", "Agree channel rules and quiet hours with your team."),
       ("Advanced", "Change one digital norm across several teams."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, norms, guardrails, measures and story. No change is claimed merely by completing a lesson.")],
 biz="Leaders who protect attention make better decisions and miss fewer important signals; teams with clear digital norms waste less time. The programme asks for new habits and team agreements; it does not promise a number.",
 quote_t=["Own your attention.", "Turn it down.", "Be present.", "Use AI wisely.", "Rest offline."],
 utility=[("safety-alert-check", "Check a notification change keeps every safety-critical alert on."),
          ("private-data-ai-check", "Check a planned AI prompt contains no private or confidential data."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: the midnight ping", "A leader expects instant replies at night. Talk through how the team raises it."),
        ("Leadership moment: private data in AI", "Someone pastes a colleague's personal details into a public AI tool. Talk through what the leader does."),
        ("Leadership moment: AI monitors", "Someone proposes using AI to monitor screen time. Talk through why the programme says no.")],
 search_ph="e.g. focus, alerts, AI",
)
HUB_QUOTES = ["Eleven sectors, one habit: own your attention.", "Context changes by industry; focus travels.", "Learn from every sector and copy none blindly.",
              "Fewer alerts, better focus.", "Compare cases to sharpen your own judgement.", "Every sector needs leaders who are present.", "Be where your feet are."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there manage digital overload.", "I own my attention.",
              "I see present, focused leaders in every sector.", "I am grateful for the people who have my full attention.")
