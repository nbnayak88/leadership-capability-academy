"""LIT03 · IDT3 Architecting Emotional Freedom. Workplace emotional intelligence and composure. Illustrative leadership learning design."""
from lit_content import BASE_ROLES, SRC

CODE = "LIT03"
CR = "EMO03"
RG = "Composure programme role"
SLUG = "emotional-freedom"

STAGES = ["Naming emotions", "Triggers and patterns", "The pause", "Calm under pressure", "Empathy",
          "Hard conversations", "Leading in a crisis", "Recovery and energy", "Emotionally safe teams", "Steady presence"]

TEMPLATES = {
 0: ["Name the emotion you feel at three points in a working day with {seg}, using a precise word, not just 'fine' or 'stressed'.",
     "Notice how emotions show up in your body before a tough meeting with {seg2}.",
     "Tell one trusted colleague in {seg3} how you are really feeling, by choice.",
     "After {event}, write down which emotions you felt and which ones you showed."],
 1: ["List three situations with {seg} that reliably trigger a strong reaction in you.",
     "Notice the story you tell yourself when {seg2} push back.",
     "Spot one pattern in how you react under pressure, and when it helps or hurts.",
     "Ask a peer which of your reactions {seg3} find hardest to work with."],
 2: ["Practise a ten-second pause before you reply to a heated message from {seg}.",
     "Agree a simple signal with {seg2} for 'let's pause and come back to this'.",
     "Use the pause to choose your response with {seg3}, not to hide how you feel.",
     "Notice one moment this week when pausing changed the outcome."],
 3: ["Stay calm and clear when {event} puts {seg} under pressure, and say what you know and do not know.",
     "Use slow breathing or a short walk before a high-stakes decision with {seg2}.",
     "Keep your tone steady in {chan} even when the news is bad.",
     "After a pressured day with {seg3}, note what helped you stay steady."],
 4: ["In one conversation a day with {seg}, listen to understand before you reply.",
     "Name what a colleague in {seg2} might be feeling, and check whether you are right.",
     "Notice when you dismiss someone's feelings in {seg3}, and repair it.",
     "Show empathy without taking on someone else's problem as your own."],
 5: ["Prepare a hard conversation with {seg} by writing the facts, your feelings and what you want.",
     "Open a hard conversation with {seg2} calmly, and stay with silence.",
     "Give difficult news to {seg3} kindly and clearly, without softening the facts away.",
     "After a hard conversation, check in with the other person a day later."],
 6: ["Keep {seg} informed during {event} with short, calm updates.",
     "Hold your own fear in a crisis so that {seg2} can focus on the work.",
     "Make sure people in {seg3} know where to get support after a distressing event.",
     "After a crisis, give people time and space before you ask for lessons."],
 7: ["Plan short recovery breaks into busy weeks with {seg}.",
     "Notice early signs of your own exhaustion and act on them.",
     "Protect rest for {seg2} after a peak such as {event}.",
     "Model taking leave and switching off, so {seg3} feel able to do the same."],
 8: ["Make it safe in {chan} for {seg} to say they are struggling.",
     "Respond to a raised concern from {seg2} with thanks, not defensiveness.",
     "Know how to guide someone in {seg3} to the employee assistance service without prying.",
     "Notice who goes quiet in {seg}, and check in privately."],
 9: ["Be the same steady person with {seg} on good days and bad days.",
     "Ask for honest feedback on how calm you seem under pressure.",
     "Mentor one leader in {seg2} on staying steady in hard moments.",
     "Each quarter, reflect on what keeps you emotionally free and what pulls you off balance."],
}
VIEWS = ["the emotions they noticed in a working day", "one trigger and the pattern behind it", "how the pause works for them",
         "how they stayed calm during {event}", "how they show empathy to {seg}", "how they prepared a hard conversation",
         "how they kept people informed in a crisis", "their recovery plan for busy weeks", "how they make it safe to say 'I'm struggling'",
         "what keeps them steady"]
STAGE_ACTION = ["name an emotion precisely", "spot a trigger pattern", "pause before reacting", "stay calm under pressure",
                "listen with empathy", "hold a hard conversation", "give calm updates in a crisis", "plan recovery time",
                "respond well to a raised concern", "stay steady on bad days"]

