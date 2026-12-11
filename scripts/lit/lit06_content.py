"""LIT06 · IDT6 Architecting Continuous Learning. Illustrative leadership learning design."""
from lit_content import BASE_ROLES, SRC

CODE = "LIT06"
CR = "LRN06"
RG = "Learning programme role"
SLUG = "continuous-learning"

STAGES = ["Learning about how I learn", "Curiosity", "Learning goals", "Learning in the flow of work", "Reflection habits",
          "Learning from others", "Unlearning", "Teaching to learn", "A learning team", "Learning for life"]

TEMPLATES = {
 0: ["Notice how you learn best: reading, doing, watching or talking it through.",
     "Write down the last thing you learned that changed how you lead {seg}.",
     "Ask {seg2} how they prefer to learn, and notice the differences.",
     "After {event}, write what you had to learn fast and how you did it."],
 1: ["Ask three curious questions in a meeting with {seg} before giving your view.",
     "Spend one hour a month exploring a topic outside your job.",
     "Visit a team you rarely see in {seg2} and ask what you could learn from them.",
     "Notice when you stop asking questions because you think you know."],
 2: ["Set one learning goal for this quarter that helps you lead {seg} better.",
     "Write how you will know you have learned it, not just finished a course.",
     "Share your learning goal with {seg2} and ask for help.",
     "Link your learning goal to what {seg3} will need after {event}."],
 3: ["Learn one thing each week from a real task with {seg}, not only from courses.",
     "Ask 'what did we learn?' at the end of one meeting a week.",
     "Try a new way of doing a routine task with {seg2}, and compare.",
     "Spend ten minutes after a hard task writing what you would do differently."],
 4: ["Keep a short learning journal: one line a day.",
     "Each Friday, pick the most useful thing you learned this week.",
     "Turn one reflection into a change in how you lead {seg}.",
     "Share one reflection with a peer each month."],
 5: ["Find a mentor outside your team, and meet them once a month.",
     "Learn one skill from someone more junior in {seg2}.",
     "Join a peer circle with leaders from other parts of {seg3}.",
     "Ask a customer or partner what you could learn from them."],
 6: ["Name one belief about leading {seg} that may no longer be true.",
     "Test an old habit against new evidence and drop it if it no longer works.",
     "Ask {seg2} which of your ways of working feel out of date.",
     "Notice when expertise makes you less open to new ideas."],
 7: ["Teach one thing you learned to {seg} in {chan}.",
     "Run a short 'teach-back' where {seg2} explain what they learned.",
     "Write a one-page guide on something you know well for {seg3}.",
     "Notice what you understand better after teaching it."],
 8: ["Make time each month for {seg} to learn during working hours.",
     "Share what the team learned with other teams after {event}.",
     "Reward learning in {seg2}, not only results.",
     "Make sure shift and field workers in {seg3} get the same chance to learn."],
 9: ["Write a learning plan for the next three years.",
     "Choose one big learning challenge, such as a language or a degree, and take the first step.",
     "Read or listen to one book a month on any topic you choose.",
     "Each year, review what you learned and what you want to learn next."],
}
VIEWS = ["how they learn best", "how they stay curious", "their learning goal and how they will show it", "what they learn from real work",
         "their learning journal habit", "who they learn from", "one belief they unlearned", "something they taught",
         "how the team learns at work", "their three-year learning plan"]
STAGE_ACTION = ["describe how they learn best", "ask curious questions", "set a learning goal", "learn from a real task",
                "keep a learning journal", "learn from a mentor", "unlearn an old habit", "teach what they learned",
                "make time for team learning", "plan their learning for life"]

