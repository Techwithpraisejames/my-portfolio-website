"""The content model.

Edit this file to add or change work, case studies, services, insights, and
proof. No component code needs to change. Anything not yet real is a clearly
marked [ADD ...] placeholder. Never fabricate clients, metrics, or quotes.
"""

# ------------------------------------------------------------------ proof

CLIENTS = ["Actian", "Bright Data", "Zenrows", "ToolJet"]

# Article formats used by the /work filter and work-card labels.
FORMATS = [
    "Benchmark",
    "Developer Tutorial",
    "Architecture Guide",
    "Thought Leadership",
    "Explainer",
]

# ------------------------------------------------------------------ work

WORK = [
    {
        "title": "How to Build a Local RAG Application with Python and Ollama",
        "url": "https://dev.to/techwithpraisejames/how-to-build-a-local-rag-application-with-python-and-ollama-4ab8",
        "publication": "DEV.to",
        "format": "Developer Tutorial",
        "services": ["developer-tutorials"],
        "summary": "A complete local RAG stack built with Python, Ollama, LlamaIndex, Actian VectorAI DB, Docker Compose, and Phoenix tracing.",
        "personal_note_label": "What I built",
        "personal_note": "I connected retrieval, local generation, vector storage, and tracing in one reproducible Docker Compose stack.",
        "featured": True,
    },
    {
        "title": "How to Build a Semantic Image Search Engine with CLIP and Python",
        "url": "https://dev.to/techwithpraisejames/how-to-build-a-semantic-image-search-engine-with-clip-and-python-4d06",
        "publication": "DEV.to",
        "format": "Developer Tutorial",
        "services": ["developer-tutorials"],
        "summary": "A local semantic image search engine for text-to-image and image-to-image retrieval using CLIP, cached embeddings, and cosine similarity.",
        "personal_note_label": "What I built",
        "personal_note": "I built both search paths and a cache that refreshes when the local image collection changes.",
        "featured": True,
    },
    {
        "title": "Best Apify Alternative for Large-Scale Scraping",
        "url": "https://www.zenrows.com/blog/best-apify-alternative-for-large-scale-scraping",
        "publication": "Zenrows",
        "format": "Benchmark",
        "services": ["product-led-content"],
        "summary": "An original benchmark of 200 requests across 7 targets, comparing performance and cost for large-scale scraping.",
        "personal_note_label": "Editorial choice",
        "personal_note": "I showed the method before the verdict so readers could assess the result.",
        "featured": True,
    },
    {
        "title": "Build a Stateful Web Research Agent with Zenrows and LangGraph",
        "url": "https://dev.to/zenrows/how-to-build-a-stateful-web-research-agent-with-zenrows-and-langgraph-1co7",
        "publication": "DEV.to",
        "format": "Developer Tutorial",
        "services": ["developer-tutorials"],
        "summary": "A tutorial for building a stateful research agent with LangGraph, retry logic, and live web scraping.",
        "personal_note_label": "Tutorial goal",
        "personal_note": "I built the tutorial around a complete path from setup to a working agent.",
        "featured": True,
    },
    {
        "title": "Best Browserbase Alternative for Protected Web Access",
        "url": "https://www.zenrows.com/blog/best-browserbase-alternative-for-protected-web-access",
        "publication": "Zenrows",
        "format": "Benchmark",
        "services": ["product-led-content"],
        "summary": "A benchmark of Zenrows and Browserbase across four protected targets, comparing success rates, cost, and developer experience.",
        "personal_note_label": "What I tested",
        "personal_note": "I tested both platforms on the same protected targets and reported the method alongside the results.",
        "featured": False,
    },
    {
        "title": "5 Edge AI Architecture Patterns for Disconnected Environments",
        "url": "https://dev.to/actiandev/5-edge-ai-architecture-patterns-for-disconnected-environments-27of",
        "publication": "Actian / DEV.to",
        "format": "Architecture Guide",
        "services": ["technical-articles"],
        "summary": "An architecture guide for running AI at the edge with no cloud connection required.",
        "personal_note_label": "What pulled me in",
        "personal_note": "Different industries were solving the same offline AI problem without shared language.",
        "featured": True,
    },
    {
        "title": "What's Changing in Vector Databases in 2026",
        "url": "https://dev.to/actiandev/whats-changing-in-vector-databases-in-2026-3pbo",
        "publication": "Actian / DEV.to",
        "format": "Thought Leadership",
        "services": ["technical-thought-leadership"],
        "summary": "A market analysis of the vector database landscape and where it is heading.",
        "featured": True,
    },
    {
        "title": "Integrating Zenrows into smolagents for Production Web Access",
        "url": "https://www.zenrows.com/blog/zenrows-smolagents",
        "publication": "Zenrows",
        "format": "Developer Tutorial",
        "services": ["developer-tutorials", "product-led-content"],
        "summary": "A step-by-step guide to swapping smolagents' default web tool for a Zenrows-powered one so AI agents can read JavaScript-rendered and bot-protected pages.",
        "personal_note_label": "Problem I solved",
        "personal_note": "I focused on the production gaps left by the default web tool.",
        "featured": True,
    },
    {
        "title": "A CTO's 5-Phase Roadmap to AI-Native Internal Tools",
        "url": "https://dev.to/bennykillua/a-ctos-5-phase-roadmap-to-ai-native-internal-tools-and-why-most-pilots-stall-5ea5",
        "publication": "DEV.to",
        "format": "Thought Leadership",
        "services": ["technical-thought-leadership"],
        "summary": "Why most AI pilot programs stall before production, and a phased plan that avoids it.",
        "featured": False,
    },
    {
        "title": "Integrating Web Data into AI Knowledge Graphs",
        "url": "https://data4ai.com/blog/use-case-deep-dives/integrating-web-data-into-ai-knowledge-graphs/",
        "publication": "Data4AI",
        "format": "Developer Tutorial",
        "services": ["developer-tutorials"],
        "summary": "A use-case deep dive on building and maintaining knowledge graphs from live web data.",
        "featured": False,
    },
    {
        "title": "State of Vector Database, Q2 2026",
        "url": "https://medium.com/actian-for-developers/vector-database-news-2026-5d707384be6b",
        "publication": "Actian / Medium",
        "format": "Thought Leadership",
        "services": ["technical-thought-leadership"],
        "summary": "A roundup of the biggest vector database developments and shifts of the quarter.",
        "featured": False,
    },
    {
        "title": "The Cold Start Problem in Recommender Systems",
        "url": "https://www.freecodecamp.org/news/cold-start-problem-in-recommender-systems/",
        "publication": "freeCodeCamp",
        "format": "Explainer",
        "services": ["technical-articles"],
        "summary": "How recommender systems handle new users and items with no history to learn from.",
        "featured": False,
    },
    {
        "title": "Adversarial Machine Learning: Keeping Bad Actors from Compromising AI Models",
        "url": "https://hackernoon.com/adversarial-machine-learning-is-preventing-bad-actors-from-compromising-ai-models",
        "publication": "HackerNoon",
        "format": "Explainer",
        "services": ["technical-articles"],
        "summary": "An examination of common attacks against machine learning models and the defenses used against them.",
        "featured": True,
    },
    {
        "title": "Explainable AI (XAI): Making Sense of AI Decisions",
        "url": "https://medium.com/@techwithpraisejames/explainable-artificial-intelligence-xai-making-sense-of-ai-decisions-5fa655655490",
        "publication": "Medium",
        "format": "Explainer",
        "services": ["technical-articles"],
        "summary": "An introduction to methods for interpreting how AI systems reach their decisions.",
        "featured": False,
    },
]

