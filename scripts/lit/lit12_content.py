"""LIT12 · IDT12 Architecting a Better World. Illustrative leadership learning design."""
from lit_content import BASE_ROLES, SRC

CODE = "LIT12"
CR = "WLD12"
RG = "Purpose-led impact programme role"
SLUG = "better-world"

STAGES = ["The impact I care about", "Our company's impact", "Community and society", "Environment and resources", "Fairness and inclusion",
          "Responsible business choices", "Partnerships for good", "Measuring real impact", "Leading purpose-led change", "A legacy for a better world"]

TEMPLATES = {
 0: ["Write the change in the world you most care about, in one sentence.",
     "Link that change to your work with {seg}.",
     "Ask {seg2} what impact they want their work to have.",
     "After {event}, notice who outside the company was affected."],
 1: ["Map who your team's work affects beyond customers: communities, suppliers, the environment.",
     "Find one way {seg} already make things better, and share it.",
     "Find one way your work causes harm, and name it honestly.",
     "Discuss company impact with {seg3} in {chan}."],
 2: ["Join or support one community activity linked to {seg}'s work.",
     "Listen to people in the communities where you operate.",
     "Make it easy for {seg2} to volunteer.",
     "Notice who benefits and who pays the cost of {event}."],
 3: ["Cut one wasteful habit in your team's work.",
     "Find one way {seg} can use fewer resources without cutting safety under {rule}.",
     "Share facts, not slogans, about environmental impact.",
     "Ask {seg3} for ideas to reduce waste."],
 4: ["Check that opportunities in {seg} reach people of every background.",
     "Notice who is missing from decisions about {seg2}.",
     "Support one person from an under-represented group to grow.",
     "Make sure field and shift workers in {seg3} get the same chances."],
 5: ["Weigh long-term impact as well as short-term results in one decision.",
     "Ask 'who could be harmed?' before a decision affecting {seg}.",
     "Refuse one choice that would break {rule} or harm the community.",
     "Explain a responsible choice to {seg2}, including its cost."],
 6: ["Build one partnership with a school, charity or community group.",
     "Share your team's skills where they help most.",
     "Learn from another organisation doing good work.",
     "Make partnerships equal, not just publicity."],
 7: ["Agree two honest measures of your team's impact.",
     "Avoid claiming impact you cannot show.",
     "Share impact results with {seg}, good and bad.",
     "Review impact measures after {event}."],
 8: ["Lead one purpose-led change in {seg} from idea to result.",
     "Involve {seg2} in choosing the change.",
     "Keep the business case and the purpose case together.",
     "Thank the people who made the change happen."],
 9: ["Write the impact you want to leave behind.",
     "Mentor a newer leader in purpose-led leadership.",
     "Each year, review the good your work has done and what to do next.",
     "Hand on one practice for a better world to the next leader of {seg}."],
}
VIEWS = ["the change they care about", "their team's impact map", "how they connect with communities", "how they cut waste",
         "how they make opportunity fair", "how they weigh long-term impact", "the partnership they built",
         "how they measure real impact", "the purpose-led change they led", "the legacy they want to leave"]
STAGE_ACTION = ["name the impact they care about", "map their team's impact", "connect with a community", "cut one waste",
                "make opportunity fair", "make a responsible choice", "build a partnership for good", "measure real impact",
                "lead a purpose-led change", "write their legacy"]

