"""LIT04 · IDT4 Architecting Authentic Leadership. Illustrative leadership learning design."""
from lit_content import BASE_ROLES, SRC

CODE = "LIT04"
CR = "AUT04"
RG = "Authentic leadership programme role"
SLUG = "authentic-leadership"

STAGES = ["Knowing myself", "My leadership story", "Values I will not trade", "Strengths and limits", "Showing up as myself",
          "Honest conversations", "Adapting without losing myself", "Trust with the team", "Growing authentic leaders", "Leading by example"]

TEMPLATES = {
 0: ["Write how you lead {seg} at your best and at your worst, in a few honest lines.",
     "Ask two people in {seg2} to describe your leadership in three words.",
     "Notice which parts of yourself you hide when leading {seg3}, and why.",
     "After {event}, write whether you acted like yourself or like someone you thought you should be."],
 1: ["Tell the story of a turning point that shaped how you lead.",
     "Share one part of your leadership story with {seg2} in {chan}, by choice.",
     "Name a leader you admired and what you chose not to copy from them.",
     "Notice how your story explains the way you react to {seg3}."],
 2: ["Name two values you will not trade, even for a target, and how they fit {rule}.",
     "Describe one time you stood by a value with {seg2} and what it cost.",
     "Tell {seg3} which values they can always hold you to.",
     "Notice a moment when you traded a value away, and decide what you will do next time."],
 3: ["Name your three strongest leadership strengths with {seg}, with examples.",
     "Tell {seg2} one thing you are not good at and who covers it.",
     "Ask for help from {seg3} on something outside your strengths.",
     "Notice when a strength turns into overdoing it."],
 4: ["Lead one meeting with {seg} without a script, speaking in your own words.",
     "Notice where you put on a 'leader mask' with {seg2}, and try one meeting without it.",
     "Share an honest opinion with {seg3} when it would be easier to stay quiet.",
     "Dress, speak and decide in ways that are true to you and fit {rule}."],
 5: ["Tell {seg} the truth about a hard situation, kindly and clearly.",
     "Admit one mistake to {seg2} openly, and say what you will change.",
     "Invite {seg3} to challenge one of your decisions, and listen.",
     "Say 'I don't know' to {seg} when it is true."],
 6: ["Adapt your style for {seg2} without pretending to be someone else.",
     "Try one new leadership behaviour during {event} that feels a little unnatural, and reflect on it.",
     "Notice when 'being myself' becomes an excuse not to grow.",
     "Ask {seg3} which of your habits help them and which do not."],
 7: ["Keep one promise to {seg} that is hard to keep.",
     "Explain the reasons behind one unpopular decision to {seg2}.",
     "Be consistent: treat {seg3} the same in public and in private.",
     "Notice where trust with {seg} has been lost, and take one step to repair it."],
 8: ["Help one person in {seg} find their own leadership style instead of copying yours.",
     "Make room in {chan} for different ways of leading.",
     "Notice when {seg2} feel they must act like you to get ahead, and change it.",
     "Sponsor a leader in {seg3} whose style is different from yours."],
 9: ["Do the thing you ask {seg} to do, first.",
     "Write down three behaviours you want people to copy from you, and three you do not.",
     "Ask for honest feedback each year on whether you lead as you say you do.",
     "Hand on one lesson about authentic leadership to the next leader of {seg2}."],
}
VIEWS = ["how they lead at their best and worst", "their leadership story", "the two values they will not trade",
         "their strengths and limits", "where they take off the 'leader mask'", "one honest conversation they held",
         "how they adapt without losing themselves", "how they keep promises to {seg}", "how they grow leaders unlike themselves",
         "the example they set"]
STAGE_ACTION = ["describe themselves honestly", "tell their leadership story", "name values they will not trade", "share a limit openly",
                "lead without a script", "admit a mistake openly", "adapt their style without pretending", "keep a hard promise",
                "sponsor a different leader", "lead by example"]

