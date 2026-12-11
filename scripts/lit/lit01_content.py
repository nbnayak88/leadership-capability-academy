"""LIT01 · IDT1 Architecting My Purpose & Identity. Illustrative leadership learning design."""

CODE = "LIT01"
CR = "PUR01"
RG = "Purpose programme role"
SLUG = "purpose-identity"

STAGES = ["Why I lead", "Story and roots", "Values in action", "Strengths and blind spots", "Identity at work",
          "Purpose with the team", "Purpose in hard moments", "Living it daily", "Growing others' purpose", "Legacy and renewal"]

TEMPLATES = {
 0: ["Write one sentence on why you lead {seg}, in your own words, and test it on one person you trust.",
     "Name the moment you first chose to lead, and what it taught you about leading {seg2}.",
     "List what you would still do as a leader of {seg3} if nobody ever thanked you for it.",
     "Revisit your 'why I lead' sentence after {event} and change it if it no longer rings true."],
 1: ["Tell your leadership story in three minutes: where you come from, what shaped you and what you stand for.",
     "Name two people who shaped how you lead {seg2}, and what you took from each.",
     "Share one part of your story with {seg3} in {chan} that helps them understand how you lead.",
     "Notice which parts of your story you leave out at work, and decide calmly whether to keep doing so."],
 2: ["Choose three personal values and show how each one fits {rule}.",
     "Write down one decision this month where a value guided you with {seg2}, and one where it did not.",
     "Ask a colleague in {seg3} which of your values they actually see in your behaviour.",
     "Agree with yourself what you will do when a target pushes against one of your values."],
 3: ["Name three strengths you bring to {seg} and ask two people for real examples of each.",
     "Ask for honest feedback on one blind spot from someone in {seg2}, and thank them for it.",
     "Notice when a strength turns into a weakness under pressure with {seg3}.",
     "Pick one strength to lend to another team this quarter."],
 4: ["Describe who you are at work beyond your job title, in a way {seg} would recognise.",
     "Notice where you act like someone else at work with {seg2}, and what it costs you.",
     "Decide which parts of your identity you want {seg3} to know, and share them by choice.",
     "Hold your role and your identity apart, so a change in title after {event} does not shake who you are."],
 5: ["Run a team conversation in {chan} on why the work of {seg} matters, and listen more than you speak.",
     "Help each person in {seg2} link their own reasons for working to the team's purpose.",
     "Write a team purpose with {seg3} that people would say in their own words.",
     "Check every quarter that the team purpose still fits what {seg} really does."],
 6: ["Use your purpose to make one hard call with {seg} during {event}, and explain your reasons.",
     "Notice how you react when your purpose is questioned by {seg2}, and stay curious.",
     "Say no to one request from {seg3} that conflicts with {rule}, and say why.",
     "After a hard moment, reflect on what your purpose asked of you and what you learned."],
 7: ["Start each week with one action that shows your purpose to {seg}.",
     "Build a short daily habit (five minutes) that reconnects you with why you lead.",
     "Let {seg3} see your purpose in how you spend your time, not only in what you say.",
     "Keep a simple journal of purpose moments for a month, and read it back."],
 8: ["Ask each person you lead in {seg} what gives their work meaning, and write it down with their permission.",
     "Coach one person in {seg2} to write their own 'why I work' sentence.",
     "Make room in {chan} for people in {seg3} to share their stories by choice.",
     "Notice whose purpose is not heard in {seg}, and invite them in."],
 9: ["Write what you want people in {seg} to say about your leadership in five years.",
     "Choose one thing you will hand on to the next leader of {seg2}.",
     "Renew your purpose once a year, and share what changed with someone you trust.",
     "Decide what you will stop doing so that your purpose has room to grow."],
}
VIEWS = ["their 'why I lead' sentence for {seg}", "their leadership story", "their three values and how they fit {rule}",
         "their strengths and one blind spot", "who they are beyond their title", "the team purpose of {seg2}",
         "how purpose guided one hard call", "their daily purpose habit", "what gives meaning to the people in {seg}",
         "the legacy they want to leave"]