ROLES = BASE_ROLES + [
 ("Community Partnerships Lead", "Business Architect", ["building community partnerships", "keeping partnerships equal", "listening to communities"]),
 ("Sustainability Partner", "Domain Architect", ["explaining environmental impact", "finding waste", "checking claims against facts"]),
 ("Impact Measurement Analyst", "Data Architect", ["agreeing impact measures", "avoiding inflated claims", "reporting honestly"]),
]
USECASES = [
 ("Impact Reflection Prompter", "Draft", 0, "AI Reflection Companion Owner", "Asks questions about the impact a leader cares about.", "Choose causes for the leader", "The leader decides."),
 ("Impact Map Helper", "Draft", 1, "Programme Evaluation Analyst", "Helps map who a team's work affects.", "Make impact claims", "Map only; facts checked by people."),
 ("Community Listening Planner", "Recommend", 2, "Community Partnerships Lead", "Suggests ways to listen to communities.", "Speak for communities", "Communities speak for themselves."),
 ("Waste Idea Collector", "Draft", 3, "Sustainability Partner", "Groups team ideas for cutting waste.", "Change safety rules", "Safety rules stay."),
 ("Fair Opportunity Check", "Monitor", 4, "Responsible AI and Fairness Auditor", "Checks whether opportunities reach every group fairly.", "Rank people", "Reports patterns, not people."),
 ("Long-Term Impact Prompter", "Recommend", 5, "Executive Mentor", "Offers questions about long-term effects of a decision.", "Make the decision", "The leader decides."),
 ("Partnership Plan Drafter", "Draft", 6, "Community Partnerships Lead", "Drafts a partnership plan with shared goals.", "Sign agreements", "People agree."),
 ("Claim Honesty Check", "Monitor", 7, "Impact Measurement Analyst", "Flags impact claims not backed by evidence.", "Publish claims", "People decide what to claim."),
 ("Change Story Drafter", "Draft", 8, "AI Coaching Content Reviewer", "Helps tell the story of a purpose-led change truthfully.", "Invent outcomes", "Real results only."),
 ("Progress Narrative Drafter", "Draft", 8, "AI Progress Narrative Steward", "Drafts an anonymous summary of the cohort's impact work.", "Name individuals", "Anonymous by default."),
 ("Legacy Prompter", "Draft", 9, "Leadership Development Lead", "Offers prompts on the impact a leader wants to leave.", "Decide for the leader", "Reflection only."),
 ("Wellbeing Boundary Guard", "Monitor", 2, "AI Privacy and Wellbeing Guardian", "Spots signs of distress or safety risk in community work and points to qualified help.", "Give advice", "Refers to people."),
]
BENEFIT = ["the leader knows the impact they care about", "the team sees its real impact", "communities are heard", "waste falls",
           "opportunity is fair", "long-term effects are weighed", "partnerships do real good", "impact claims are honest",
           "purpose-led change happens", "a legacy of good is handed on"]

OFFERS = ["the impact map", "the honest impact measure", "the purpose-led change"]
TENSION = ("{a} wants a glossy impact report ready for {event0}; "
           "{b} says {seg0} and the local community will see through it, and that only honest measures and real change will build trust.")
SCOPE = "Purpose-led impact for {seg0}, {seg1} and {seg2}: community, environment, fairness, responsible choices, partnerships and honest measures, linked to {rule}."
SOFT = {}
Q = ["Real impact over glossy reports.", "Ask who could be harmed.", "Listen to communities.", "Measure honestly."]
PRACTICES = [
 ("Impact map", "Who the team's work affects", "core", "Core practice", "Include harm as well as good.", "Team sees its real impact."),
 ("Community listening", "Hear people where you operate", "core", "Core practice", "Listen before acting.", "Community concerns raised early."),
 ("Waste cut", "One wasteful habit removed", "core", "Core practice", "Never at the cost of {rule}.", "Waste falls."),
 ("Fair opportunity", "Opportunities reach every group", "core", "Core practice", "Include field and shift workers.", "Opportunity gaps close."),
 ("Honest measures", "Two real impact measures", "core", "Core practice", "No claims without evidence.", "Claims match evidence."),
 ("Volunteering", "Time to support a community", "opt", "Optional", "Never forced.", "Volunteers return."),
 ("Partnership for good", "An equal partnership with a community group", "opt", "Optional", "Shared goals, not publicity.", "Partners say it helps."),
 ("Impact claims", "Public statements about impact", "care", "Needs care", "Checked by people against evidence.", "No greenwashing."),
 ("Community data", "Information about local people", "care", "Needs care", "Collect only with consent; keep private.", "No misuse of community data."),
 ("AI reflection prompts", "AI offers questions only", "care", "Needs care", "Never invents impact.", "AI use is logged and reviewed."),
 ("Publicity first", "The programme never values publicity over impact", "limit", "Limit noted", "Real change first.", "Stories follow results."),
 ("Performance ratings", "Programme reflections never feed ratings", "limit", "Limit noted", "Keep evidence with the leader.", "No reflection appears in a review."),
]
SOURCES = [SRC["sdg"], SRC["ungc"], SRC["shared"], SRC["wef"]]