# ------------------------------------------------------------------ case studies

CASE_STUDIES = [
    {
        "slug": "zenrows-large-scale-scraping-benchmark",
        "title": "A Reproducible Benchmark for Large-Scale Web Scraping",
        "client": "Zenrows",
        "service": "product-led-content",
        "summary": "A reproducible benchmark comparing scraping platforms across performance, success rate, and cost.",
        "brief": "Zenrows needed a comparison for engineering teams evaluating scraping infrastructure at scale. The article had to give readers enough methodology and data to assess the result themselves.",
        "challenge": "The piece needed a fair test methodology, several protected targets, and transparent reporting across performance and cost.",
        "approach": "Ran a defined test of 200 requests across 7 target sites, compared the platforms on performance and cost, and documented the method so a reader could reproduce it.",
        "work": "A benchmark article on the Zenrows blog with the methodology, test results, cost analysis, and guidance for choosing between the platforms.",
        "outcome": "Published as Zenrows' reference comparison for large-scale scraping, and ranks in search for \"Apify vs Zenrows\" and related evaluation queries.",
        "demonstrates": "Benchmark design, reproducible testing, cost analysis, and product content grounded in measured results.",
        "quotes": [
            {"quote": "Incredible as usual!", "name": "Henry Bassey", "role": "Head of Content at Hackmamba"},
        ],
    },
    {
        "slug": "edge-ai-architecture-patterns",
        "title": "Turning a Fragmented Topic Into Five Usable Architecture Patterns",
        "client": "Actian",
        "service": "technical-articles",
        "summary": "An architecture guide that organized the scattered field of disconnected edge AI into five named, comparable patterns engineers could design against.",
        "brief": "Actian wanted to reach engineers building AI for places where cloud connectivity cannot be assumed, like mining, offshore energy, manufacturing, and defense, and to establish authority on edge and offline-first data architecture.",
        "challenge": "The relevant patterns were spread across separate industries and rarely named or compared. The article needed to connect those examples to the decisions an architect makes when cloud connectivity is unavailable.",
        "approach": "Researched how inference and control run offline across those industries, then organized the findings into five patterns. Each pattern explains its constraints, trade-offs, and suitable environments.",
        "work": "A long-form architecture guide on Actian's developer blog, structured so a reader can match their own connectivity and data-sovereignty constraints to a pattern.",
        "outcome": "Published on Actian's developer blog, where it ranks number one in search for the \"edge AI architecture\" keyword.",
        "demonstrates": "Synthesis of a fragmented topic into an original, usable framework, and architecture-level technical writing for a specialist engineering audience.",
        "quotes": [
            {"quote": "Great piece as usual, overall.", "name": "Henry Bassey", "role": "Head of Content at Hackmamba"},
        ],
    },
    {
        "slug": "vector-database-market-shifts",
        "title": "Turning Vector Database Market Shifts Into an Architecture Decision Framework",
        "client": "Actian",
        "service": "technical-thought-leadership",
        "summary": "A research-backed analysis of the forces reshaping vector databases and what they mean for infrastructure decisions in 2026.",
        "brief": "Actian needed an article that explained how the vector database market was changing and what those changes meant for teams building AI applications.",
        "challenge": "The topic covered several connected shifts, including database consolidation, agent-driven query volume, infrastructure costs, and the limited support for edge deployments. The article needed to connect these developments without becoming a news roundup or a list of vendor claims.",
        "approach": "Researched market acquisitions, database benchmarks, pricing models, deployment constraints, and emerging workload patterns. Organized the findings around three market forces, compared purpose-built vector databases with PostgreSQL and pgvector, and created a decision framework based on scale, performance, cost, and deployment requirements.",
        "work": "A long-form analysis published on Actian's developer blog, covering the move toward relational databases, the effect of AI agents on database workloads, and the remaining gap in edge and offline vector infrastructure.",
        "outcome": "The article ranks on Google's first page for \"vector database news 2026,\" and Claude is its second-highest traffic source.",
        "demonstrates": "Technical market research, infrastructure analysis, search-driven content, and the ability to turn several industry developments into a practical decision framework.",
        "resource_url": "https://dev.to/actiandev/whats-changing-in-vector-databases-in-2026-3pbo",
        "resource_label": "Read the article",
        "quotes": [
            {
                "quote": "The piece is strong, well-structured, and aligns amazingly with the brief.",
                "name": "Blessing Anyebe",
                "role": "Head of Operations at Hackmamba",
            },
        ],
    },
    {
        "slug": "cross-functional-impact-research",
        "title": "What Senior Technical Writers Know About Cross-Functional Impact",
        "client": "Independent community research project",
        "service": "technical-thought-leadership",
        "summary": "Research based on interviews with nine senior technical writers about their work across product, engineering, support, and internal communication.",
        "brief": "The project set out to document how senior technical writers contribute across teams and how they describe that contribution to the people who manage them.",
        "challenge": "The value of the role is often spread across product decisions, support, engineering, and internal communication, which makes it difficult to describe with a single metric or job description.",
        "approach": "Interviewed nine senior technical writers, including practitioners from companies such as Google and Mastercard. Coded the interviews for recurring themes and used those themes to build the final narrative.",
        "work": "A long-form resource built around the interview findings, published and distributed to the technical writing community.",
        "outcome": "The resource sparked sustained discussion among senior practitioners on LinkedIn, reached around 700 technical writers, and shifted how several of them framed the value of the role inside their own organizations.",
        "demonstrates": "Original research design, expert interviews, thematic analysis, and an argument built from primary sources.",
        "resource_url": "https://drive.usercontent.google.com/u/2/uc?id=1186xYxB2RtNuwsPwWPBzavyCLjBQ79tI&export=download",
        "resource_label": "Read the resource",
        "quotes": [
            {
                "quote": "It should be required reading for anyone who still thinks technical writing is just a finishing step. The value is invisible by design and this makes it visible.",
                "name": "Adrian Ashley",
                "role": "Senior Technical Writer",
            },
            {
                "quote": "This made the invisible value of technical writers visible.",
                "name": "Kelley Bennett",
                "role": "Senior Technical Writer",
            },
        ],
    },
]

