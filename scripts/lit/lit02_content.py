"""LIT02 · IDT2 Architecting a Growth Mindset Life. Illustrative leadership learning design."""
from lit_content import BASE_ROLES, SRC

CODE = "LIT02"
CR = "GRW02"
RG = "Growth programme role"
SLUG = "growth-mindset"

STAGES = ["Noticing my mindset", "Learning from setbacks", "Effort and strategy", "Feedback as fuel", "Stretch goals",
          "Experiments at work", "Growth in hard moments", "Growing the team", "Learning culture", "Lifelong growth"]

TEMPLATES = {
 0: ["Notice three moments this week when you thought 'I can't' about work with {seg}, and add the word 'yet'.",
     "Write down one skill you believe you were 'never good at', and one small step to test that belief.",
     "Ask a trusted colleague in {seg3} where they see you avoid a challenge.",
     "Review how your inner voice changed after {event}, and write what you noticed."],
 1: ["Tell the story of one setback with {seg} and what it taught you, without blaming anyone.",
     "Run a short, blame-free review in {chan} after a mistake made by {seg2}.",
     "Separate 'what went wrong' from 'who I am' when you reflect on a failure with {seg3}.",
     "Share one of your own mistakes with {seg} before you ask them to share theirs."],
 2: ["When something is hard for {seg}, praise the effort and the strategy, not talent.",
     "Try a different strategy, not just more effort, on one stuck problem with {seg2}.",
     "Ask {seg3} 'what will you try next?' instead of 'why did that fail?'.",
     "Notice when effort is not working and help someone change their approach."],
 3: ["Ask for feedback from {seg} on one thing you want to get better at.",
     "Turn one piece of hard feedback from {seg2} into a 30-day practice.",
     "Thank people in {seg3} for feedback even when it stings.",
     "Give one person feedback that is specific, kind and about what they can change."],
 4: ["Set one stretch goal for your leadership of {seg} that feels a little uncomfortable.",
     "Break a stretch goal into steps small enough to start this week with {seg2}.",
     "Agree with {seg3} what a good attempt looks like, even if the goal is missed.",
     "Check that stretch goals stay within {rule} and never push people to cut corners."],
 5: ["Run one small, safe experiment in how you lead {seg}, and write down what you learn.",
     "Invite {seg2} to suggest one experiment of their own and back it.",
     "Share what an experiment with {seg3} taught you, whether it worked or not.",
     "Stop an experiment early if it puts safety or {rule} at risk."],
 6: ["During {event}, say out loud what the team is learning, not only what is going wrong.",
     "Notice your own fixed-mindset reaction to pressure from {seg2}, and pause before acting.",
     "Help {seg3} see a hard moment as a chance to learn a new way of working.",
     "After a hard moment, hold a short 'what did we learn' conversation in {chan}."],
 7: ["Give each person in {seg} one stretch task that matches what they want to learn.",
     "Pair people in {seg2} so they learn from each other.",
     "Celebrate learning in {seg3}, not only results.",
     "Notice who gets stretch work in {seg} and who does not, and share it fairly."],
 8: ["Make it normal in {chan} to say 'I don't know yet'.",
     "Run a monthly 'what we learned' session with {seg2}.",
     "Remove one rule or habit that punishes honest mistakes in {seg3}.",
     "Show {seg} how you are still learning as a leader."],
 9: ["Choose one new area to learn this year that is unrelated to your job.",
     "Write a letter to your future self about how you want to keep growing.",
     "Mentor one person outside {seg} who is earlier in their career.",
     "Each year, review what you learned and what you want to learn next."],
}
VIEWS = ["one fixed-mindset thought and its 'yet' version", "what a setback taught them", "how they praise effort and strategy",
         "one piece of feedback they are acting on", "their stretch goal for leading {seg}", "one experiment and what it taught",
         "how the team learned during {event}", "how stretch work is shared in {seg2}", "how the team talks about mistakes",
         "what they want to learn next"]
STAGE_ACTION = ["spot a fixed-mindset thought", "lead a blame-free review", "praise effort and strategy", "ask for and use feedback",
                "set a stretch goal", "run a safe experiment", "name the learning in a hard moment", "share stretch work fairly",
                "make 'I don't know yet' normal", "plan their next year of learning"]

