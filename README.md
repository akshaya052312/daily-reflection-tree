# Daily Reflection Decision Tree

A complete, psychologically-grounded daily reflection framework delivered as a deterministic decision tree. Designed for employee self-reflection across three critical psychological axes.

## Overview

This is **pure static data**—no LLM calls, no free-text responses, entirely deterministic routing. Each reflection path maps to specific insights about how people understand their work, their agency, their motivations, and their impact.

**25 nodes total:**
- **1 Start node**: Entry point
- **9 Question nodes**: 3 opening/follow-up per axis + 1 opening question
- **7 Decision nodes**: Internal routing (invisible to user)
- **4 Reflection nodes**: One per axis + closing reflection  
- **2 Bridge nodes**: Seamless transitions between axes
- **1 Summary node**: Synthesis with placeholders
- **1 End node**: Closing message

## Psychological Framework

### Axis 1: Locus of Control + Growth Mindset
*Where do you see your agency?*

**Theoretical basis:** Rotter's Locus of Control (1954) + Dweck's Growth Mindset (2006)

- **Internal signals**: Employee recognizes their own agency in outcomes, views challenges as learning opportunities
- **External signals**: Employee attributes outcomes to outside forces, sees constraints as fixed
- **Key insight**: Expanding agency isn't about pretending you control everything—it's about accurately mapping where your influence exists and leveraging it

Questions: `q_1_opening`, `q_1_challenge`, `q_1_growth`

### Axis 2: Contribution vs Entitlement  
*What motivates your effort?*

**Theoretical basis:** Organ's Organizational Citizenship (1988) + Campbell's Justice Theory (2004)

- **Contribution signals**: Thinking about what they gave, value delivered, impact created
- **Entitlement signals**: Thinking about what they deserved, fair compensation, return on investment
- **Key insight**: Both are legitimate. Contribution-oriented people fuel teams but risk burnout. Entitlement-focused thinking protects boundaries but can harden. Health is conscious movement between both.

Questions: `q_2_opening`, `q_2_values`, `q_2_reflect`

### Axis 3: Radius of Concern / Self-Transcendence
*Who's in your consideration set?*

**Theoretical basis:** Maslow's Self-Actualization (1969) + Batson's Altruism Research (2011)

- **Self signals**: Concern stays self-referential (personal growth, goals, satisfaction)
- **Altrocentric signals**: Concern extends to team, customers, organization, collective good
- **Key insight**: Self-focused work is necessary for growth; altrocentric work is meaningful connection. Neither should dominate. The art is the rhythm.

Questions: `q_3_opening`, `q_3_scope`, `q_3_others`

## Node Types

| Type | Role | User Visible? | Count |
|------|------|---------------|-------|
| **start** | Entry point | Yes (implicit) | 1 |
| **question** | Employee reflects and chooses from 3-5 options | Yes | 9 |
| **decision** | Internal routing based on prior answers | No | 7 |
| **reflection** | Wise colleague shares insight | Yes | 4 |
| **bridge** | Transition between axes | Yes | 2 |
| **summary** | Synthesis of entire reflection | Yes | 1 |
| **end** | Closing | Yes | 1 |

## JSON Structure

```json
{
  "id": "unique_string",
  "parentId": "parent_id_or_null",
  "type": "start|question|decision|reflection|bridge|summary|end",
  "text": "What the employee sees (interpolation uses {node_id.answer})",
  "options": ["Option A", "Option B"],  // only on question nodes
  "routing": {                          // on question/decision nodes
    "Option A": "next_node_id",
    "Option B": "next_node_id"
  },
  "signal": "axis1:internal|axis1:external|axis1:control|axis2:contribution|axis2:entitlement|axis3:self|axis3:altrocentric",
  "target": "node_id"   // only on bridge nodes
}
```

## Tone & Philosophy

- **Wise colleague**, never judgmental
- **No moralizing** about right/wrong answers
- **Curious, not prescriptive** ("What did you notice?" not "You should...")
- **Paradox-aware** (contribution is good AND boundaries matter; self-focus is necessary AND connection is meaningful)
- **Grounded in research**, accessible in language

## Key Constraints Met

✅ **Deterministic**: Every option maps to a specific next node—no randomness, no LLM calls  
✅ **Node count**: 25 total (meets minimum)  
✅ **Question distribution**: 9 questions (exceeds minimum of 8)  
✅ **Decision nodes**: 7 (exceeds minimum of 4)  
✅ **Reflection nodes**: 4 (meets minimum; 1 per axis + closing)  
✅ **Bridge nodes**: 2 (exactly as specified)  
✅ **Axis order**: Axis1 (Locus) → Axis2 (Orientation) → Axis3 (Radius)  
✅ **Options per question**: 3-5 options (no free text)

## File Structure

```
daily-reflection-tree/
├── tree/
│   ├── reflection-tree.json      ← Main deliverable
│   └── tree-diagram.md            ← Visual structure
├── README.md                       ← This file
└── tree-implementation-notes.md    ← Implementation details (optional)
```

## Implementation Notes

### Interpolation Pattern
Reflection text can reference prior answers using `{q_node_id.answer}`:
```json
"text": "You said {q_1_opening.answer}. Here's what that tells me..."
```

### Signals
Every question and reflection node carries one or more psychological signals for tracking:
- `axis1:internal|external|control|mindset`
- `axis2:contribution|entitlement|orientation`
- `axis3:self|altrocentric|scope|closing`

These enable later analysis of dominant patterns across reflection sessions.

### Routing Logic
- **Question nodes**: Direct routing based on selected option
- **Decision nodes**: Intermediate routing based on prior signals (invisible to user)
- **Bridge nodes**: Transition to next axis with implicit summarization

## Example Path (Contribution-Focused Employee)

```
n_start → q_1_opening ("things I made happen")
  ↓ d_1_assess
  ↓ q_1_challenge ("I could have done something differently")
  ↓ d_1_outcome
  ↓ r_1_locus (reflection on agency)
  ↓ bridge_1_2
  ↓ q_2_opening ("delivering real value")
  ↓ d_2_assess → q_2_values
  ↓ q_2_values ("energized—giving felt good")
  ↓ d_2_outcome
  ↓ r_2_contribution (reflection on contribution)
  ↓ bridge_2_3
  ↓ q_3_opening ("team success + customer impact")
  ↓ d_3_assess → q_3_others
  ↓ q_3_others ("energized—their success matters")
  ↓ d_3_outcome
  ↓ r_3_radius (reflection on altrocentrism)
  ↓ r_closing
  ↓ d_final_route
  ↓ n_summary
  ↓ n_end
```

## Psychological Validation

This framework draws from:
- **Julian Rotter** (1954): Locus of control as predictor of behavior
- **Carol Dweck** (2006): Growth mindset and entity theory
- **Dennis Organ** (1988): Organizational citizenship behavior
- **Cathy Campbell** (2004): Justice and fairness in organizations
- **Abraham Maslow** (1969): Self-actualization and transcendence
- **David Batson** (2011): Empathic concern and altruism

---

**Generated**: 2026-04-21  
**Status**: Complete, ready for implementation  