ROLES = BASE_ROLES + [
 ("Learning Coach", "Business Architect", ["running one-to-one sessions", "keeping sessions confidential", "referring people for extra support"]),
 ("Mentoring Programme Lead", "Business Architect", ["matching mentors and mentees", "checking the match works", "keeping it voluntary"]),
 ("Knowledge Sharing Lead", "Data Architect", ["collecting team guides", "keeping them current", "making them easy to find"]),
]
USECASES = [
 ("Learning Style Prompter", "Draft", 0, "AI Reflection Companion Owner", "Asks questions about how a leader learns best.", "Label the leader", "Reflection only."),
 ("Curious Question Generator", "Draft", 1, "AI Coaching Content Reviewer", "Suggests open questions for a meeting topic the leader shares.", "Speak for the leader", "Suggestions only."),
 ("Learning Goal Shaper", "Recommend", 2, "Learning Coach", "Helps turn a vague wish into a clear learning goal with evidence.", "Set the goal", "The leader decides."),
 ("After-Task Review Prompter", "Draft", 3, "Line Manager Partner", "Offers three questions for a quick after-task review.", "Judge the work", "Reflection only."),
 ("Journal Summariser", "Draft", 4, "AI Progress Narrative Steward", "Summarises the leader's learning journal into monthly themes.", "Share the journal", "Private to the leader."),
 ("Mentor Match Suggester", "Recommend", 5, "Mentoring Programme Lead", "Suggests possible mentors from a voluntary list.", "Assign mentors", "People choose."),
 ("Old-Habit Challenger", "Draft", 6, "Peer Circle Host", "Asks questions that test whether an old habit still works.", "Tell the leader they are wrong", "Questions only."),
 ("Teach-Back Builder", "Draft", 7, "Knowledge Sharing Lead", "Turns a leader's notes into a one-page guide draft.", "Publish without review", "The leader checks it."),
 ("Learning Time Check", "Monitor", 8, "Programme Evaluation Analyst", "Shows team-level learning time trends.", "Track individuals", "Team-level only."),
 ("Fair Access Check", "Monitor", 8, "Responsible AI and Fairness Auditor", "Checks whether shift and field workers get the same learning chances.", "Rank people", "Reports patterns, not people."),
 ("Learning Plan Prompter", "Draft", 9, "Executive Mentor", "Offers prompts for a three-year learning plan.", "Predict a person's career", "Reflection only."),
 ("Wellbeing Boundary Guard", "Monitor", 2, "AI Privacy and Wellbeing Guardian", "Spots when learning goals look like overload and points to qualified help.", "Give therapy or medical advice", "Refers to people."),
]
BENEFIT = ["the leader knows how they learn best", "curiosity stays alive", "learning has a clear goal", "work itself becomes a teacher",
           "reflection turns into change", "the leader learns from many people", "out-of-date habits are dropped",
           "knowledge spreads by teaching", "the whole team learns", "learning lasts a lifetime"]

OFFERS = ["the learning goal", "the after-task review", "the teach-back"]
TENSION = ("{a} wants learning cut back to mandatory courses only during {event0}; "
           "{b} says {seg0} learn most from real work, mentors and reviews, and stopping that now will leave them unready for what comes next.")