ROLES = BASE_ROLES + [
 ("Authentic Leadership Coach", "Business Architect", ["running one-to-one sessions", "keeping sessions confidential", "referring people for extra support"]),
 ("360 Feedback Facilitator", "Data Architect", ["running voluntary feedback", "keeping it anonymous", "helping leaders read it calmly"]),
 ("Culture and Values Lead", "Business Architect", ["linking practices to company values", "collecting stories", "spotting value conflicts"]),
]
USECASES = [
 ("Self-Description Prompter", "Draft", 0, "AI Reflection Companion Owner", "Asks questions that help a leader describe how they lead at best and worst.", "Label the leader's personality", "Reflection only."),
 ("Story Shaper", "Draft", 1, "Authentic Leadership Coach", "Helps a leader shape their leadership story from what they share.", "Invent events", "Uses only what the leader shares."),
 ("Values Trade-Off Noticer", "Monitor", 2, "Culture and Values Lead", "Notices, in notes the leader shares, where a plan may trade away a stated value.", "Judge the leader", "Points out; the leader reflects."),
 ("Feedback Reader", "Draft", 3, "360 Feedback Facilitator", "Summarises voluntary feedback into themes in calm, plain words.", "Reveal who said what", "Anonymous themes only."),
 ("Honest Message Helper", "Draft", 5, "Line Manager Partner", "Helps a leader say a hard truth kindly and clearly.", "Send messages for the leader", "The leader sends it."),
 ("Style Stretch Suggester", "Recommend", 6, "Leadership Development Lead", "Suggests one new behaviour to try for a month.", "Tell the leader to change who they are", "Suggestions only."),
 ("Promise Tracker", "Monitor", 7, "AI Coaching Content Reviewer", "Keeps a private list of promises the leader chooses to track.", "Share the list", "Private to the leader."),
 ("Different-Styles Check", "Monitor", 8, "Responsible AI and Fairness Auditor", "Checks whether promotion stories favour one leadership style or group.", "Rank people", "Reports patterns, not people."),
 ("Example Reflection Prompter", "Draft", 9, "Executive Mentor", "Offers prompts on the example a leader sets.", "Predict a person's career", "Reflection only."),
 ("Mask Moment Journal", "Draft", 4, "Peer Circle Host", "Offers journal prompts about moments the leader felt they wore a mask.", "Pressure the leader to disclose", "By choice only."),
 ("Progress Narrative Drafter", "Draft", 9, "AI Progress Narrative Steward", "Drafts an anonymous summary of what the cohort learned.", "Name individuals", "Anonymous by default."),
 ("Wellbeing Boundary Guard", "Monitor", 4, "AI Privacy and Wellbeing Guardian", "Spots when a reflection raises a personal or safety concern and points to qualified help.", "Give therapy or medical advice", "Refers to people."),
]
BENEFIT = ["the leader knows how they really lead", "people understand where the leader comes from", "values hold under pressure",
           "strengths are used and limits are covered", "the leader leads as themselves", "people hear the truth kindly",
           "the leader grows without pretending", "trust grows through kept promises", "different leadership styles can thrive",
           "the leader's example matches their words"]

OFFERS = ["the leadership story", "the honest conversation", "the values I will not trade"]
TENSION = ("{a} wants every leader to follow one standard leadership script during {event0}; "
           "{b} says {seg0} trust leaders who speak in their own voice, and a script makes everyone sound the same.")