# ------------------------------------------------------------------ services

SERVICES = [
    {
        "slug": "technical-articles",
        "title": "Technical Articles",
        "card": "Explainers, architecture guides, benchmarks, and industry analysis written for technical readers.",
        "tagline": "Technical articles built from research, testing, and subject-matter expertise.",
        "what_it_is": "Long-form articles that explain a technology, architecture, or problem space. Formats include explainers, architecture guides, benchmarks, industry analysis, and educational series.",
        "who_for": "AI and developer tool companies publishing for engineers, technical decision-makers, and buyers who evaluate products in detail.",
        "deliverables": [
            "Explainer and \"what is\" articles",
            "Architecture and system deep dives",
            "Research-backed and benchmark-driven pieces",
            "Industry and market analysis",
            "Educational series and evergreen reference content",
        ],
        "approach": "I read the documentation, test the product, review primary sources, and speak with engineers when the assignment requires it. The outline then connects that research to the question the reader came to answer.",
    },
    {
        "slug": "developer-tutorials",
        "title": "Developer Tutorials",
        "card": "Tested API, SDK, and integration guides that take developers from setup to a working result.",
        "tagline": "Developer tutorials tested from setup to final output.",
        "what_it_is": "Hands-on guides for APIs, SDKs, integrations, and implementation workflows. Each tutorial is tested from the stated prerequisites to the expected result.",
        "who_for": "Developer tool companies, API-first products, and platforms whose adoption depends on a smooth first integration.",
        "deliverables": [
            "How-to and getting-started guides",
            "API and SDK tutorials",
            "Integration and implementation guides",
            "End-to-end technical walkthroughs",
            "Sample projects and runnable code",
        ],
        "approach": "Every step is run in a clean environment before it ships. Code is complete and copy-pasteable, error states are named, and the reader always knows what success looks like at each stage.",
    },
    {
        "slug": "product-led-content",
        "title": "Product-Led Content",
        "card": "Use cases, comparisons, and workflow guides that show where a product fits and how developers can use it.",
        "tagline": "Product content grounded in the developer's workflow.",
        "what_it_is": "Technical use cases, product tutorials, comparisons, workflow guides, migration guides, and feature articles connected to a task the reader needs to complete.",
        "who_for": "Product and marketing teams at technical companies that need readers to understand where the product fits before they evaluate or adopt it.",
        "deliverables": [
            "Technical use cases and solution guides",
            "Product tutorials and workflow guides",
            "Honest comparison and alternative pieces",
            "Migration and adoption guides",
            "Feature deep dives tied to real jobs to be done",
        ],
        "approach": "I start with the reader's workflow, identify the decision or task the article supports, and show the product in that context. Comparisons state the test conditions and explain which use cases favor each option.",
    },
    {
        "slug": "technical-thought-leadership",
        "title": "Technical Thought Leadership",
        "card": "Research-backed articles that turn experience, data, or a technical position into a clear argument.",
        "tagline": "Technical thought leadership with a defined argument and supporting evidence.",
        "what_it_is": "Founder articles, technical essays, industry analysis, and research interpretation built around a position the author can defend.",
        "who_for": "Founders, DevRel leads, and technical executives who want to publish a position grounded in their work, data, or view of the market.",
        "deliverables": [
            "Founder and executive POV pieces",
            "Technical essays and argument-driven articles",
            "Industry analysis and trend interpretation",
            "Research interpretation and commentary",
            "Narrative-driven category positioning",
        ],
        "approach": "I interview the author, identify the central claim, test it against the available evidence, and write the reasoning so readers can follow how the conclusion was reached.",
    },
    {
        "slug": "technical-content-distribution",
        "title": "Technical Content Distribution",
        "card": "Organic distribution across developer communities and social platforms to help published content reach the right readers.",
        "tagline": "Put technical content in front of the developers it was written for.",
        "what_it_is": "Distribution for published technical content across developer communities, Reddit, LinkedIn, X, and other relevant channels.",
        "who_for": "AI and developer tool companies that want their articles to reach developers beyond search.",
        "deliverables": [
            "Distribution strategy and channel selection",
            "Platform-specific social copy",
            "Organic seeding in relevant developer communities",
            "Discussion monitoring and follow-up",
            "Performance reporting and iteration",
        ],
        "approach": "I adapt the core idea to each platform and share it where the topic already fits. Each post leads with the problem or insight, giving developers a reason to join the discussion and read the full article.",
        "proof": "300K+ impressions across LinkedIn and X in three months.",
    },
]

