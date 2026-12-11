"""LIT08 · IDT8 Architecting Meaningful Relationships. Illustrative leadership learning design."""
from lit_content import BASE_ROLES, SRC

CODE = "LIT08"
CR = "REL08"
RG = "Relationships programme role"
SLUG = "meaningful-relationships"

STAGES = ["Mapping my relationships", "Listening", "Trust", "Appreciation", "Feedback both ways",
          "Repairing relationships", "Working across difference", "Networks beyond my team", "Belonging in the team", "Relationships that last"]

TEMPLATES = {
 0: ["Draw a simple map of the people who matter most to your work with {seg}.",
     "Mark which relationships with {seg2} are strong, distant or strained.",
     "Notice who you only talk to when something goes wrong.",
     "After {event}, notice which relationships helped you most."],
 1: ["In one conversation a day with {seg}, listen without planning your reply.",
     "Summarise what someone in {seg2} said before you answer.",
     "Ask one more question than you normally would.",
     "Notice when you interrupt, and stop."],
 2: ["Keep every small promise you make to {seg} this month.",
     "Share one thing you are unsure about with {seg2}, to build trust both ways.",
     "Give credit to {seg3} in public and take blame in private.",
     "Notice where trust is low, and take one step to rebuild it."],
 3: ["Thank one person in {seg} each day for something specific.",
     "Write a short note of appreciation to someone in {seg2} who is rarely noticed.",
     "Notice the work of {seg3} that only shows when it goes wrong, and appreciate it.",
     "Ask how people like to be appreciated: in public, in private or in writing."],
 4: ["Ask {seg} for feedback on how you work with them.",
     "Give one piece of kind, specific feedback to someone in {seg2}.",
     "Say thank you for feedback before you explain yourself.",
     "Agree with {seg3} how you will give each other feedback."],
 5: ["Choose one strained relationship with {seg} and take the first step to repair it.",
     "Apologise clearly when you are wrong, without 'but'.",
     "Listen to the other side's story of a conflict before telling yours.",
     "After {event}, check in with anyone you were short with."],
 6: ["Learn about a culture, background or way of working in {seg2} that is different from yours.",
     "Notice who you naturally include and who you leave out.",
     "Ask {seg3} what helps them feel respected.",
     "Make sure meetings in {chan} work for people who think and speak differently."],
 7: ["Build one relationship outside your team that helps {seg} do better work.",
     "Introduce two people who should know each other.",
     "Join a community or network linked to your work.",
     "Keep in touch with one former colleague each month."],
 8: ["Help new people in {seg} build relationships in their first month.",
     "Start one team habit, such as a weekly check-in, that builds connection.",
     "Notice who is isolated in {seg2}, and reach out.",
     "Celebrate team moments together after {event}."],
 9: ["Invest time in the relationships outside work that matter most to you.",
     "Write to someone who helped you long ago, and thank them.",
     "Mentor someone and keep the relationship going for a year.",
     "Each year, review your relationship map and choose where to invest."],
}
VIEWS = ["their relationship map", "how they listen", "how they build trust with {seg}", "how they show appreciation",
         "how they give and ask for feedback", "one relationship they repaired", "how they work across difference",
         "their network beyond the team", "how they build belonging in {seg2}", "the relationships they invest in"]
STAGE_ACTION = ["map their relationships", "listen without interrupting", "build trust through kept promises", "show specific appreciation",
                "give and ask for feedback", "repair a strained relationship", "include people who are different", "build a wider network",
                "help new people belong", "invest in lasting relationships"]

