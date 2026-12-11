"""LIT09 · IDT9 Architecting Integrity & Values. Illustrative leadership learning design."""
from lit_content import BASE_ROLES, SRC

CODE = "LIT09"
CR = "VAL09"
RG = "Integrity programme role"
SLUG = "integrity-values"

STAGES = ["My values", "Company values in practice", "Grey areas", "Pressure and temptation", "Speaking up",
          "Hearing concerns", "Fair decisions", "Keeping my word", "An ethical team", "A legacy of integrity"]

TEMPLATES = {
 0: ["Write the three values you most want to live by at work, in your own words.",
     "Describe a time you acted on one of your values with {seg} when it was hard.",
     "Ask {seg2} which values they see in how you lead.",
     "After {event}, check whether your actions matched your values."],
 1: ["Explain what {rule} means for {seg} in everyday decisions.",
     "Find one example where the values guided a real decision in {seg2}.",
     "Notice where a team habit in {seg3} quietly works against the company values.",
     "Discuss one value with {seg} in {chan} using a real case."],
 2: ["Bring one grey-area decision with {seg} to a peer circle and talk it through.",
     "Use a simple test: would you be comfortable if this decision were in the news?",
     "Ask 'who could be harmed?' before a grey-area decision with {seg2}.",
     "Write down how you decided a grey-area case and why."],
 3: ["Notice when a target pushes {seg} towards cutting corners, and say so.",
     "Name the pressure out loud during {event} before it shapes a decision.",
     "Refuse one shortcut that would break {rule}, and explain why.",
     "Notice small rationalisations such as 'everyone does it'."],
 4: ["Raise one concern you have been holding back, calmly and with facts.",
     "Know how to use the company's speak-up channel, and tell {seg2} about it.",
     "Speak up when someone in {seg3} is treated unfairly.",
     "Support a colleague who speaks up, even when it is awkward."],
 5: ["Thank the person who raises a concern before you respond to it.",
     "Protect people in {seg} who speak up from any retaliation.",
     "Follow up on every concern raised by {seg2} and close the loop.",
     "Notice whether people in {seg3} bring you bad news, and why or why not."],
 6: ["Explain how you made one decision affecting {seg} and what you considered.",
     "Check one decision for unfair effects on one group in {seg2}.",
     "Declare any conflict of interest before a decision.",
     "Apply the same rules to friends and strangers in {seg3}."],
 7: ["Keep a promise to {seg} even when breaking it would be easier.",
     "Tell the truth about a mistake before anyone finds it.",
     "Match what you say in public and in private about {seg2}.",
     "Notice where your actions and words do not match, and fix one."],
 8: ["Discuss one real ethical dilemma with {seg} each quarter.",
     "Make it normal in {chan} to ask 'is this right?' as well as 'is this allowed?'.",
     "Recognise people in {seg2} who do the right thing quietly.",
     "Check that targets for {seg3} do not reward cutting corners."],
 9: ["Write how you want to be remembered for your integrity.",
     "Mentor a newer leader through an ethical dilemma.",
     "Each year, review one decision you are proud of and one you would change.",
     "Hand on the values you hold to the next leader of {seg}."],
}
VIEWS = ["the three values they live by", "what {rule} means in everyday decisions", "how they handle a grey area",
         "how they resist pressure to cut corners", "how they speak up", "how they respond when someone raises a concern",
         "how they make fair decisions", "how they keep their word", "how the team discusses ethics", "the integrity they want to leave behind"]
STAGE_ACTION = ["name their values", "apply the company values to a decision", "talk through a grey area", "resist pressure to cut corners",
                "speak up calmly", "respond well to a concern", "make a fair, explained decision", "keep their word",
                "lead an ethics conversation", "mentor someone through a dilemma"]

