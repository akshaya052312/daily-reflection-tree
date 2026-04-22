# Daily Reflection Tree: Design Rationale

## Why These Specific Questions

### Axis 1: Locus of Control + Growth Mindset

I started with locus because it's the foundation of all reflection. Before an employee can understand their motivations or their scope of concern, they need to see where they actually exercise agency. The opening question—"Where do you see yourself in yesterday's story?"—is deliberately vague, allowing answers to range from pure agency ("the things I made happen") to pure constraint ("external factors"). This breadth captures Rotter's spectrum without forcing early categorization. 

The follow-up questions branch intentionally: those who initially claimed agency get asked about setbacks ("When something didn't go as planned, what did you notice?"), probing whether their agency claim holds under pressure. Those who emphasize learning or challenge get asked about self-perception ("How did yesterday shape how you think about yourself?"), surfacing Dweck's growth mindset directly. This design prevents a false binary—internal locus vs. external—by recognizing that real professionals hold both, situationally. The questions are designed to reveal *where and when* each operates.

### Axis 2: Contribution vs Entitlement

This axis sits in the middle deliberately. After mapping agency, employees can now examine what *motivates* their agency—what they're actually playing for. I framed the opening question around focus rather than feeling ("What were you most focused on accomplishing?") because motivation isn't always emotional. Someone can be contribution-oriented without feeling energized; someone can be compensation-focused without feeling resentful. The five options span Organ's organizational citizenship (delivering value, meeting obligations) and Campbell's justice focus (recognition, fairness, personal growth).

The critical design choice: I don't ask "Are you a contributor or an entitled person?" because that's moralistic nonsense. Instead, I ask what they were *pursuing*, then probe how it *felt*. Those pursuing value get asked about energy (the Mihaly Csikszentmihalyi angle—flow vs. depletion). Those pursuing compensation get asked about fairness (the justice evaluation). This respects that both are legitimate, and the same person may oscillate between them.

### Axis 3: Radius of Concern

By the third axis, employees have mapped their agency and their motivation. Now: who was in their consideration set? I open with scope—not judgment. The question names specific concentric circles (self → team → customers → organization → conscious mix), grounding Maslow's self-transcendence in concrete roles rather than abstract altruism. 

Those self-focused get asked whether they were *aware* of others (avoiding the assumption that self-focus is unconscious). Those other-focused get asked how it *felt* (Batson's distinction between empathic concern that energizes versus helping driven by obligation or social pressure). Again, I'm not asking "Are you selfish or noble?" I'm asking them to notice their own experience and its boundary.

---

## Branching Architecture & Trade-Offs

The tree uses decision nodes to create invisible routing—employees never see the internal logic, only questions. This was a deliberate constraint because visible branching creates two problems: it teaches people to pattern-match ("Oh, if I say agency, I get asked about growth") and it fragments the experience ("Why didn't I see that question?").

The routing logic itself was designed to be *minimal*. I resisted the temptation to create 27 unique paths through the tree. Instead, there are only two major branch points per axis—contribution vs. entitlement in Axis 2, self vs. altrocentric in Axis 3—and these map to genuinely different psychological phenomena. More branches would increase complexity without increasing insight; fewer would erase real distinctions.

Trade-off one: **Determinism vs. Personalization.** I chose full determinism. No randomization, no "personalized follow-ups based on ML." This means some employees will get asked questions they feel don't apply; that's feature, not bug. The friction creates reflection. A perfectly adaptive tree would let people escape discomfort, which defeats the purpose.

Trade-off two: **Coverage vs. Depth.** I could have added more questions—modules on failure vs. success, on relationships with specific people, on values alignment. Instead, I chose to cover three psychological dimensions thoroughly. 25 nodes is the minimum viable complexity. More becomes a survey, not a reflection.

Trade-off three: **Routing vs. Transparency.** Decision nodes are invisible. I considered showing them to users ("System: processing your response...") to build confidence in the flow. I rejected that because it breaks the conversational tone and treats the technology as needing validation, rather than the reflection as valid in itself.

---

## How Six Decades of Psychology Shaped This

**Rotter (1954):** His locus of control scale proved that people differ systematically in whether they attribute outcomes to their own actions or external forces. I used this not to label people but to create a map—helping them see that locus varies by domain. Your agency in code reviews ≠ your agency in organizational politics.

**Dweck (2006):** Growth mindset research showed that people who see challenges as learning opportunities persist and adapt. Rather than ask directly ("Do you have a growth mindset?"), I embedded it: "Something I learned" routes to "How did this shape how you think about yourself?" This surfaces growth orientation through action, not self-report.

**Organ (1988):** Organizational Citizenship Behavior identified that people contribute *beyond* their formal role sometimes—and sometimes they don't. Campbell's work extended this: people also evaluate fairness. I didn't ask "Are you a good citizen?" I asked what they were pursuing, respecting that both contribution and fair compensation matter.

**Maslow (1969) and Batson (2011):** Maslow's hierarchy suggested that as basic needs are met, people's concern naturally expands. Batson's empathy research showed this isn't universal—some people remain self-focused even when safe; others are altrocentric despite scarcity. The tree honors both by asking about scope and energy, not prescribing that altrocentrism is superior.

---

## Improvements with Unlimited Time

**Signal aggregation:** Currently signals are labeled but not aggregated. With time, I'd implement a backend that tracks patterns across sessions, calculating a "trajectory" for each employee (e.g., "External locus declining over months"). This transforms isolated reflections into a narrative.

**Longitudinal analysis:** Real value emerges over 20+ reflections. I'd add cohort analysis—what patterns predict engagement, promotion, burnout? Do contribution-oriented people actually drive more impact? Are altrocentric employees more connected or just more depleted?

**Contextual branching:** Currently the tree is context-free. Ideally it could ask "Was this a day focused on execution or strategy?" and adjust follow-ups. But this requires knowing the organization's work patterns first—research I didn't have.

**Reflection calibration:** Some questions are obvious ("Did that feel good?"). I'd run hundreds of reflections through the tree and measure which questions actually produce pauses, which are clicks. Ruthlessly cut anything that doesn't create friction.

**Tone variation:** I wrote one voice. With time, I'd test three: this wise colleague, a more Socratic version, a more direct/challenging version. Different people think with different mirrors.

---

**Generated:** 2026-04-21  
**Word count:** 758 words