ROLES = BASE_ROLES + [
 ("Growth Coach", "Business Architect", ["running one-to-one sessions", "keeping sessions confidential", "referring people for extra support"]),
 ("Learning Review Facilitator", "Domain Architect", ["running blame-free reviews", "capturing lessons", "sharing them safely"]),
 ("Experiment Champion", "Business Architect", ["helping teams design small experiments", "keeping them safe", "sharing results"]),
]
USECASES = [
 ("'Yet' Reframe Helper", "Draft", 0, "AI Reflection Companion Owner", "Helps a leader rewrite a fixed-mindset thought into a growth version.", "Tell the leader how they feel", "The leader chooses the words."),
 ("Setback Story Prompter", "Draft", 1, "Growth Coach", "Offers questions that turn a setback into a learning story.", "Assign blame", "Uses only what the leader shares."),
 ("Blame-Free Review Planner", "Recommend", 1, "Learning Review Facilitator", "Suggests an agenda and questions for a blame-free review.", "Name who is at fault", "The facilitator runs the review."),
 ("Effort Praise Rewriter", "Draft", 2, "Line Manager Partner", "Rewrites praise so it names effort and strategy, not talent.", "Send messages for the leader", "The leader sends it."),
 ("Feedback Practice Builder", "Draft", 3, "AI Coaching Content Reviewer", "Turns feedback the leader shares into a 30-day practice plan.", "Collect feedback without consent", "Plan only; the leader decides."),
 ("Stretch Goal Splitter", "Recommend", 4, "Leadership Development Lead", "Breaks a stretch goal into small first steps.", "Set targets for people", "The leader sets the goal."),
 ("Experiment Safety Checker", "Monitor", 5, "Experiment Champion", "Checks a planned experiment against the company values and safety rules.", "Approve an experiment", "Flags risks; people decide."),
 ("Learning Moment Narrator", "Draft", 6, "AI Progress Narrative Steward", "Summarises what a team learned during a hard moment.", "Name individuals", "Anonymous by default."),
 ("Stretch Work Fairness Check", "Monitor", 7, "Responsible AI and Fairness Auditor", "Shows whether stretch work goes to the same people each time.", "Rank people", "Reports patterns, not people."),
 ("Learning Session Planner", "Recommend", 8, "Peer Circle Host", "Suggests a format for a monthly 'what we learned' session.", "Record people without consent", "Opt-in only."),
 ("Learning Plan Prompter", "Draft", 9, "Executive Mentor", "Offers prompts for a personal learning plan for the year.", "Predict a person's career", "Reflection only."),
 ("Overload Guard", "Monitor", 4, "AI Privacy and Wellbeing Guardian", "Spots when stretch goals look like overload and points to the line manager and wellbeing partner.", "Give medical or therapy advice", "Refers to people."),
]
BENEFIT = ["the leader notices fixed-mindset thoughts", "setbacks become lessons, not blame", "people try better strategies, not only harder",
           "feedback turns into growth", "goals stretch people without breaking them", "the team learns through safe experiments",
           "hard moments become learning moments", "everyone gets a fair chance to stretch", "mistakes are discussed openly",
           "the leader keeps growing for life"]

OFFERS = ["the 'yet' reframe", "the blame-free review", "the 30-day stretch experiment"]
TENSION = ("{a} wants a zero-mistakes target written into every leader's goals after {event0}; "
           "{b} says that if {seg0} are punished for every mistake, they will simply stop reporting them, and nobody will learn.")