ROLES = BASE_ROLES + [
 ("Ethics and Compliance Partner", "Security Architect", ["explaining the code of conduct", "running the speak-up channel", "protecting people who speak up"]),
 ("Integrity Coach", "Business Architect", ["running one-to-one sessions", "keeping sessions confidential", "referring people for extra support"]),
 ("Culture and Values Lead", "Business Architect", ["linking practices to company values", "collecting real cases", "spotting value conflicts"]),
]
USECASES = [
 ("Values Wording Helper", "Draft", 0, "AI Reflection Companion Owner", "Asks questions that help a leader put their values in their own words.", "Choose values for the leader", "The leader chooses."),
 ("Values Case Finder", "Draft", 1, "Culture and Values Lead", "Turns an anonymous real situation into a short values case for discussion.", "Name people in cases", "Anonymous only."),
 ("Grey Area Question Set", "Recommend", 2, "Integrity Coach", "Offers test questions for a grey-area decision.", "Decide what is right", "The leader decides."),
 ("Pressure Spotter", "Monitor", 3, "AI Coaching Content Reviewer", "Notices in notes the leader shares where targets may push towards shortcuts.", "Accuse anyone", "Points out; the leader reflects."),
 ("Speak-Up Route Explainer", "Draft", 4, "Ethics and Compliance Partner", "Explains, in plain words, how the speak-up channel works.", "Receive or investigate reports", "Points to the official channel."),
 ("Concern Response Planner", "Recommend", 5, "Line Manager Partner", "Suggests how to thank, protect and follow up on a raised concern.", "Investigate a concern", "Formal process decides."),
 ("Decision Explanation Helper", "Draft", 6, "Leadership Development Lead", "Helps a leader explain a decision and what they considered.", "Make the decision", "The leader decides."),
 ("Fair Effect Check", "Monitor", 6, "Responsible AI and Fairness Auditor", "Checks a decision for unfair effects on one group.", "Rank people", "Reports patterns, not people."),
 ("Target Shortcut Check", "Monitor", 8, "Programme Evaluation Analyst", "Checks whether team targets could reward cutting corners.", "Change targets", "People decide."),
 ("Legacy Prompter", "Draft", 9, "Executive Mentor", "Offers prompts on the integrity a leader wants to leave behind.", "Predict a person's career", "Reflection only."),
 ("Progress Narrative Drafter", "Draft", 8, "AI Progress Narrative Steward", "Drafts an anonymous summary of what the cohort learned about integrity.", "Name individuals", "Anonymous by default."),
 ("Wellbeing Boundary Guard", "Monitor", 4, "AI Privacy and Wellbeing Guardian", "Spots signs of fear, retaliation or distress and points to formal and qualified help.", "Investigate or advise", "Refers to people and formal routes."),
]
BENEFIT = ["the leader knows what they stand for", "company values guide real decisions", "grey areas are talked through, not hidden",
           "pressure does not win over principle", "concerns are raised early", "people who speak up are protected",
           "decisions are fair and explained", "words and actions match", "the team asks 'is this right?'", "integrity is handed on"]

OFFERS = ["the grey-area conversation", "the speak-up route", "the fair decision explained"]
TENSION = ("{a} wants the quarter's targets met whatever it takes during {event0}; "
           "{b} says {seg0} are already being nudged to cut corners, and a target met by breaking {rule} is a failure, not a win.")