ROLES = BASE_ROLES + [
 ("Relationships Coach", "Business Architect", ["running one-to-one sessions", "keeping sessions confidential", "referring people for extra support"]),
 ("Mediation Partner", "Domain Architect", ["helping repair conflicts", "staying neutral", "knowing when to involve formal processes"]),
 ("Recognition Lead", "Business Architect", ["designing appreciation habits", "making recognition fair", "avoiding empty awards"]),
]
USECASES = [
 ("Relationship Map Prompter", "Draft", 0, "AI Reflection Companion Owner", "Asks questions that help a leader map their work relationships.", "Store data about other people", "Uses only what the leader shares; initials only."),
 ("Listening Practice Prompter", "Draft", 1, "Relationships Coach", "Offers listening exercises for a week.", "Analyse recorded conversations", "No recordings."),
 ("Appreciation Note Helper", "Draft", 3, "Recognition Lead", "Helps write a specific, sincere thank-you note.", "Send notes for the leader", "The leader writes and sends."),
 ("Feedback Wording Helper", "Draft", 4, "Line Manager Partner", "Helps make feedback kind, specific and about behaviour.", "Give feedback for the leader", "The leader decides."),
 ("Apology Clarity Check", "Draft", 5, "AI Coaching Content Reviewer", "Checks a planned apology for 'but' and blame.", "Judge who was right", "Suggestions only."),
 ("Repair Conversation Planner", "Recommend", 5, "Mediation Partner", "Suggests steps for a repair conversation.", "Replace formal processes", "Points to formal routes where needed."),
 ("Inclusive Meeting Check", "Monitor", 6, "Inclusion Lead", "Checks a meeting plan for ways to include different voices.", "Profile people", "Plan-level only."),
 ("Introduction Suggester", "Recommend", 7, "Peer Circle Host", "Suggests useful introductions from a voluntary directory.", "Share contact details without consent", "Opt-in only."),
 ("Belonging Pulse Summariser", "Draft", 8, "Programme Evaluation Analyst", "Summarises anonymous belonging pulse results.", "Identify individuals", "Anonymous only."),
 ("Fair Recognition Check", "Monitor", 3, "Responsible AI and Fairness Auditor", "Checks whether appreciation reaches all groups fairly.", "Rank people", "Reports patterns, not people."),
 ("Gratitude Letter Prompter", "Draft", 9, "Executive Mentor", "Offers prompts for a letter to someone who helped long ago.", "Write the letter for the leader", "Reflection only."),
 ("Wellbeing Boundary Guard", "Monitor", 5, "AI Privacy and Wellbeing Guardian", "Spots signs of harassment, harm or distress and points to formal and qualified help.", "Investigate or advise", "Refers to people and formal routes."),
]
BENEFIT = ["the leader sees their relationships clearly", "people feel heard", "trust grows both ways", "people feel valued",
           "feedback flows both ways", "strained relationships are repaired", "difference is respected", "the leader's network helps the team",
           "everyone belongs", "relationships last beyond the job"]

OFFERS = ["the listening practice", "the specific thank-you", "the repair conversation"]
TENSION = ("{a} wants leaders to focus only on tasks and results during {event0}; "
           "{b} says relationships between {seg0} and the rest of the business are fraying, and without trust the results will not come.")
