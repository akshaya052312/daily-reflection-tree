# Daily Reflection Decision Tree — Visual Map

## Mermaid Flowchart Diagram

```mermaid
graph TD
    subgraph Axis1 ["AXIS 1: Locus of Control + Growth Mindset"]
        n_start(["🎯 START"])
        q_1_opening["Where do you see yourself\nin yesterday's story?"]
        d_1_assess{"Route by\noption"}
        q_1_challenge["When things didn't go\nas planned, what did you notice?"]
        q_1_growth["How did yesterday shape\nyour professional self-view?"]
        d_1_outcome{"Process\nAxis 1"}
        r_1_locus("Locus Insight:<br/>Your agency map")
    end
    
    subgraph Bridge1 [" "]
        bridge_1_2("Next: Contribution<br/>focus")
    end
    
    subgraph Axis2 ["AXIS 2: Contribution vs Entitlement"]
        q_2_opening["What were you most\nfocused on accomplishing?"]
        d_2_assess{"Route by<br/>orientation"}
        q_2_values["Did contribution leave<br/>you energized or depleted?"]
        q_2_reflect["How satisfied were you<br/>with the return on your effort?"]
        d_2_outcome{"Process<br/>Axis 2"}
        r_2_contribution("Contribution Insight:<br/>Both are valid")
    end
    
    subgraph Bridge2 [" "]
        bridge_2_3("Next: Radius of<br/>concern")
    end
    
    subgraph Axis3 ["AXIS 3: Radius of Concern / Self-Transcendence"]
        q_3_opening["When you made decisions,<br/>whose interests factored in?"]
        d_3_assess{"Route by<br/>scope"}
        q_3_scope["Were you thinking about<br/>impact on others at all?"]
        q_3_others["Did thinking about others<br/>energize or constrain you?"]
        d_3_outcome{"Process<br/>Axis 3"}
        r_3_radius("Radius Insight:<br/>Your scope")
    end
    
    subgraph Closing ["Closing & Synthesis"]
        r_closing("Meta-Reflection:<br/>You're reflective")
        d_final_route{"Route to<br/>summary"}
        n_summary("📋 SUMMARY:<br/>Integration")
        n_end(["🏁 END:<br/>Thank you"])
    end
    
    n_start -->|"Begin"| q_1_opening
    
    q_1_opening -->|"Made happen / External / Mix / Challenge / Learned"| d_1_assess
    
    d_1_assess -->|"Made/External/Mix"| q_1_challenge
    d_1_assess -->|"Challenge/Learned"| q_1_growth
    
    q_1_challenge -->|"All 4 options"| d_1_outcome
    q_1_growth -->|"All 4 options"| d_1_outcome
    
    d_1_outcome --> r_1_locus
    
    r_1_locus --> bridge_1_2
    
    bridge_1_2 --> q_2_opening
    
    q_2_opening -->|"Value/Obligation/Recognition/Growth/Goals"| d_2_assess
    
    d_2_assess -->|"Value/Obligation/Growth"| q_2_values
    d_2_assess -->|"Recognition/Goals"| q_2_reflect
    
    q_2_values -->|"All 4 options"| d_2_outcome
    q_2_reflect -->|"All 4 options"| d_2_outcome
    
    d_2_outcome --> r_2_contribution
    
    r_2_contribution --> bridge_2_3
    
    bridge_2_3 --> q_3_opening
    
    q_3_opening -->|"Self/Team/Customers/Mission/Mix"| d_3_assess
    
    d_3_assess -->|"Self"| q_3_scope
    d_3_assess -->|"Team/Customers/Mission/Mix"| q_3_others
    
    q_3_scope -->|"All 4 options"| d_3_outcome
    q_3_others -->|"All 4 options"| d_3_outcome
    
    d_3_outcome --> r_3_radius
    
    r_3_radius --> r_closing
    
    r_closing --> d_final_route
    
    d_final_route --> n_summary
    
    n_summary --> n_end
    
    style n_start fill:#2ecc71,stroke:#27ae60,color:#fff
    style n_end fill:#e74c3c,stroke:#c0392b,color:#fff
    style q_1_opening fill:#3498db,stroke:#2980b9,color:#fff
    style q_1_challenge fill:#3498db,stroke:#2980b9,color:#fff
    style q_1_growth fill:#3498db,stroke:#2980b9,color:#fff
    style q_2_opening fill:#3498db,stroke:#2980b9,color:#fff
    style q_2_values fill:#3498db,stroke:#2980b9,color:#fff
    style q_2_reflect fill:#3498db,stroke:#2980b9,color:#fff
    style q_3_opening fill:#3498db,stroke:#2980b9,color:#fff
    style q_3_scope fill:#3498db,stroke:#2980b9,color:#fff
    style q_3_others fill:#3498db,stroke:#2980b9,color:#fff
    style d_1_assess fill:#f39c12,stroke:#d68910,color:#fff
    style d_1_outcome fill:#f39c12,stroke:#d68910,color:#fff
    style d_2_assess fill:#f39c12,stroke:#d68910,color:#fff
    style d_2_outcome fill:#f39c12,stroke:#d68910,color:#fff
    style d_3_assess fill:#f39c12,stroke:#d68910,color:#fff
    style d_3_outcome fill:#f39c12,stroke:#d68910,color:#fff
    style d_final_route fill:#f39c12,stroke:#d68910,color:#fff
    style r_1_locus fill:#9b59b6,stroke:#8e44ad,color:#fff
    style r_2_contribution fill:#9b59b6,stroke:#8e44ad,color:#fff
    style r_3_radius fill:#9b59b6,stroke:#8e44ad,color:#fff
    style r_closing fill:#9b59b6,stroke:#8e44ad,color:#fff
    style bridge_1_2 fill:#1abc9c,stroke:#16a085,color:#fff
    style bridge_2_3 fill:#1abc9c,stroke:#16a085,color:#fff
    style n_summary fill:#34495e,stroke:#2c3e50,color:#fff
```

