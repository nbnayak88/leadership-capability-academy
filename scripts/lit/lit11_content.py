"""LIT11 · IDT11 Architecting Inner Transformation. Illustrative leadership learning design."""
from lit_content import BASE_ROLES, SRC

CODE = "LIT11"
CR = "INN11"
RG = "Inner transformation programme role"
SLUG = "inner-transformation"

STAGES = ["Seeing my patterns", "Beliefs that limit me", "Turning points", "Letting go of old ways", "Self-awareness in the moment",
          "Changing how I respond", "Leading through my own change", "Helping others change", "Becoming a different leader", "Lifelong inner growth"]

TEMPLATES = {
 0: ["Write one pattern you repeat when you lead {seg} under pressure.",
     "Ask {seg2} which of your habits they find most and least helpful.",
     "Notice a reaction you often regret, and what triggers it.",
     "After {event}, write which old pattern showed up."],
 1: ["Write one belief about leadership that may be holding you back.",
     "Test the belief: what evidence is for it and against it?",
     "Notice when 'I have to' really means 'I choose to'.",
     "Discuss one limiting belief with a peer in a safe circle."],
 2: ["Write about a turning point in your life or career and what it taught you.",
     "Share a turning point story with {seg}, if you choose.",
     "Notice what changed in you after {event}.",
     "Ask a mentor about their own turning points."],
 3: ["Choose one old habit that no longer fits your role with {seg}, and let it go.",
     "Stop doing one task you hold onto because it feels safe.",
     "Hand over one thing you used to control to {seg2}.",
     "Notice the discomfort of letting go, and stay with it."],
 4: ["Pause for one breath before responding in a hard moment with {seg}.",
     "Name your feeling to yourself before you act.",
     "Notice your body's signals of stress during {event}.",
     "At the end of the day, review one moment you handled well."],
 5: ["Try one new response to a familiar trigger.",
     "Ask {seg2} to tell you when an old pattern shows up.",
     "Practise a new behaviour in a low-risk meeting first.",
     "Track how often the new response happens over a month."],
 6: ["Share with {seg} one way you are changing as a leader.",
     "Lead a change in {seg2} while being honest about your own learning.",
     "Hold to {rule} while your own style changes.",
     "Ask for patience and feedback while you change."],
 7: ["Help someone in {seg} see one of their own patterns, kindly.",
     "Create a safe space in {chan} for people to try new behaviours.",
     "Celebrate when someone in {seg3} changes an old habit.",
     "Point people to qualified help when inner struggles go beyond coaching."],
 8: ["Write who you were as a leader a year ago and who you are now.",
     "Ask {seg} what has changed in how you lead.",
     "Keep the changes that work and drop the ones that do not.",
     "Thank the people who helped you change."],
 9: ["Choose one inner practice to keep for life, such as reflection or journaling.",
     "Mentor someone through their own inner change.",
     "Each year, review your patterns and choose one to work on.",
     "Stay curious about who you are becoming."],
}
VIEWS = ["one pattern they repeat", "a belief that limits them", "a turning point that shaped them", "a habit they let go of",
         "how they pause in hard moments", "a new response they practise", "how they lead through their own change",
         "how they help others change", "how they have changed as a leader", "their lifelong inner practice"]
STAGE_ACTION = ["see their patterns", "test a limiting belief", "learn from a turning point", "let go of an old habit",
                "pause before responding", "practise a new response", "lead through their own change", "help others change",
                "name how they have changed", "keep a lifelong inner practice"]