SCOPE = "Authentic leadership for {seg0}, {seg1} and {seg2}: self-knowledge, values, honesty and trust, linked to {rule}."
SOFT = {}
Q = ["Be yourself, on purpose.", "Say it kindly, say it true.", "Keep the promise.", "Different styles, same values."]
PRACTICES = [
 ("Leadership story", "A short story of what shaped how you lead", "core", "Core practice", "Practise in a peer circle first.", "Teams understand their leader better."),
 ("Values I will not trade", "Two values that hold under pressure", "core", "Core practice", "Link each to {rule}.", "Values named in hard decisions."),
 ("Honest conversations", "Tell the truth kindly and clearly", "core", "Core practice", "Plan the words; leave room to listen.", "People say they get straight answers."),
 ("Admitting mistakes", "Own a mistake openly and say what changes", "core", "Core practice", "One real example per quarter.", "Others admit mistakes too."),
 ("Kept promises", "Track and keep promises", "core", "Core practice", "Fewer promises, all kept.", "Trust scores rise in the pulse."),
 ("Voluntary 360 feedback", "Anonymous feedback on how you lead", "opt", "Optional", "Leader chooses to take part.", "Leader acts on one theme."),
 ("Style stretch", "Try one new behaviour for a month", "opt", "Optional", "Adapt without pretending.", "Leader reflects on what fitted."),
 ("Sharing personal history", "Telling parts of your life story at work", "care", "Needs care", "By choice; a right to pass.", "Nobody feels exposed."),
 ("Authenticity and culture", "'Being yourself' looks different across cultures", "care", "Needs care", "Respect different styles; no single model.", "Leaders from all groups feel included."),
 ("AI reflection prompts", "AI offers questions, never personality labels", "care", "Needs care", "Private by default; no health or therapy advice.", "AI use is logged and reviewed."),
 ("One leadership script", "The programme does not impose one script", "limit", "Limit noted", "Shared values, own voice.", "Leaders explain decisions in their own words."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [SRC["auth"], SRC["ibarra"], SRC["goffee"], SRC["ccl"]]

NARR = dict(
 topic="authentic leadership",
 hero_p="From a leadership script to a leader's own voice: a programme that helps {seg0}, {seg1} and {seg2} know themselves, hold their values and lead honestly, at the same fictional enterprise as the other series.",
 card2=("From script to own voice", "Ten stages from knowing yourself to leading by example."),
 story_title="The Leader Who Read the Script",
 story_choose="Give every leader the same script for {event0}, let each leader say whatever they like, or agree the facts and values together and let each leader explain them in their own voice?",
 story_reveal="During {event0}, leaders read the same scripted message and {seg0} roll their eyes. With the third way, {a} agrees the facts and {rule} with all leaders, and {b} helps each one say it in their own words, including what they personally find hard. Questions get answered honestly, and people start asking more of them.",
 story_counter="Being authentic is not saying every thought out loud; it is being honest about what matters, in a way that fits the moment.",
 arch_lead="The programme starts with self-knowledge and the leader's story, then values, strengths and limits, then honest conversations and adapting without pretending, then trust and growing other authentic leaders.",
 flow=[("Know", "Myself"), ("Story", "Roots"), ("Values", "Not for trade"), ("Voice", "Own words"), ("Honesty", "Kind truth"), ("Trust", "Kept promises"), ("Example", "Lead first")],
 dims=["Knowing yourself, at your best and worst.", "Leading {seg0} honestly in your own voice.", "Trust and kept promises with people.",
       "Learning from feedback and other styles.", "Living by values that matter to you (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors speak in their own voice first"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Private by default; shared only by choice"),
         ("Feedback", "360 feedback facilitator", "Voluntary and anonymous"),
         ("Values", "Culture and values lead", "Shared values, many styles"),
         ("AI coaching aids", "AI governance lead", "AI asks questions; never labels people")],
 arch_note="Shared values and a single style are different things. Keep the values firm and let the style be each leader's own.",
 levels=["Describe how you lead honestly and tell your leadership story.",
         "Hold honest conversations with your team and keep your promises.",
         "Grow leaders across teams whose styles differ from yours.",
         "Design an authentic leadership programme for the enterprise, with feedback, guardrails, measures and a story."],
 next=[("Pre-Foundation", "Write three words you hope people use about your leadership."),
       ("Foundation", "Tell your leadership story to one trusted person."),
       ("Essentials", "Hold one honest conversation you have been avoiding."),
       ("Advanced", "Sponsor a leader whose style is different from yours."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, feedback, guardrails, measures and story. No change is claimed merely by completing a lesson.")],
 biz="People follow leaders they trust, and trust grows when leaders are honest, consistent and themselves. The programme asks for time, feedback and courage; it does not promise a number.",
 quote_t=["Be yourself.", "Speak true.", "Keep promises.", "Own mistakes.", "Lead first."],
 utility=[("own-voice-check", "Check a message is in the leader's own words and still matches the agreed facts."),
          ("promise-count-check", "Check a leader has not made more promises than they can keep this month."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: the scripted message", "A leader reads a script word for word. Talk through how to keep the facts and use their own voice."),
        ("Leadership moment: authenticity as an excuse", "A leader says 'that's just how I am' after hurting someone. Talk through how a peer responds."),
        ("Leadership moment: AI labels", "An AI aid calls a leader 'inauthentic'. Talk through how the leader and the AI owner respond.")],
 search_ph="e.g. story, honesty, promise",
)
HUB_QUOTES = ["Eleven sectors, one standard: lead as yourself, true to shared values.", "Context changes by industry; honesty travels.", "Learn from every sector and copy none blindly.",
              "Different styles, same values.", "Compare cases to sharpen your own judgement.", "Every sector needs leaders who keep their word.", "Be yourself, on purpose."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there speak in their own voice.", "I lead as myself, with honesty.",
              "I see trusted leaders in every sector.", "I am grateful for leaders who told me the truth.")