STAGE_ACTION = ["share why they lead", "tell their leadership story", "show their values in a decision", "ask for feedback on a blind spot",
                "describe who they are beyond their title", "run a purpose conversation", "explain a hard call through purpose",
                "keep a daily purpose habit", "coach someone to find their purpose", "renew their purpose"]

ROLES = [
 ("Programme Sponsor", "Enterprise Architect", ["setting the reason for the programme", "joining the first cohort", "removing blockers"]),
 ("Leadership Development Lead", "Business Architect", ["designing the learning journey", "choosing practices", "reporting progress"]),
 ("Purpose Coach", "Business Architect", ["running one-to-one sessions", "keeping sessions confidential", "referring people for extra support"]),
 ("Peer Circle Host", "Domain Architect", ["hosting peer circles", "keeping the space safe", "inviting quieter voices"]),
 ("Line Manager Partner", "Domain Architect", ["making time for practice", "noticing growth", "keeping programme evidence out of ratings"]),
 ("Culture and Values Lead", "Business Architect", ["linking practices to company values", "collecting stories", "spotting value conflicts"]),
 ("Inclusion Lead", "Business Architect", ["checking who takes part", "making practices fit different cultures", "inviting under-heard voices"]),
 ("Internal Communications Lead", "UI-UX Architect", ["sharing stories with permission", "keeping messages plain", "avoiding slogans"]),
 ("Wellbeing Partner", "Security Architect", ["setting wellbeing guardrails", "linking to the employee assistance service", "watching for overload"]),
 ("Learning Experience Designer", "UI-UX Architect", ["making short practice formats", "making them work on shift and on mobile", "testing them with users"]),
 ("Programme Evaluation Analyst", "Data Architect", ["running the voluntary pulse", "keeping results anonymous", "reporting what changed"]),
 ("Executive Mentor", "Enterprise Architect", ["mentoring senior leaders", "sharing their own story", "role-modelling purpose"]),
]
USECASES = [
 ("Purpose Sentence Helper", "Draft", 0, "AI Reflection Companion Owner", "Asks questions that help a leader draft their 'why I lead' sentence.", "Write the leader's purpose for them", "The leader writes and owns the final words."),
 ("Story Prompt Partner", "Draft", 1, "Purpose Coach", "Offers prompts that help a leader shape their leadership story.", "Invent events in the story", "Uses only what the leader shares."),
 ("Values Conflict Noticer", "Monitor", 2, "Culture and Values Lead", "Notices, in notes the leader shares, where a decision may pull against a stated value.", "Judge the leader", "Points out; the leader reflects."),
 ("Feedback Question Builder", "Draft", 3, "Peer Circle Host", "Drafts kind, specific questions to ask peers about strengths and blind spots.", "Collect feedback without consent", "Questions only; the leader asks."),
 ("Identity Reflection Partner", "Draft", 4, "AI Reflection Companion Owner", "Offers reflection questions on identity beyond the job title.", "Label a person's identity", "Never infers personal traits."),
 ("Team Purpose Conversation Planner", "Recommend", 5, "Leadership Development Lead", "Suggests a plan and questions for a team purpose conversation.", "Write the team purpose", "The team writes it together."),
 ("Hard Call Explainer", "Draft", 6, "Line Manager Partner", "Helps a leader explain a hard decision in plain, honest words.", "Make the decision", "The leader decides and signs."),
 ("Habit Nudge Designer", "Recommend", 7, "Learning Experience Designer", "Suggests short daily purpose habits that fit shift work.", "Track a person without consent", "Opt-in only."),
 ("Meaning Map Summariser", "Draft", 8, "AI Progress Narrative Steward", "Summarises, with permission, what gives the team's work meaning.", "Name individuals in a summary", "Anonymous by default."),
 ("Legacy Letter Prompter", "Draft", 9, "Executive Mentor", "Offers prompts for a 'letter from my future self' about leadership legacy.", "Predict a person's career", "Reflection only."),
 ("Participation Fairness Check", "Monitor", 5, "Responsible AI and Fairness Auditor", "Checks whether some groups are left out of cohorts or circles.", "Rank people", "Reports patterns, not people."),
 ("Wellbeing Boundary Guard", "Monitor", 6, "AI Privacy and Wellbeing Guardian", "Spots when a reflection raises a health or safety concern and points to qualified help.", "Give medical or therapy advice", "Refers to people; stops the AI conversation."),
]
BENEFIT = ["the leader knows why they lead", "people understand where the leader comes from", "values show up in real decisions",
           "strengths are used well and blind spots are known", "the leader is the same person in and out of the role",
           "the team shares a purpose it believes", "hard calls are made and explained with purpose", "purpose shows in daily habits",
           "people find meaning in their own work", "the leader leaves something good behind"]