ROLES = BASE_ROLES + [
 ("Composure Coach", "Business Architect", ["running one-to-one sessions", "keeping sessions confidential", "referring people for extra support"]),
 ("Employee Assistance Liaison", "Security Architect", ["explaining what the employee assistance service offers", "keeping referrals private", "checking access for shift workers"]),
 ("Crisis Communication Lead", "UI-UX Architect", ["drafting calm crisis updates", "keeping messages honest", "sharing where to find support"]),
]
USECASES = [
 ("Emotion Word Finder", "Draft", 0, "AI Reflection Companion Owner", "Offers a list of precise emotion words to help a leader name what they feel.", "Tell the leader what they feel", "The leader chooses the word."),
 ("Trigger Pattern Prompter", "Draft", 1, "Composure Coach", "Asks questions that help a leader spot their own trigger patterns.", "Diagnose a condition", "Reflection only."),
 ("Pause Reminder", "Monitor", 2, "Learning Experience Designer", "Gives an opt-in reminder to pause before replying to a message the leader flags.", "Read messages the leader did not share", "Opt-in only."),
 ("Calm Update Drafter", "Draft", 6, "Crisis Communication Lead", "Drafts short, calm, honest updates during a crisis from facts the leader supplies.", "Send updates", "The leader checks and sends."),
 ("Hard Conversation Planner", "Recommend", 5, "Line Manager Partner", "Suggests a structure for a hard conversation: facts, feelings, request.", "Hold the conversation", "The leader decides."),
 ("Empathy Check", "Draft", 4, "AI Coaching Content Reviewer", "Offers questions to check how another person might be feeling.", "Guess a person's private feelings as fact", "Suggestions only."),
 ("Recovery Planner", "Recommend", 7, "Wellbeing Partner", "Suggests recovery breaks in a busy week the leader describes.", "Give medical advice", "Planning only."),
 ("Support Signposter", "Monitor", 8, "Employee Assistance Liaison", "Points to the employee assistance service and qualified help when a concern is raised.", "Counsel the person", "Refers to people."),
 ("Wellbeing Boundary Guard", "Monitor", 6, "AI Privacy and Wellbeing Guardian", "Stops the AI conversation and points to qualified help if distress or a safety concern appears.", "Give therapy or medical advice", "Refers to people; stops the AI conversation."),
 ("Steadiness Reflection Summariser", "Draft", 9, "AI Progress Narrative Steward", "Summarises, with permission, what helped a leader stay steady this quarter.", "Share reflections without consent", "Private by default."),
 ("Fair Support Check", "Monitor", 8, "Responsible AI and Fairness Auditor", "Checks whether support offers reach all groups, including shift and field workers.", "Rank people", "Reports patterns, not people."),
 ("Peer Circle Agenda Builder", "Recommend", 3, "Peer Circle Host", "Suggests an agenda for a peer circle on staying calm under pressure.", "Record people", "Opt-in only."),
]
BENEFIT = ["the leader names emotions precisely", "triggers are known before they take over", "responses are chosen, not automatic",
           "pressure does not spread through the team", "people feel understood", "hard conversations happen kindly and clearly",
           "people stay informed and supported in a crisis", "energy recovers after peaks", "people can say they are struggling",
           "the leader is steady on good and bad days"]

OFFERS = ["the ten-second pause", "the calm crisis update", "the hard-conversation plan"]
TENSION = ("{a} wants leaders to 'stay positive' and never show worry during {event0}; "
           "{b} says {seg0} can tell when they are being managed, and need honest, calm leaders who admit what they do not know.")