# ------------------------------------------------------------------ insights / newsletter

NEWSLETTER = {
    "name": "Tech & Storytelling",
    "url": "https://techwithpraisejames.substack.com/",
    "pitch": "A newsletter for technical writers who want to become better storytellers.",
}

INSIGHTS = [
    {
        "title": "The Hierarchy of Technical Content",
        "url": "https://techwithpraisejames.substack.com/p/the-hierarchy-of-technical-content",
        "category": "Craft",
        "date": "[ADD DATE]",
        "summary": "A model for ranking technical content by how much work it does for the reader.",
    },
    {
        "title": "Bridging Product and People in Technical Writing",
        "url": "https://techwithpraisejames.substack.com/p/bridging-product-and-people-in-technical",
        "category": "Craft",
        "date": "[ADD DATE]",
        "summary": "Writing that serves the product and the person using it at the same time.",
    },
    {
        "title": "The PTS Framework: Problem, Tension, Solution",
        "url": "https://techwithpraisejames.substack.com/p/the-pts-framework-problem-tension",
        "category": "Frameworks",
        "date": "[ADD DATE]",
        "summary": "A structure for technical pieces that keeps a reader moving through the argument.",
    },
    {
        "title": "The Questions You Ask Shape the Content",
        "url": "https://techwithpraisejames.substack.com/p/the-questions-you-ask-shape-the-content",
        "category": "Process",
        "date": "[ADD DATE]",
        "summary": "Why the interview and research questions decide how good the draft can be.",
    },
    {
        "title": "The 5C Framework for \"What Is\" Articles",
        "url": "https://techwithpraisejames.substack.com/p/the-5c-framework-for-what-is-articles",
        "category": "Frameworks",
        "date": "[ADD DATE]",
        "summary": "A repeatable way to write definition articles that do not read like a glossary.",
    },
    {
        "title": "How to Write Thought Leadership Content",
        "url": "https://techwithpraisejames.substack.com/p/how-to-write-thought-leadership-content",
        "category": "Craft",
        "date": "[ADD DATE]",
        "summary": "Lessons from building technical arguments through research, evidence, and published work.",
    },
]