OFFERS = ["the 'why I lead' sentence", "the three-minute leadership story", "the team purpose conversation"]
TENSION = ("{a} wants every leader to adopt the new company purpose statement word for word by the end of {event0}; "
           "{b} says {seg0} will only believe it if each leader can connect it to their own reasons for doing the work.")
SCOPE = "Purpose and identity for {seg0}, {seg1} and {seg2}, linked to {rule}."
SOFT = {}
Q = ["Know your why before you ask for theirs.", "Purpose is shown, not announced.", "Your title is a role; your purpose is yours.",
     "Lead from your story, not a slogan."]
PRACTICES = [
 ("'Why I lead' sentence", "Each leader writes one sentence in their own words", "core", "Core practice", "Write, test on a trusted person, rewrite.", "Leaders can say it without notes."),
 ("Leadership story", "A three-minute story of roots, turning points and what you stand for", "core", "Core practice", "Practise in a peer circle first.", "Teams say they understand their leader better."),
 ("Values in decisions", "Link three personal values to {rule}", "core", "Core practice", "Use one real decision a month as a case.", "Values are named in decision notes."),
 ("Strengths feedback", "Ask peers for examples of strengths and one blind spot", "core", "Core practice", "Use kind, specific questions.", "Leaders act on one piece of feedback."),
 ("Team purpose conversation", "A listening session on why the team's work matters", "core", "Core practice", "Leader listens more than speaks.", "People use their own words for the purpose."),
 ("Purpose journal", "Five minutes a day noting purpose moments", "opt", "Optional", "Paper or phone, private to the leader.", "Leader reads back a month of notes."),
 ("Legacy letter", "A letter from your future self about your leadership", "opt", "Optional", "Write alone; share only by choice.", "Leader names one thing to start or stop."),
 ("Identity reflection", "Who you are beyond your title", "care", "Needs care", "Never ask people to disclose private identity; sharing is by choice.", "Nobody feels pushed to share."),
 ("Life stories in groups", "Sharing personal history in a circle", "care", "Needs care", "Ground rules, confidentiality and a right to pass.", "People feel safe; nobody is singled out."),
 ("AI reflection prompts", "AI offers questions, never answers", "care", "Needs care", "Private by default; no health or therapy advice.", "AI use is logged and reviewed."),
 ("Company purpose statement", "Leaders are not asked to recite it word for word", "limit", "Limit noted", "Connect, do not copy.", "Leaders explain it in their own words."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [("Harvard Business Review — From Purpose to Impact (Craig and Snook)", "https://hbr.org/2014/05/from-purpose-to-impact"),
           ("Harvard Business Review — Discovering Your Authentic Leadership (George et al.)", "https://hbr.org/2007/02/discovering-your-authentic-leadership"),
           ("Greater Good Science Center — Purpose", "https://greatergood.berkeley.edu/topic/purpose"),
           ("Center for Creative Leadership — Leadership articles", "https://www.ccl.org/articles/")]

NARR = dict(
 topic="purpose and identity",
 hero_p="From a purpose statement on the wall to a purpose people live: a leadership programme that helps {seg0}, {seg1} and {seg2} find why they lead, tell their story and lead from it, at the same fictional enterprise as the other series.",
 card2=("From 'why I lead' to legacy", "Ten stages, five life dimensions, one leader at a time."),
 story_title="The Purpose Nobody Said Out Loud",
 story_choose="Ask every leader to learn the company purpose by heart, let each leader write their own purpose and ignore the company one, or help each leader connect their own 'why' to the company purpose and say it in their own words?",
 story_reveal="During {event0}, the purpose poster is in every control room, but {seg0} cannot say what it means for them. When {a} and {b} try the third way, leaders write their own 'why I lead' sentence first, then link it to the company purpose and {rule}. The words differ by person; the direction is shared. People start to quote their leaders, not the poster.",
 story_counter="A leader who can recite the purpose perfectly but never explains a hard decision through it has a slogan, not a purpose.",
 arch_lead="The programme runs from the inside out: first the leader's own why and story, then values and identity, then the team's purpose, then hard moments, daily habits and legacy. The leader owns their reflections; coaches and peers support; the company sets the values.",
 flow=[("Why", "Own reason"), ("Story", "Roots"), ("Values", "In decisions"), ("Identity", "Beyond title"), ("Team", "Shared purpose"), ("Habits", "Daily proof"), ("Legacy", "Hand on")],
 dims=["Knowing your own why and what energises you.", "Leading {seg0} and making hard calls through purpose.", "Telling your story and hearing others' stories.",
       "Learning from feedback and from people who shaped you.", "Meaning, values and what you want to leave behind (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors join the first cohort"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Private by default; shared only by choice"),
         ("Coaching", "Purpose coach", "Confidential; refers to qualified help when needed"),
         ("Peer circles", "Peer circle host", "Ground rules and a right to pass"),
         ("AI coaching aids", "AI governance lead", "AI asks questions; people decide")],
 arch_note="A leader's purpose, a team's purpose and the company purpose answer different questions. Keep them connected but separate, so nobody is asked to give up their own reasons.",
 levels=["Write your own 'why I lead' sentence and tell your leadership story.",
         "Run a purpose conversation with your team and link each person's reasons to the team's purpose.",
         "Lead through a hard moment using your purpose, and help other leaders do the same.",
         "Design a purpose and identity programme for the whole enterprise, with measures, guardrails and a story people believe."],
 next=[("Pre-Foundation", "Read the company values and notice which ones you already live."),
       ("Foundation", "Write your 'why I lead' sentence and test it on one person."),
       ("Essentials", "Run one team purpose conversation and collect what people said."),
       ("Advanced", "Use your purpose in one hard call and reflect with a peer."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, guardrails, measures and the story that carries it. No change is claimed merely by completing a lesson.")],
 biz="Leaders who can say why they lead, and link it to the company purpose, explain decisions better, keep trust during change and help people find meaning at work. The programme asks for time, coaching and care; it does not promise a number.",
 quote_t=["Know your why.", "Tell your story.", "Live your values.", "Lead in your own words.", "Leave it better."],
 utility=[("private-by-default-check", "Check a planned activity keeps reflections private unless the leader chooses to share."),
          ("own-words-check", "Check a purpose statement is in the leader's own words, not copied."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: copied purpose", "A leader reads out the company purpose word for word. Talk through how a peer could invite them to say why it matters to them."),
        ("Leadership moment: private story shared", "Someone's personal story is repeated outside the circle. Talk through how the host restores trust."),
        ("Leadership moment: AI oversteps", "An AI aid suggests what a leader 'really feels'. Talk through how the leader and the AI owner respond.")],
 search_ph="e.g. story, values, legacy",
)
HUB_QUOTES = ["Eleven sectors, one question: why do you lead?", "Context changes by industry; purpose travels.", "Learn from every sector and copy none blindly.",
              "A purpose in your own words outlasts any poster.", "Compare cases to sharpen your own judgement.", "Every sector needs leaders who know their why.", "Your story is your first leadership tool."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there find their purpose.", "I lead from my own why.",
              "I see leaders in every sector who can say why they lead.", "I am grateful for the people whose stories shaped mine.")