ROLES = BASE_ROLES + [
 ("Inner Growth Coach", "Business Architect", ["running one-to-one sessions", "keeping sessions confidential", "referring people for extra support"]),
 ("Reflective Practice Facilitator", "Business Architect", ["running reflection circles", "keeping circles safe", "using simple journaling methods"]),
 ("Employee Assistance Liaison", "Domain Architect", ["explaining support services", "making referrals easy", "keeping referrals private"]),
]
USECASES = [
 ("Pattern Reflection Prompter", "Draft", 0, "AI Reflection Companion Owner", "Asks questions that help a leader notice a repeated pattern.", "Diagnose personality", "Reflection only."),
 ("Belief Test Prompter", "Draft", 1, "Inner Growth Coach", "Offers questions to test a limiting belief.", "Tell the leader what to believe", "The leader decides."),
 ("Turning Point Story Helper", "Draft", 2, "Reflective Practice Facilitator", "Helps shape a turning point story the leader chooses to share.", "Share stories without consent", "Private by default."),
 ("Let-Go Planner", "Recommend", 3, "Leadership Development Lead", "Suggests steps for handing over a task the leader holds onto.", "Reassign work", "The leader decides."),
 ("Pause Practice Prompter", "Draft", 4, "AI Coaching Content Reviewer", "Offers short pause and naming exercises.", "Give therapy", "Simple habits only."),
 ("New Response Tracker", "Draft", 5, "Peer Circle Host", "Helps the leader log how often a new response happens.", "Report to managers", "Private by default."),
 ("Change Story Drafter", "Draft", 6, "Line Manager Partner", "Helps a leader tell their team how they are changing.", "Speak for the leader", "The leader decides."),
 ("Safe Practice Check", "Monitor", 7, "Inclusion Lead", "Checks a team plan for a safe space to try new behaviours.", "Profile people", "Plan-level only."),
 ("Fair Growth Check", "Monitor", 7, "Responsible AI and Fairness Auditor", "Checks whether growth support reaches all groups fairly.", "Rank people", "Reports patterns, not people."),
 ("Progress Narrative Drafter", "Draft", 8, "AI Progress Narrative Steward", "Drafts an anonymous summary of how the cohort changed.", "Name individuals", "Anonymous by default."),
 ("Lifelong Practice Prompter", "Draft", 9, "Executive Mentor", "Offers prompts for choosing a lifelong inner practice.", "Decide for the leader", "Reflection only."),
 ("Wellbeing Boundary Guard", "Monitor", 4, "AI Privacy and Wellbeing Guardian", "Spots signs of deep distress and points to qualified help.", "Give therapy or medical advice", "Refers to people."),
]
BENEFIT = ["the leader sees their patterns", "limiting beliefs lose their grip", "turning points become learning", "old habits make room for new ones",
           "hard moments get a pause", "new responses replace old reactions", "the team sees honest change", "others are helped to change",
           "the leader becomes who they choose to be", "inner growth continues for life"]

OFFERS = ["the pause before responding", "the new response", "the honest change story"]
TENSION = ("{a} wants leaders to change their behaviour overnight after {event0}; "
           "{b} says real change in {seg0} comes from inside, takes practice and safety, and cannot be ordered.")