SCOPE = "Emotional intelligence and composure for {seg0}, {seg1} and {seg2}: naming emotions, pausing, empathy and calm under pressure, linked to {rule}."
SOFT = {}
Q = ["Name it to tame it.", "Pause, then choose.", "Calm is contagious.", "Feel it, don't dump it."]
PRACTICES = [
 ("Naming emotions", "Use precise words for what you feel, three times a day", "core", "Core practice", "Private journal or phone note.", "Leaders use more precise words."),
 ("The pause", "Ten seconds before replying under pressure", "core", "Core practice", "Breathe, then choose a response.", "Fewer replies the leader regrets."),
 ("Listening to understand", "Listen first, then reply", "core", "Core practice", "One conversation a day.", "People say they feel heard."),
 ("Hard-conversation plan", "Facts, feelings, request", "core", "Core practice", "Write it before the meeting.", "Hard conversations happen sooner."),
 ("Calm crisis updates", "Short, honest updates during {event0}", "core", "Core practice", "Say what you know and do not know.", "People trust the updates."),
 ("Recovery breaks", "Planned rest after peaks", "opt", "Optional", "Leaders model leave and switching off.", "Leave is actually taken."),
 ("Breathing or walking", "Simple ways to settle before a decision", "opt", "Optional", "Choose what works for you.", "Leaders report feeling steadier."),
 ("Talking about feelings at work", "Sharing emotions with colleagues", "care", "Needs care", "Always by choice; a right to pass.", "Nobody feels pushed to share."),
 ("Distress or crisis", "When someone is struggling or unsafe", "care", "Needs care", "Guide to the employee assistance service or emergency help; leaders are not counsellors.", "People know where help is."),
 ("AI reflection prompts", "AI offers words and questions, never diagnoses", "care", "Needs care", "Private by default; stops and refers if distress appears.", "AI use is logged and reviewed."),
 ("Therapy", "The programme is not therapy or counselling", "limit", "Limit noted", "Refer to qualified people.", "No leader acts as a therapist."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [SRC["goleman"], SRC["agility"], SRC["who"], SRC["ccl"]]

NARR = dict(
 topic="emotional intelligence and composure",
 hero_p="From reacting to responding: a leadership programme that helps {seg0}, {seg1} and {seg2} name their emotions, pause before they act and stay calm and kind under pressure, at the same fictional enterprise as the other series.",
 card2=("From reacting to responding", "Ten stages from naming emotions to a steady presence."),
 story_title="The Leader Who Was Always Fine",
 story_choose="Tell leaders to stay positive and hide worry, let leaders vent their stress on the team, or help leaders name what they feel, pause, and share honest, calm updates?",
 story_reveal="During {event0}, a leader tells {seg0} that everything is fine, and the team stops believing the updates. With the third way, {b} coaches leaders to say what they know, what they do not know and when the next update comes. {a} sees that calm honesty steadies the team more than forced cheer, within {rule}.",
 story_counter="A leader who never shows any feeling is not always calm; people may simply have learned not to bring them bad news.",
 arch_lead="The programme moves from the inside out: naming emotions and triggers, the pause, calm under pressure, then empathy, hard conversations and crisis leadership, then recovery and an emotionally safe team. Leaders are not counsellors; qualified help is always one step away.",
 flow=[("Name", "Precise words"), ("Notice", "Triggers"), ("Pause", "Choose"), ("Calm", "Under pressure"), ("Empathy", "Understand"), ("Recover", "Energy"), ("Steady", "Presence")],
 dims=["Knowing and naming your own emotions.", "Leading {seg0} calmly through pressure and hard conversations.", "Empathy and emotionally safe relationships.",
       "Learning the skills of emotional intelligence.", "Inner calm and meaning in hard times (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors model honest, calm updates"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Private by default; shared only by choice"),
         ("Support pathway", "Employee assistance liaison", "Leaders signpost; qualified people support"),
         ("Wellbeing guardrails", "Wellbeing partner", "Watch for overload; never diagnose"),
         ("AI coaching aids", "AI governance lead", "AI offers words; stops and refers if distress appears")],
 arch_note="Leading calmly and treating someone's distress are different jobs. Leaders do the first and guide people to qualified help for the second.",
 levels=["Name your emotions precisely and practise the pause.",
         "Hold calm, kind hard conversations and make it safe for your team to say they are struggling.",
         "Lead calmly through a crisis across teams, with honest updates and a clear support pathway.",
         "Design an emotional intelligence programme for the enterprise, with support pathways, guardrails, measures and a story."],
 next=[("Pre-Foundation", "Learn twenty precise emotion words."),
       ("Foundation", "Name your emotions three times a day for two weeks."),
       ("Essentials", "Plan and hold one hard conversation with care."),
       ("Advanced", "Lead calm updates through a difficult period across teams."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, support pathway, guardrails, measures and story. No change is claimed merely by completing a lesson.")],
 biz="Calm, emotionally intelligent leaders hold better conversations, keep trust in a crisis and help people ask for support early. The programme asks for time, practice and a clear support pathway; it does not promise a number.",
 quote_t=["Name it.", "Pause.", "Choose your response.", "Listen first.", "Stay steady."],
 utility=[("private-by-default-check", "Check a planned activity keeps reflections private unless the leader chooses to share."),
          ("calm-update-check", "Check a crisis update says what is known, what is not known and when the next update comes."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: forced cheer", "A leader tells the team everything is fine when it is not. Talk through a more honest, calm update."),
        ("Leadership moment: someone is struggling", "A team member says they cannot cope. Talk through how the leader listens and signposts help without prying."),
        ("Leadership moment: AI diagnoses", "An AI aid suggests a leader is 'burned out'. Talk through how the leader and the AI owner respond.")],
 search_ph="e.g. pause, empathy, crisis",
)
HUB_QUOTES = ["Eleven sectors, one skill: respond, don't react.", "Context changes by industry; calm travels.", "Learn from every sector and copy none blindly.",
              "Calm is contagious.", "Compare cases to sharpen your own judgement.", "Every sector needs leaders who stay steady.", "Feel it, name it, choose."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there stay calm under pressure.", "I respond with calm and kindness.",
              "I see steady leaders in every sector.", "I am grateful for the people who stayed calm for me.")