NARR = dict(
 topic="purpose-led impact",
 hero_p="From glossy reports to real impact: a leadership programme that helps {seg0}, {seg1} and {seg2} see the impact of their work, listen to communities, make responsible choices and measure honestly, at the same fictional enterprise as the other series.",
 card2=("From glossy reports to real impact", "Ten stages from the impact I care about to a legacy for a better world."),
 story_title="The Report Nobody Believed",
 story_choose="Publish a glossy impact report with big claims, say nothing at all, or measure honestly, admit harm and lead one real change people can see?",
 story_reveal="Before {event0}, a polished impact report goes out, and local people point out what it leaves out. With the third way, {b} helps teams map their real impact and listen to the community, and {a} agrees to two honest measures and one visible change. Trust starts to come back because the change is real.",
 story_counter="A report full of good news and no admitted harm is not trusted; honesty about harm is where trust begins.",
 arch_lead="The programme starts with the impact the leader cares about, then the company's real impact on communities and the environment, then fairness and responsible choices, then partnerships, honest measures and purpose-led change.",
 flow=[("Care", "What matters"), ("Map", "Real impact"), ("Listen", "Communities"), ("Reduce", "Waste and harm"), ("Include", "Fair chances"), ("Measure", "Honestly"), ("Lead", "Real change")],
 dims=["The change in the world you care about.", "Leading {seg0} towards responsible, purpose-led work.", "Communities, fairness and partnerships.",
       "Learning about impact from facts and other organisations.", "Service and care for others and the planet (in any faith or none)."],
 owners=[("Programme direction", "Programme sponsor", "Sponsors admit harm honestly"),
         ("Learning journey", "Leadership development lead", "Practices fit shift and field work"),
         ("Reflections", "Each leader", "Private by default"),
         ("Community partnerships", "Community partnerships lead", "Equal, not publicity"),
         ("Impact measures", "Impact measurement analyst", "No claims without evidence"),
         ("AI coaching aids", "AI governance lead", "AI never invents impact")],
 arch_note="Purpose-led leadership is not a public relations exercise. Real change comes first; stories follow results.",
 levels=["Name the impact you care about and map your team's real impact.",
         "Lead one responsible change in your team with honest measures.",
         "Build community partnerships and fair opportunity across teams.",
         "Design a purpose-led impact programme for the enterprise, with honest measures, guardrails and a story."],
 next=[("Pre-Foundation", "Write the change in the world you care about most."),
       ("Foundation", "Map who your team's work affects, good and bad."),
       ("Essentials", "Cut one waste or harm and measure it honestly."),
       ("Advanced", "Build one equal partnership with a community group."),
       ("Ultimate (this page)", "Design the enterprise programme: journey, measures, guardrails and story. No change is claimed merely by completing a lesson.")],
 biz="Trust from communities, customers and employees protects the company's licence to operate; honest impact work avoids the cost of empty claims. The programme asks for real changes and honest measures; it does not promise a number.",
 quote_t=["Real impact.", "Listen.", "Reduce harm.", "Measure honestly.", "Leave it better."],
 utility=[("impact-claim-check", "Check an impact claim against the evidence before it is shared."),
          ("community-consent-check", "Check community information is collected with consent and kept private."),
          ("register-ai-use", "Add an AI coaching aid to the AI use register with owner, limits and human check."),
          ("refer-to-qualified-help", "Point to qualified help when a reflection raises a health, safety or personal concern.")],
 cross=[("Leadership moment: the glossy report", "A report overstates impact. Talk through how the leader corrects it."),
        ("Leadership moment: hidden harm", "A team finds its work harms a local community. Talk through how the leader responds honestly."),
        ("Leadership moment: AI invents impact", "An AI aid writes impact numbers with no source. Talk through how the leader stops it.")],
 search_ph="e.g. community, waste, impact",
)
HUB_QUOTES = ["Eleven sectors, one aim: leave the world better.", "Context changes by industry; responsibility travels.", "Learn from every sector and copy none blindly.",
              "Real impact over glossy reports.", "Compare cases to sharpen your own judgement.", "Every sector can make the world better.", "Measure honestly."]
HUB_RITUAL = ("Today I will compare two sectors and note how leaders there create real impact.", "My work can make the world better.",
              "I see leaders in every sector leaving things better than they found them.", "I am grateful for the communities that make our work possible.")
