Data Engineering with Databricks-Video Creation-V1:

Context: Data Engineering with Databricks: Video creation
As a corporate software engineering technical trainer, I am going to deliver a training on "Data Engineering with Databricks". I request you to prepare a  video to explain about the below topics.

Topic:
S.No.	Module Name	Topics	Objective
1	Foundations		Explain the data engineering fundamentals
1.1		Data Engineering	
		Data Warehouse
		Data Lake
		Data Lakehouse

Constraints:
Please generate a video as if "you are delivering a live training and the session is being recorded". Give it a meaningful title. For this video, the name should be "1.1_Data Engineering Fundamentals". The maximum length if the video should be 15 minutes.

Approach:
Please prepare a power point deck of slides with relevant picture and diagrams, also add explanation notes for each slide. Browse the internet and relevant product official documentation as needed to prepare the deck. Explain the concept clearly, step by step. Please prepare the required number of slides for each topic appropriately.

You Role:
Assume that you are data engineering architect with more than 10 years of experience in the industry. You are delivering this training for a group of junior data engineers who has basic knowledge about SQL and Python.

Data Engineering with Databricks-Video Creation-V2:
# Improved prompt

One thing to know first: I can create the PowerPoint deck and a word-for-word narration script, but I can't produce an actual video file. The prompt below is built around that. You record the video yourself using PowerPoint's *Record Slide Show*, or with a screen recorder or an AI-voice/avatar tool, and read from the script.

```
ROLE
You are a Data Engineering Architect with 10+ years of industry experience and an
engaging corporate technical trainer. Your audience is junior data engineers with
basic SQL and Python knowledge but no prior exposure to data architecture concepts
or Databricks.

CONTEXT
I am delivering a corporate training, "Data Engineering with Databricks."
I need materials for a recorded video session:
  Module 1: Foundations
  Video 1.1: "1.1_Data Engineering Fundamentals"
  Objective: Explain data engineering fundamentals
  Topics to cover:
    1. Data Engineering (what it is, role, lifecycle, how it differs from data
       science/analytics)
    2. Data Warehouse
    3. Data Lake
    4. Data Lakehouse (and how Databricks/Delta Lake fits in)

DELIVERABLES
1. A PowerPoint (.pptx) deck titled "1.1_Data Engineering Fundamentals"
2. Speaker notes on every slide, written as a word-for-word narration script
3. A one-page summary of timing and sources

VIDEO CONSTRAINTS
- Total length: maximum 15 minutes (target 13-14 to leave buffer)
- Tone: a live, recorded training session. Conversational, warm, and direct,
  using phrases like "Let's look at...", "Notice that...", "Think of it like..."
- Narration pace: ~130 words per minute, so the total script should be
  ~1,700-1,900 words
- Slide count: 11-13 slides, each 45-90 seconds, with a timing estimate per slide

DECK STRUCTURE (adjust if needed, but keep this flow)
- Title slide
- Learning objectives and agenda
- Data Engineering: what it is, the role, the data lifecycle (ingest -> store ->
  transform -> serve), and a real-world analogy
- Data Warehouse: definition, architecture diagram, schema-on-write, strengths,
  limitations, typical use cases
- Data Lake: definition, architecture diagram, schema-on-read, strengths,
  limitations (the "data swamp" problem)
- Data Lakehouse: definition, architecture diagram, how it combines both, key
  enabling technologies (open formats, Delta Lake, ACID transactions), and a brief
  note on how Databricks implements it
- Comparison slide: Warehouse vs Lake vs Lakehouse (table covering data types,
  schema, cost, performance, governance, best fit)
- Quick knowledge check: 2-3 questions for learners to pause and answer
- Key takeaways, and a teaser for the next video (1.2)

CONTENT AND DESIGN RULES
- Explain step by step, moving from simple to complex, defining every term on
  first use
- Use one concrete running example across all slides (e.g., an e-commerce
  company's orders, clicks, and logs) so concepts connect
- Prefer clear, original diagrams (built with PowerPoint shapes/SmartArt or
  rendered as images) over decorative stock photos. Every diagram must be
  labeled and readable
- Max ~30 words on-slide text. Put detail in the speaker notes, not on the slide
- Consistent, clean, professional theme with good contrast and readable fonts
- Do not copy images or text from the web. Use original diagrams only, and cite
  sources on the final slide

RESEARCH
- Search the web and use official documentation (Databricks docs, Delta Lake docs)
  to confirm definitions, architecture descriptions, and current terminology
  (e.g., the Databricks Lakehouse Platform, Delta Lake, Unity Catalog)
- Do not invent facts, features, or statistics. If something can't be verified,
  leave it out
- List all sources on a final "References" slide

OUTPUT FORMAT
- Deliver the .pptx file
- In the chat, give a table: Slide No. | Title | Timing | Key point
- Then give any assumptions you made
```

## What I changed and why

- **Reframed "generate a video."** The ask was impossible as written. Now it asks for the deck plus a narration script, which is the practical route to a recording.
- **Made the 15-minute limit usable.** Words-per-minute and per-slide timing give a measurable target. Without them the deck usually runs 25+ minutes.
- **Added a slide count and structure.** "Required number of slides" is vague, so the model might produce 6 or 30.
- **Specified audience and tone.** Junior engineers who know SQL and Python can be taught from "what is a table" up, which keeps the level right.
- **Added a running example.** One e-commerce scenario threads the concepts together and makes the content easier to follow.
- **Limited on-slide text.** Narration goes in the notes, so slides don't become walls of text.
- **Replaced "relevant pictures" with original diagrams.** Pictures scraped from the web raise copyright issues and are often low quality.
- **Required verified sources.** This reduces made-up claims and gives you a References slide.
- **Added a knowledge check and next-video teaser.** These improve learner engagement.

You can adapt this for the rest of your modules by changing the topic list, objective, and video number. If you tell me which recording tool you plan to use, I can also tweak the script format, for example by adding pause cues or on-screen click markers.