SCOPE = "Continuous learning for {seg0}, {seg1} and {seg2}: curiosity, learning goals, reflection, mentors and teaching, linked to {rule}."
SOFT = {}
Q = ["Stay curious.", "Learn from the work.", "Teach to learn.", "Unlearn what no longer works."]
PRACTICES = [
 ("Learning goal", "One learning goal per quarter with evidence", "core", "Core practice", "Say how you will show it.", "Leaders show what changed, not only courses done."),
 ("After-task review", "Three questions after a hard task", "core", "Core practice", "Five minutes, no blame.", "Lessons are written down."),
 ("Learning journal", "One line a day", "core", "Core practice", "Paper or phone, private.", "A monthly theme is chosen."),
 ("Curious questions", "Ask before you tell", "core", "Core practice", "Three questions in a meeting.", "People say the leader listens."),
 ("Teach-back", "Teach one thing a month", "core", "Core practice", "In an existing huddle.", "Guides are reused by other teams."),
 ("Mentoring", "Monthly mentor conversations", "opt", "Optional", "Voluntary matching.", "Mentees name one change."),
 ("Learning outside work", "A topic unrelated to the job", "opt", "Optional", "One hour a month.", "Leaders bring fresh ideas."),
 ("Learning data", "Tracking learning time and access", "care", "Needs care", "Team-level only; fair access for shift workers.", "Access gaps close."),
 ("Unlearning beliefs", "Questioning long-held views", "care", "Needs care", "Respect experience; test, don't mock.", "Leaders feel safe to change their mind."),
 ("AI reflection prompts", "AI offers questions and summaries", "care", "Needs care", "Private by default; the leader checks.", "AI use is logged and reviewed."),
 ("Course counts", "The programme does not measure learning by courses completed", "limit", "Limit noted", "Measure what changed.", "Fewer box-ticking courses."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [SRC["garvin"], SRC["argyris"], SRC["wef"], SRC["ccl"]]

NARR = dict(
 topic="continuous learning",
 hero_p="From finishing courses to learning every day: a leadership programme that helps {seg0}, {seg1} and {seg2} stay curious, learn from real work and teach others, at the same fictional enterprise as the other series.",
 card2=("From courses to curiosity", "Ten stages from knowing how you learn to learning for life."),
 story_title="The Course Everyone Finished",
 story_choose="Keep only mandatory courses, let each leader learn whatever they like with no goal, or set clear learning goals and learn from real work, mentors and teaching?",
 story_reveal="After {event0}, every leader has finished the required courses, but nobody can say what they learned. With the third way, {b} helps leaders set one learning goal tied to real work, run short after-task reviews and teach what they learn. {a} keeps the mandatory courses that {rule} needs, and adds nothing that wastes time.",
 story_counter="A full learning record is not proof of learning; ask what the leader now does differently.",
 arch_lead="The programme starts with how each leader learns, then curiosity and goals, then learning from work, reflection and other people, then unlearning, teaching and a learning team.",
 flow=[("How", "I learn"), ("Curious", "Ask first"), ("Goal", "With evidence"), ("Work", "Real tasks"), ("Reflect", "Journal"), ("Teach", "Share"), ("Life", "Keep going")],
 dims=["Knowing how you learn best.", "Learning to lead {seg0} better from real work.", "Learning with mentors, peers and teams.",
       "Formal study, reading and courses.", "Wonder and humility about how much there is to learn (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors share what they are learning"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Private by default; shared only by choice"),
         ("Mentoring", "Mentoring programme lead", "Voluntary matching"),
         ("Knowledge guides", "Knowledge sharing lead", "Reviewed by the author"),
         ("AI coaching aids", "AI governance lead", "AI asks questions; people decide")],
 arch_note="Completing a course and learning are different things. Measure what changes in how people lead.",
 levels=["Know how you learn best and keep a learning journal.",
         "Set team learning goals, run after-task reviews and teach what you learn.",
         "Build a learning culture across teams, with mentors and fair access to learning.",
         "Design a continuous learning programme for the enterprise, with guardrails, measures and a story."],
 next=[("Pre-Foundation", "Write how you learned the most useful thing you know."),
       ("Foundation", "Keep a one-line learning journal for a month."),
       ("Essentials", "Run after-task reviews with your team for a month."),
       ("Advanced", "Set up a mentoring circle across teams."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, guardrails, measures and story. No change is claimed merely by completing a lesson.")],
 biz="Leaders who keep learning adapt faster to change and help their teams do the same. The programme asks for time to learn at work and fair access for everyone; it does not promise a number.",
 quote_t=["Be curious.", "Learn from work.", "Reflect.", "Teach.", "Keep learning."],
 utility=[("learning-evidence-check", "Check a learning goal says how the change will show in real work."),
          ("fair-access-check", "Check a learning plan reaches shift and field workers."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: no time to learn", "A team says it is too busy to learn. Talk through how the leader makes a small start."),
        ("Leadership moment: the expert who will not change", "A respected expert resists a new method. Talk through how the leader invites learning."),
        ("Leadership moment: AI shortcut", "A leader asks an AI aid to write their learning reflection for them. Talk through how the leader and the AI owner respond.")],
 search_ph="e.g. curiosity, mentor, teach",
)
HUB_QUOTES = ["Eleven sectors, one habit: keep learning.", "Context changes by industry; curiosity travels.", "Learn from every sector and copy none blindly.",
              "Teach to learn.", "Compare cases to sharpen your own judgement.", "Every sector needs leaders who stay curious.", "Learning is a daily practice."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there keep learning.", "I stay curious and open.",
              "I see learning teams in every sector.", "I am grateful for every teacher I have had.")