# ------------------------------------------------------------------ testimonials

TESTIMONIALS = [
    {"quote": "Your content is the benchmark for others on the team.", "name": "Blessing", "role": "Head of Operations", "company": "Hackmamba", "visible": True},
    {"quote": "This is a strong piece. Love how technically grounded and exhaustive it is.", "name": "Henry", "role": "Head of Content", "company": "Hackmamba", "visible": True},
    {"quote": "It should be required reading for anyone who still thinks technical writing is just a finishing step. The value is invisible by design and this makes it visible.", "name": "Adrian Ashley", "role": "Senior Technical Writer", "company": "", "visible": True},
    {"quote": "Whenever I get a task of reviewing your document, it becomes one of my favourite activities. Amazing work as always.", "name": "Asjad", "role": "Developer Advocate", "company": "Hackmamba", "visible": True},
    {"quote": "You are amazing and so responsible. I will for sure ask for more of your services for other prototypes and events marketing.", "name": "Ornella", "role": "Founder and CEO", "company": "MindyMinds", "visible": True},
]

# ------------------------------------------------------------------ pillars / process

PILLARS = [
    {
        "title": "Technical depth",
        "body": "I read the documentation, test the product, review the source material, and speak with subject-matter experts when the project calls for it.",
    },
    {
        "title": "Technical judgment",
        "body": "My background in mathematics and machine learning helps me question weak claims, follow technical reasoning, and find the part readers need explained.",
    },
    {
        "title": "Structure",
        "body": "I give each piece a clear argument and build the explanation around what the reader needs to understand or do.",
    },
]