SCOPE = "Trust and relationships for {seg0}, {seg1} and {seg2}: listening, appreciation, feedback, repair, inclusion and belonging, linked to {rule}."
SOFT = {}
Q = ["Listen to understand.", "Trust is built in small promises.", "Thank people specifically.", "Repair early."]
PRACTICES = [
 ("Listening", "Listen without planning your reply", "core", "Core practice", "One conversation a day.", "People say they feel heard."),
 ("Kept small promises", "Keep every small promise", "core", "Core practice", "Promise less; keep all.", "Trust scores rise."),
 ("Specific appreciation", "A daily, specific thank-you", "core", "Core practice", "Ask how people like to be thanked.", "Quiet work gets noticed."),
 ("Two-way feedback", "Ask for and give feedback", "core", "Core practice", "Thank first, explain later.", "Feedback flows both ways."),
 ("Repair conversation", "Take the first step after a conflict", "core", "Core practice", "Apologise without 'but'.", "Strained relationships improve."),
 ("Relationship map", "Map who matters to your work", "opt", "Optional", "Initials only; private.", "Leader invests in one relationship."),
 ("Wider network", "Build links outside the team", "opt", "Optional", "One new relationship a month.", "Teams get help faster."),
 ("Conflict and harassment", "Serious conflict, harassment or harm", "care", "Needs care", "Use formal routes and HR; not a coaching exercise.", "Formal cases go to the right place."),
 ("Data about other people", "Notes about colleagues", "care", "Needs care", "Keep minimal and private; never share.", "No personal data leaves the leader's notes."),
 ("AI reflection prompts", "AI offers questions, never judgements about others", "care", "Needs care", "Private by default; no advice on others.", "AI use is logged and reviewed."),
 ("Empty awards", "The programme does not add box-ticking awards", "limit", "Limit noted", "Sincere, specific thanks instead.", "People value recognition."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [SRC["trust"], SRC["social"], SRC["goffee"], SRC["ccl"]]

NARR = dict(
 topic="trust and relationships",
 hero_p="From transactions to trust: a leadership programme that helps {seg0}, {seg1} and {seg2} listen, appreciate, repair and build relationships that last, at the same fictional enterprise as the other series.",
 card2=("From transactions to trust", "Ten stages from mapping relationships to relationships that last."),
 story_title="The Teams That Stopped Talking",
 story_choose="Focus only on tasks and let relationships sort themselves out, spend days on team-building events, or build trust through listening, kept promises, appreciation and early repair?",
 story_reveal="During {event0}, {seg0} and another team stop sharing information, and work falls between them. With the third way, {b} asks leaders to listen first and repair one relationship each, while {a} keeps the focus on the work and {rule}. Information starts flowing again, and problems surface earlier.",
 story_counter="A friendly team day cannot fix a relationship where promises keep being broken.",
 arch_lead="The programme starts with the leader's own relationship map, then listening, trust and appreciation, then feedback and repair, then working across difference, wider networks and belonging in the team.",
 flow=[("Map", "Who matters"), ("Listen", "Understand"), ("Trust", "Small promises"), ("Thank", "Specifically"), ("Repair", "Early"), ("Include", "Difference"), ("Belong", "Together")],
 dims=["The relationships that sustain you.", "Leading {seg0} through trust and two-way feedback.", "Belonging, inclusion and community.",
       "Learning from people who are different from you.", "Compassion, forgiveness and gratitude (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors repair a relationship first"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Private; minimal notes about others"),
         ("Conflict repair", "Mediation partner", "Formal routes for harassment or harm"),
         ("Recognition", "Recognition lead", "Sincere, fair and specific"),
         ("AI coaching aids", "AI governance lead", "AI never judges other people")],
 arch_note="Repairing a strained working relationship and handling harassment are different things. Coaching helps with the first; formal routes handle the second.",
 levels=["Map your relationships and practise listening without interrupting.",
         "Build trust, appreciation and two-way feedback in your team, and repair one relationship.",
         "Build trust across teams and with people who are different from you.",
         "Design a relationships and belonging programme for the enterprise, with formal routes, guardrails, measures and a story."],
 next=[("Pre-Foundation", "Thank one person specifically today."),
       ("Foundation", "Practise listening without interrupting for two weeks."),
       ("Essentials", "Repair one strained relationship in your team."),
       ("Advanced", "Rebuild trust between two teams that do not work well together."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, formal routes, guardrails, measures and story. No change is claimed merely by completing a lesson.")],
 biz="Teams that trust each other share information earlier, fix problems faster and stay longer. The programme asks for time, listening and repair; it does not promise a number.",
 quote_t=["Listen.", "Keep promises.", "Say thank you.", "Repair early.", "Include."],
 utility=[("minimal-notes-check", "Check notes about colleagues are minimal, private and respectful."),
          ("formal-route-check", "Check whether a conflict needs a formal route rather than coaching."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: the broken promise", "A leader forgets a promise to a team. Talk through how they repair trust."),
        ("Leadership moment: conflict or harassment?", "A conflict includes behaviour that may be harassment. Talk through why it goes to the formal route."),
        ("Leadership moment: AI judges a colleague", "An AI aid describes a colleague as 'difficult'. Talk through how the leader and the AI owner respond.")],
 search_ph="e.g. trust, listen, repair",
)
HUB_QUOTES = ["Eleven sectors, one truth: work runs on relationships.", "Context changes by industry; trust travels.", "Learn from every sector and copy none blindly.",
              "Trust is built in small promises.", "Compare cases to sharpen your own judgement.", "Every sector needs leaders who listen.", "Repair early, repair often."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there build trust.", "I listen to understand.",
              "I see teams in every sector that trust each other.", "I am grateful for the people who trusted me first.")