SCOPE = "Integrity and values for {seg0}, {seg1} and {seg2}: personal values, grey areas, speaking up, fair decisions and kept promises, linked to {rule}."
SOFT = {}
Q = ["Right before easy.", "Ask 'is it right?', not only 'is it allowed?'.", "Thank the person who speaks up.", "Match your words and actions."]
PRACTICES = [
 ("Values in own words", "Three personal values linked to {rule}", "core", "Core practice", "Write, test on a peer, keep visible.", "Values named in real decisions."),
 ("Grey-area conversation", "Talk through hard cases before deciding", "core", "Core practice", "Use test questions in a peer circle.", "Fewer surprises later."),
 ("Speak-up route", "Everyone knows how to raise a concern", "core", "Core practice", "Leaders explain it in team huddles.", "Concerns raised earlier."),
 ("Thank, protect, follow up", "How leaders respond to concerns", "core", "Core practice", "No retaliation, ever.", "People keep bringing bad news."),
 ("Explained decisions", "Say how you decided and what you weighed", "core", "Core practice", "Declare conflicts of interest first.", "Decisions are seen as fair."),
 ("Ethics case of the quarter", "One real, anonymous dilemma discussed", "opt", "Optional", "Fifteen minutes in a team meeting.", "Teams ask 'is this right?' unprompted."),
 ("Integrity legacy", "How you want to be remembered", "opt", "Optional", "Private reflection.", "Leader mentors someone."),
 ("Real misconduct", "Fraud, harassment, safety or legal breaches", "care", "Needs care", "Formal speak-up and investigation routes only; not a coaching exercise.", "Cases go to the right place."),
 ("Fear of retaliation", "People afraid to speak up", "care", "Needs care", "Protection, confidentiality and formal support.", "Speak-up use rises safely."),
 ("AI reflection prompts", "AI offers questions, never verdicts", "care", "Needs care", "Never investigates; refers to formal routes.", "AI use is logged and reviewed."),
 ("Targets over values", "The programme never trades values for targets", "limit", "Limit noted", "Raise conflicts early.", "No target is met by breaking the code."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [SRC["ethics"], SRC["ungc"], SRC["goffee"], SRC["ccl"]]

NARR = dict(
 topic="integrity and values",
 hero_p="From values on the wall to values in decisions: a leadership programme that helps {seg0}, {seg1} and {seg2} know what they stand for, talk through grey areas, speak up and decide fairly, at the same fictional enterprise as the other series.",
 card2=("From values on the wall to values in decisions", "Ten stages from my values to a legacy of integrity."),
 story_title="The Target That Cost Too Much",
 story_choose="Hit the target whatever it takes, drop the target to avoid any risk, or keep the target and say early where it conflicts with {rule}, so leaders can find an honest way or change the plan?",
 story_reveal="During {event0}, a team quietly starts cutting a corner to hit the number. With the third way, {b} makes it safe to say so, and {a} hears the conflict before it becomes a scandal. The plan changes, the corner stays uncut, and the team learns that raising a conflict is part of the job.",
 story_counter="A team that never raises a values conflict may not have none; it may not feel safe to say.",
 arch_lead="The programme starts with the leader's own values, then company values in real decisions, then grey areas and pressure, then speaking up and hearing concerns, then fair decisions, kept promises and an ethical team.",
 flow=[("Values", "My own"), ("Company", "In practice"), ("Grey", "Talk it through"), ("Pressure", "Name it"), ("Speak up", "Early"), ("Fair", "Explain it"), ("Legacy", "Hand on")],
 dims=["What you stand for.", "Leading {seg0} through pressure without cutting corners.", "Fairness and protection for people who speak up.",
       "Learning ethics through real cases.", "Conscience and the values that matter to you (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors raise a conflict first"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Private by default; shared only by choice"),
         ("Speak-up channel", "Ethics and compliance partner", "Formal, confidential, no retaliation"),
         ("Values cases", "Culture and values lead", "Anonymous real cases"),
         ("AI coaching aids", "AI governance lead", "AI never investigates or judges")],
 arch_note="Talking through a grey area and reporting misconduct are different things. Coaching helps with the first; formal speak-up routes handle the second.",
 levels=["Put your values in your own words and talk through one grey area.",
         "Lead ethics conversations with your team and respond well to concerns.",
         "Check targets and decisions across teams for values conflicts and unfair effects.",
         "Design an integrity programme for the enterprise, with speak-up routes, guardrails, measures and a story."],
 next=[("Pre-Foundation", "Read the code of conduct and note one part that matters to you."),
       ("Foundation", "Write your three values and test one in a real decision."),
       ("Essentials", "Discuss one real, anonymous dilemma with your team."),
       ("Advanced", "Review targets across teams for pressure to cut corners."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, speak-up routes, guardrails, measures and story. No change is claimed merely by completing a lesson.")],
 biz="Integrity protects the company's licence to operate, its people and its customers; problems raised early cost far less than problems found late. The programme asks for honest conversations and safe speak-up; it does not promise a number.",
 quote_t=["Right before easy.", "Speak up.", "Thank, protect, follow up.", "Explain the decision.", "Keep your word."],
 utility=[("grey-area-test", "Apply simple test questions to a grey-area decision and list who could be harmed."),
          ("formal-route-check", "Check whether a concern needs the formal speak-up route rather than coaching."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: the quiet shortcut", "A team cuts a corner to hit a target. Talk through how the leader responds without blame and fixes the cause."),
        ("Leadership moment: fear of speaking up", "Someone is afraid to report what they saw. Talk through how the leader protects them and uses the formal route."),
        ("Leadership moment: AI verdict", "An AI aid says a decision is 'ethical'. Talk through why people, not AI, make that judgement.")],
 search_ph="e.g. values, speak up, fair",
)
HUB_QUOTES = ["Eleven sectors, one standard: right before easy.", "Context changes by industry; integrity does not.", "Learn from every sector and copy none blindly.",
              "Thank the person who speaks up.", "Compare cases to sharpen your own judgement.", "Every sector needs leaders whose words match their actions.", "Values live in decisions."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there handle grey areas.", "I choose what is right over what is easy.",
              "I see leaders in every sector who keep their word.", "I am grateful for the people who spoke up when it mattered.")