SCOPE = "Inner change and self-leadership for {seg0}, {seg1} and {seg2}: patterns, beliefs, turning points, letting go, self-awareness and new responses, linked to {rule}."
SOFT = {}
Q = ["Change starts inside.", "Pause, then choose.", "Let go to grow.", "Practise the new response."]
PRACTICES = [
 ("Pattern noticing", "Name one repeated pattern under pressure", "core", "Core practice", "With kindness, not blame.", "Leader names a pattern."),
 ("Belief test", "Test one limiting belief with evidence", "core", "Core practice", "In a safe peer circle.", "Belief loosens."),
 ("Pause", "One breath before responding", "core", "Core practice", "Name the feeling first.", "Fewer regretted reactions."),
 ("New response", "Practise a new response to an old trigger", "core", "Core practice", "Start in low-risk moments.", "New response happens more often."),
 ("Honest change story", "Tell the team how you are changing", "core", "Core practice", "Ask for feedback and patience.", "Team notices the change."),
 ("Turning point story", "Share a turning point, if you choose", "opt", "Optional", "Never pressured.", "Stories build trust."),
 ("Lifelong practice", "Journaling, reflection or stillness", "opt", "Optional", "In any faith or none.", "Practice kept for a year."),
 ("Deep personal struggles", "Past hurt, grief or mental health concerns", "care", "Needs care", "Qualified help, not coaching.", "Referrals are easy and private."),
 ("Personality labels", "Tools that label people", "care", "Needs care", "Use for reflection only, never for decisions.", "No labels in decisions."),
 ("AI reflection prompts", "AI offers questions only", "care", "Needs care", "Never diagnoses or advises.", "AI use is logged and reviewed."),
 ("Forced disclosure", "Nobody is made to share personal stories", "limit", "Limit noted", "Sharing is always a choice.", "People feel safe."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [SRC["crucible"], SRC["kegan"], SRC["agility"], SRC["ccl"]]

NARR = dict(
 topic="inner change and self-leadership",
 hero_p="From the outside in to the inside out: a leadership programme that helps {seg0}, {seg1} and {seg2} see their patterns, test their beliefs, pause in hard moments and practise new responses, at the same fictional enterprise as the other series.",
 card2=("From the outside in to the inside out", "Ten stages from seeing my patterns to lifelong inner growth."),
 story_title="The Leader Who Promised to Change",
 story_choose="Order leaders to change their behaviour by next month, accept that people never change, or help leaders see their patterns and practise new responses in a safe space?",
 story_reveal="After {event0}, a leader promises to stop snapping under pressure, and within a week the old pattern is back. With the third way, {b} helps them notice the trigger, pause and practise a new response, while {a} sees honest progress over a few months instead of a promise.",
 story_counter="Real change is slow and uneven; a leader who slips back and keeps practising is still changing.",
 arch_lead="The programme starts with seeing patterns and beliefs, then turning points and letting go, then self-awareness in the moment and new responses, then leading and helping others through change.",
 flow=[("See", "Patterns"), ("Test", "Beliefs"), ("Learn", "Turning points"), ("Let go", "Old ways"), ("Pause", "In the moment"), ("Practise", "New response"), ("Become", "Who you choose")],
 dims=["Your patterns, beliefs and self-awareness.", "Leading {seg0} honestly through your own change.", "Asking others for feedback and patience.",
       "Learning from turning points and reflection.", "Inner stillness and growth (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors share their own learning"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Private; sharing is a choice"),
         ("Reflection circles", "Reflective practice facilitator", "Safe and confidential"),
         ("Support services", "Employee assistance liaison", "Easy, private referrals"),
         ("AI coaching aids", "AI governance lead", "AI never diagnoses")],
 arch_note="Inner change for leaders is not therapy. The programme builds self-awareness and habits; deep personal struggles go to qualified help.",
 levels=["See one of your patterns and practise pausing before you respond.",
         "Lead your team honestly through your own change and make it safe for others to try new behaviours.",
         "Build safe reflection practices across teams.",
         "Design an inner transformation programme for the enterprise, with support routes, guardrails, measures and a story."],
 next=[("Pre-Foundation", "Write one pattern you repeat under pressure."),
       ("Foundation", "Practise a one-breath pause for two weeks."),
       ("Essentials", "Tell your team one way you are changing and ask for feedback."),
       ("Advanced", "Set up reflection circles across several teams."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, support routes, guardrails, measures and story. No change is claimed merely by completing a lesson.")],
 biz="Leaders who understand their own patterns make calmer decisions and adapt faster to change. The programme asks for reflection, practice and safety; it does not promise a number.",
 quote_t=["Change from inside.", "Pause.", "Let go.", "Practise.", "Keep growing."],
 utility=[("voluntary-sharing-check", "Check that every sharing activity is optional."),
          ("no-label-decision-check", "Check personality or style tools are never used in decisions about people."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: the old pattern returns", "A leader slips back into an old reaction. Talk through how they repair it and keep practising."),
        ("Leadership moment: beyond coaching", "A reflection reveals deep personal pain. Talk through how the leader points to qualified help."),
        ("Leadership moment: AI personality label", "An AI aid labels a leader's personality. Talk through why the programme stops it.")],
 search_ph="e.g. pattern, pause, belief",
)
HUB_QUOTES = ["Eleven sectors, one truth: change starts inside.", "Context changes by industry; self-awareness travels.", "Learn from every sector and copy none blindly.",
              "Pause, then choose.", "Compare cases to sharpen your own judgement.", "Every sector needs leaders who keep growing.", "Let go to grow."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there grow from within.", "I choose my response.",
              "I see leaders in every sector becoming who they choose to be.", "I am grateful for the turning points that shaped me.")