PROCESS = [
    {"title": "Understand", "body": "We agree on the reader, the goal, and the role the content needs to play."},
    {"title": "Research", "body": "I read the documentation, test the product, speak with subject-matter experts, and verify the claims."},
    {"title": "Structure", "body": "I define the central argument and build an outline that supports it."},
    {"title": "Write", "body": "The draft gives readers the context, explanation, and evidence they need."},
    {"title": "Refine", "body": "I review the piece for accuracy, logic, repetition, and unnecessary language."},
]

# ------------------------------------------------------------------ media / social

VIDEOS = [
    {
        "id": "VMNI1sekDx4",
        "title": "How Neural Networks Learn: Backpropagation Explained with PyTorch",
    },
    {
        "id": "I3C5fv1k0A8",
        "title": "Build a RAG Application with Python and Streamlit",
    },
    {
        "id": "oI4llQrDuqk",
        "title": "Build a Semantic Search Engine in Python",
    },
]
YOUTUBE_CHANNEL = "https://www.youtube.com/channel/UCwVDq2mG2FuNCRzAf-ypLvg"

SOCIALS = [
    {"name": "LinkedIn", "url": "https://www.linkedin.com/in/praise-james-608b91284"},
    {"name": "Instagram", "url": "https://www.instagram.com/techwithpraisejames"},
    {"name": "YouTube", "url": YOUTUBE_CHANNEL},
    {"name": "Newsletter", "url": "https://techwithpraisejames.substack.com/"},
    {"name": "Medium", "url": "https://medium.com/@techwithpraisejames"},
    {"name": "GitHub", "url": "https://github.com/Techwithpraisejames"},
    {"name": "X", "url": "https://x.com/causingheadache"},
]

CONTACT_EMAIL = "techwithpraisejames@gmail.com"

# The owner's own figures. Not re-derived, not added to. Adjust values here only.
METRICS = [
    {"value": "125K+", "label": "organic views across 50+ published articles"},
    {"value": "300K+", "label": "impressions across LinkedIn and X in three months"},
    {"value": "700+", "label": "subscribers for Mamba Brief, a developer-focused newsletter I grew in less than six months"},
]

PROJECT_TYPES = [
    "Technical article",
    "Developer tutorial",
    "Product-led content",
    "Thought leadership",
    "Technical content distribution",
    "Content strategy",
    "Other",
]


def find_service(slug: str):
    return next((s for s in SERVICES if s["slug"] == slug), None)


def find_case_study(slug: str):
    return next((c for c in CASE_STUDIES if c["slug"] == slug), None)


def featured_work(limit: int = 4):
    return [w for w in WORK if w.get("featured") and not w.get("placeholder")][:limit]


def real_work():
    return [w for w in WORK if not w.get("placeholder")]