SCOPE = "Growth mindset for {seg0}, {seg1} and {seg2}: learning from setbacks, feedback and safe experiments, linked to {rule}."
SOFT = {}
Q = ["Not yet is not never.", "Mistakes are tuition.", "Praise the effort and the strategy.", "Learn out loud."]
PRACTICES = [
 ("'Yet' reframe", "Notice fixed-mindset thoughts and add 'yet'", "core", "Core practice", "Three moments a week in a journal.", "Leaders catch the thought before acting on it."),
 ("Blame-free review", "Short review after a mistake: what happened, what we learned, what we change", "core", "Core practice", "Facts first, no names in the summary.", "More near-misses and mistakes are reported."),
 ("Effort and strategy praise", "Praise how people worked, not 'being clever'", "core", "Core practice", "One specific praise a day.", "People try new approaches."),
 ("Feedback to practice", "Turn one piece of feedback into a 30-day practice", "core", "Core practice", "Pick one item, track it weekly.", "Peers notice a change."),
 ("Stretch goal", "One goal that feels a little uncomfortable", "core", "Core practice", "Split into first steps this week.", "Steps are taken even if the goal is missed."),
 ("Safe experiments", "Small changes to how you lead, tried for a month", "opt", "Optional", "Write the hypothesis and stop rule first.", "Lessons are shared, success or not."),
 ("Learning sessions", "Monthly 'what we learned' sessions", "opt", "Optional", "Fifteen minutes in an existing huddle.", "Teams bring lessons without being asked."),
 ("Experiments near safety-critical work", "Changes near {rule}", "care", "Needs care", "Never experiment with safety controls; ask first.", "No safety rule is touched."),
 ("Sharing personal setbacks", "Leaders share their own mistakes", "care", "Needs care", "By choice; never force others to share.", "People feel safer, not exposed."),
 ("AI reflection prompts", "AI offers reframes and questions, never judgements", "care", "Needs care", "Private by default; no health or therapy advice.", "AI use is logged and reviewed."),
 ("Zero-mistakes targets", "The programme does not set zero-mistake goals for learning", "limit", "Limit noted", "Keep safety targets separate from learning goals.", "Reporting goes up, not down."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [SRC["dweck"], SRC["failure"], SRC["argyris"], SRC["ccl"]]

NARR = dict(
 topic="a growth mindset",
 hero_p="From fearing mistakes to learning from them: a leadership programme that helps {seg0}, {seg1} and {seg2} grow through setbacks, feedback and safe experiments, at the same fictional enterprise as the other series.",
 card2=("From 'I can't' to 'not yet'", "Ten stages from noticing your mindset to lifelong growth."),
 story_title="The Mistake Nobody Reported",
 story_choose="Set a zero-mistakes target for every leader, ignore mistakes to keep morale up, or keep safety targets firm while making it safe to report and learn from every other mistake?",
 story_reveal="After {event0}, the team finds that a small error had happened three times before, but nobody said so because they feared blame. With the third way, {a} keeps the safety rules strict under {rule}, while {b} starts short blame-free reviews. Reports go up in the first month, and the same error does not happen again.",
 story_counter="A team with no reported mistakes is not always a team that makes none; it may be a team that has stopped telling.",
 arch_lead="The programme starts with the leader's own inner voice, then moves to setbacks, effort, feedback and stretch, then to experiments, hard moments and the team's learning culture. Safety rules stay fixed; learning stays open.",
 flow=[("Notice", "Inner voice"), ("Setbacks", "Lessons"), ("Feedback", "Fuel"), ("Stretch", "Small steps"), ("Experiment", "Safe tries"), ("Team", "Learning culture"), ("Life", "Keep growing")],
 dims=["Your inner voice when things are hard.", "Leading {seg0} through mistakes and stretch goals.", "Learning with and from colleagues.",
       "Building new skills and knowledge on purpose.", "Patience, humility and hope as you grow (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors share their own mistakes first"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Private by default; shared only by choice"),
         ("Blame-free reviews", "Learning review facilitator", "Facts first; no names in summaries"),
         ("Safety boundary", "Line manager partner", "No experiment touches a safety rule"),
         ("AI coaching aids", "AI governance lead", "AI asks questions; people decide")],
 arch_note="A learning goal and a safety target answer different questions. Keep safety firm and learning open, so people report what goes wrong.",
 levels=["Notice your own fixed-mindset thoughts and turn one setback into a lesson.",
         "Run blame-free reviews and safe experiments with your team.",
         "Build a learning culture across teams, with fair stretch work and shared lessons.",
         "Design a growth mindset programme for the enterprise, with guardrails, measures and a story people believe."],
 next=[("Pre-Foundation", "Notice one 'I can't' thought a day for a week."),
       ("Foundation", "Turn one setback into a written lesson and share it with a peer."),
       ("Essentials", "Run one blame-free review with your team."),
       ("Advanced", "Run a safe experiment across two teams and share the result."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, guardrails, measures and story. No change is claimed merely by completing a lesson.")],
 biz="Teams that report mistakes and learn from them improve faster and repeat fewer errors. The programme asks for time, safe reviews and fair stretch work; it does not promise a number.",
 quote_t=["Not yet.", "Learn out loud.", "Try a new strategy.", "Feedback is fuel.", "Grow every day."],
 utility=[("blame-free-summary-check", "Check a review summary names no individuals and focuses on lessons."),
          ("stretch-not-overload-check", "Check a stretch goal against workload and the company values."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: hidden mistake", "A team member hides a small mistake. Talk through how the leader makes it safe to tell without lowering the safety bar."),
        ("Leadership moment: stretch becomes overload", "A stretch goal leaves someone exhausted. Talk through how the leader resets it."),
        ("Leadership moment: AI judges", "An AI aid calls a leader 'fixed-minded'. Talk through how the leader and the AI owner respond.")],
 search_ph="e.g. setback, feedback, experiment",
)
HUB_QUOTES = ["Eleven sectors, one habit: learn from every setback.", "Context changes by industry; curiosity travels.", "Learn from every sector and copy none blindly.",
              "Mistakes reported are mistakes not repeated.", "Compare cases to sharpen your own judgement.", "Every sector needs leaders who say 'not yet'.", "Growth is a practice, not a personality."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there learn from setbacks.", "I grow through every challenge.",
              "I see teams in every sector that learn out loud.", "I am grateful for the mistakes that taught me most.")
