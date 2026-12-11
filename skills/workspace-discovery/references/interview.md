# User-led interview

The interview is a discovery activity, not a final confirmation form. Start with the user's account of how work actually happens. Do not infer the role from code-host membership or tracker assignments. Reuse answers already given in the session or existing verified knowledge. Do not require the user to type repository lists that can be retrieved after approval.

## Question style (STE80)

Write questions about 80% of the way to ASD-STE100, adapted to the selected output language. One question asks for one decision or fact. Prefer 15–25 words when useful, shorter if clear. Use active voice, consistent terminology, concrete actors, action verbs and named systems. Avoid compound questions, abstract jargon, leading wording, unnecessary background, repeated questions and generic questionnaires. Explain technical terms only when needed. Use natural phrasing in the user's language when clear; otherwise default to English. Keep actual identifiers intact. Localize choices and instructions too. Never demand a translation into English. This is a pragmatic structural style, not formal STE certification.

Examples (English baseline; localize at runtime):
- Which applications do you work with daily?
- Which applications are you individually responsible for?
- Who approves merge requests for this application?
- What triggers deployment to TEST?
- Where are the rollback instructions?
- Does this process apply to every application?

Prefer "Who approves deployment to PROD?" to a long question about the entire release governance model. If the user does not know, offer to check an approved source. Do not pressure the user to guess.

## Adaptive sequence

1. Start with 1–3 questions about role, team scope, main applications and what the user wants the agent to support. Do not require answers to unrelated topics. Ask which sources may be inspected and which directories/groups/projects are in scope. Confirm approved tools and processing before private reads. Target, exclusions and scan budget require approval.
2. Ask the user to describe their responsibilities and the usual flow of one real task. Ask for application names or categories, not an exhaustive technical inventory. Follow up only on relevant branches. Let the user correct or skip a noncritical question. If they prefer, ask for a short narrative and derive specific follow-ups.
3. Start with one anchor per topic: an app name, local root, ticket or document link. Reuse known answers. Select sources and tools before reading, then map apps or trace the requested workflow. Let the user enter a missing link, restrict discovery to supplied material, or skip a source.
4. Return to the user for decisions, corrections, undocumented exceptions and uncertain responsibilities. Show the evidence already collected so the user does not have to repeat it. A tool finding may remove a redundant question, but cannot settle personal scope or policy conflicts by itself.
5. At each topic boundary summarize what was learned, ask for corrections when consequential, and choose the next relevant topic. Stop when enough information exists to support useful work; defer low-value gaps.

Use a small working record: topic, question ID, answer, applicable app/environment, source type, date, verification state, next action. Keep raw conversation temporary. Save only durable operational facts and necessary decisions. Distinguish user-confirmed from independently verified. Do not store sensitive personal information.

For update, ask what changed since the last run before searching sources. For headless, use previously approved knowledge and scope; list new questions without making up answers. For audit, ask only about material ambiguity and never apply changes.