## Legend

| Color | Type | Meaning |
|-------|------|---------|
| 🟢 Green | Start | Entry point |
| 🔵 Blue | Question | User choice point (3-5 options) |
| 🟠 Orange | Decision | Internal routing (invisible) |
| 🟣 Purple | Reflection | Psychological insight shared |
| 🟦 Teal | Bridge | Axis transition |
| ⬛ Gray | Summary | Synthesis of all signals |
| 🔴 Red | End | Closing message |

---

## Node Distribution by Type

### Question Nodes (9 total) — User Visible

| Node ID | Axis | Question | Options |
|---------|------|----------|---------|
| q_1_opening | 1 | Where do you see yourself in yesterday's story? | 5 |
| q_1_challenge | 1 | When something didn't go as planned, what did you notice? | 4 |
| q_1_growth | 1 | How did yesterday shape how you think about yourself? | 4 |
| q_2_opening | 2 | What were you most focused on accomplishing? | 5 |
| q_2_values | 2 | Did that contribution-focused effort leave you energized or depleted? | 4 |
| q_2_reflect | 2 | How satisfied were you with the return on your effort? | 4 |
| q_3_opening | 3 | When you made decisions, whose interests factored in? | 5 |
| q_3_scope | 3 | Were you thinking at all about impact on others? | 4 |
| q_3_others | 3 | Did thinking about others energize or constrain you? | 4 |

### Decision Nodes (7 total) — Internal Routing Only

| Node ID | Purpose | Input | Output |
|---------|---------|-------|--------|
| d_1_assess | Route based on Axis 1 opening | q_1_opening | q_1_challenge OR q_1_growth |
| d_1_outcome | Consolidate Axis 1 signals | q_1_challenge + q_1_growth | r_1_locus |
| d_2_assess | Route based on Axis 2 orientation | q_2_opening | q_2_values OR q_2_reflect |
| d_2_outcome | Consolidate Axis 2 signals | q_2_values + q_2_reflect | r_2_contribution |
| d_3_assess | Route based on Axis 3 opening | q_3_opening | q_3_scope OR q_3_others |
| d_3_outcome | Consolidate Axis 3 signals | q_3_scope + q_3_others | r_3_radius |
| d_final_route | Route to summary | r_closing | n_summary |

### Reflection Nodes (4 total) — User Visible Insights

| Node ID | Axis | Focus |
|---------|------|-------|
| r_1_locus | 1 | Locus of control + growth mindset awareness |
| r_2_contribution | 2 | Contribution vs entitlement balance |
| r_3_radius | 3 | Self vs altrocentric concern |
| r_closing | — | Meta-reflection on reflectiveness itself |

### Bridge Nodes (2 total) — Axis Transitions

| Node ID | From | To |
|---------|------|-----|
| bridge_1_2 | r_1_locus | q_2_opening |
| bridge_2_3 | r_2_contribution | q_3_opening |

### Special Nodes (3 total)

| Node ID | Type | Purpose |
|---------|------|---------|
| n_start | start | Entry point |
| n_summary | summary | Synthesis with signal integration |
| n_end | end | Closing message |

---

## Axis Flow & Psychological Progression

```
AXIS 1: Locus of Control + Growth Mindset
├─ Opening: Where do you see yourself?
├─ Probe 1: What about setbacks?
├─ Probe 2: How did this shape you?
└─ Insight: You're recognizing your actual agency

        ↓ BRIDGE 1
        
AXIS 2: Contribution vs Entitlement
├─ Opening: What were you focused on?
├─ If contribution: How did it feel?
├─ If entitlement: Was it fair?
└─ Insight: You're conscious of what drives you

        ↓ BRIDGE 2
        
AXIS 3: Radius of Concern / Self-Transcendence
├─ Opening: Whose interests mattered?
├─ If self: Did you think about others?
├─ If others: Did it energize or drain?
└─ Insight: You're aware of your scope

        ↓
        
SYNTHESIS: Closing + Summary
└─ Meta: You're reflective. That's the foundation.
```

---

## Signal Tracking for Pattern Analysis

After completing the tree, signals can be aggregated:

**Axis 1 Signals Captured:**
- `axis1:control` — locus awareness
- `axis1:mindset` — growth orientation
- `axis1:internal|external` — internal/external attribution

**Axis 2 Signals Captured:**
- `axis2:contribution` — giving focus
- `axis2:entitlement` — receiving focus
- `axis2:orientation` — primary driver

**Axis 3 Signals Captured:**
- `axis3:self` — self-referential concern
- `axis3:altrocentric` — others-referential concern
- `axis3:scope` — breadth of consideration

Over time, patterns emerge:
- Habitually external locus → coaching on agency expansion
- High contribution + low self-care → burnout risk
- Purely self-focused → opportunity for connection/meaning
- Balanced across all axes → healthy integration

---

## Example User Journeys

### Journey A: High-Agency, Contribution-Oriented, Team-Focused

```
q_1_opening: "The things I made happen"
  ↓
q_1_challenge: "I could have done something differently"
  ↓
r_1_locus: [Internal locus insight]
  ↓
q_2_opening: "Delivering real value to my team"
  ↓
q_2_values: "Energized—giving felt good"
  ↓
r_2_contribution: [Contribution insight]
  ↓
q_3_opening: "My immediate team's success"
  ↓
q_3_others: "Energized—their success genuinely matters"
  ↓
r_3_radius: [Altrocentric insight]
  ↓
Pattern: Internal agency + Contribution focus + Altrocentric scope
         = High engagement, risk of overcommitment
```

### Journey B: External Locus, Entitlement-Focused, Self-Focused

```
q_1_opening: "External factors that shaped the day"
  ↓
q_1_challenge: "Circumstances were truly beyond my control"
  ↓
r_1_locus: [External locus insight]
  ↓
q_2_opening: "Earning recognition or compensation I deserved"
  ↓
q_2_reflect: "I should have received more"
  ↓
r_2_contribution: [Entitlement insight]
  ↓
q_3_opening: "Mostly my own—my growth, my goals"
  ↓
q_3_scope: "Purely self-focused; my path forward"
  ↓
r_3_radius: [Self-focused insight]
  ↓
Pattern: External attribution + Entitlement focus + Self-focused scope
         = Potential frustration, limited connection
         = Coaching opportunity on agency + contribution
```

### Journey C: Growth-Oriented, Mixed Motivations

```
q_1_opening: "Something I learned"
  ↓
q_1_growth: "It revealed a gap I need to close"
  ↓
r_1_locus: [Growth mindset insight]
  ↓
q_2_opening: "Growing my own capabilities"
  ↓
q_2_values: "Energized, but with a hint of resentment"
  ↓
r_2_contribution: [Tension insight: growth + boundary concern]
  ↓
q_3_opening: "A conscious mix of all of these"
  ↓
q_3_others: "Both—I felt the tension between"
  ↓
r_3_radius: [Integrated tension insight]
  ↓
Pattern: Internal agency + Growth focus + Mixed scope
         = Healthy but tense integration
         = Coaching on accepting paradox
```

---

## Design Philosophy Notes

✅ **Deterministic**: No randomness, pure tree logic  
✅ **Invisible routing**: Decision nodes handle complexity without burdening user  
✅ **Questions > statements**: User is guided to discover, not told  
✅ **Paradox-aware**: Acknowledges both/and rather than either/or  
✅ **Tone**: Wise colleague, curious, validating  
✅ **Signals**: Every node carries psychological metadata for later aggregation  

---

**Last updated**: 2026-04-21
