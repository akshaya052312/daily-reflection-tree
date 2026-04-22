# Persona 1 Transcript — Victim / Entitled / Self-Centric

**Persona profile:** Riya is a mid-level analyst who had a difficult day. A client presentation didn't land well, and she's framing it entirely through what went wrong externally and what she deserved but didn't receive. She's a competent professional, but today her instinct is to look outward for blame and inward for reward.

---

## Session Trace

---

### [start] `n_start`

> Good morning. Let's reflect on yesterday together. Ready to spend five minutes on three dimensions of your work?

**[ Press Enter to begin ]**

---

### [question] `q_1_opening`

> When you think about yesterday—your wins and your struggles—where do you see yourself in the story?

```
1. The things I made happen
2. External factors that shaped the day   ← SELECTED
3. A mix of my actions and circumstances
4. Challenges I hadn't expected
5. Something I learned
```

**Answer:** `External factors that shaped the day`
**Signal recorded:** `axis1:starting`

---

### [decision] `d_1_assess` *(invisible to user)*

Routing rule: `"External factors that shaped the day"` → **`q_1_challenge`**

---

### [question] `q_1_challenge`

> When something didn't go as planned yesterday, what did you notice about it?

```
1. I could have done something differently
2. Circumstances were truly beyond my control   ← SELECTED
3. Both—I had some control but not complete control
4. I had to adapt on the fly
```

**Answer:** `Circumstances were truly beyond my control`
**Signal recorded:** `axis1:control` → tally: axis1.internal +1

*(Note: even "circumstances beyond control" fires the internal tally because the employee is actively noticing the cause — awareness itself is the first step toward agency.)*

---

### [decision] `d_1_outcome` *(invisible to user)*

Routing rule: `default` → **`r_1_locus`**

---

### [reflection] `r_1_locus`

> ✦ Reflection
>
> What I hear is that you're noticing where your influence actually begins and ends. That's the foundation—locus of control. Some days feel like things happen *to* us. Other days we feel like authors in our own story. Both are real experiences. The insight is developing the skill to distinguish between them and to expand your agency where it truly exists. Growth mindset isn't about pretending you have infinite control. It's about recognizing that the gap between where you are and where you want to be is not fixed—it's a learning opportunity.

**[ Press Enter to continue ]**
**Signal recorded:** `axis1:reflection`

---

### [bridge] `bridge_1_2`

> Now let's look deeper—at what actually drove your choices and effort yesterday.

**[ Press Enter to continue ]** → jumps to `q_2_opening`

---

### [question] `q_2_opening`

> What were you most focused on accomplishing yesterday?

```
1. Delivering real value to my team or customers
2. Meeting what I felt I owed to others
3. Earning recognition or compensation I felt I deserved   ← SELECTED
4. Growing my own capabilities and knowledge
5. Hitting my personal goals and standards
```

**Answer:** `Earning recognition or compensation I felt I deserved`
**Signal recorded:** `axis2:orientation`

---

### [decision] `d_2_assess` *(invisible to user)*

Routing rule: `"Earning recognition or compensation I felt I deserved"` → **`q_2_reflect`**

*(This routes to the entitlement-oriented branch.)*

---

### [question] `q_2_reflect`

> How satisfied were you with the return on your effort yesterday?

```
1. I got what I worked hard for
2. I should have received more   ← SELECTED
3. It felt fair enough
4. I'd rather focus on contribution next time
```

**Answer:** `I should have received more`
**Signal recorded:** `axis2:entitlement` → tally: axis2.entitlement +1

---

### [decision] `d_2_outcome` *(invisible to user)*

Routing rule: `default` → **`r_2_contribution`**

---

### [reflection] `r_2_contribution`

> ✦ Reflection
>
> Here's what's important: Notice what *motivates* you is a gift. Contribution-oriented people fuel their teams. They also risk burnout without boundaries. Entitlement-focused thinking isn't the villain in this story—it's self-protection, and it can harden if left unexamined. The healthiest people I know move fluidly between both. They give generously *and* honor what they need. They ask for recognition not out of narcissism but because compensation reflects value. The question isn't which is right—it's whether you're *choosing* consciously or defaulting by habit.

**[ Press Enter to continue ]**
**Signal recorded:** `axis2:reflection`

---

### [bridge] `bridge_2_3`

> One last dimension: perspective. Let's look at who was in your consideration set yesterday.

**[ Press Enter to continue ]** → jumps to `q_3_opening`

---

### [question] `q_3_opening`

> When you made decisions yesterday, whose interests factored in?

```
1. Mostly my own—my growth, my goals   ← SELECTED
2. My immediate team's success
3. Customers or people outside my direct team
4. The organization's broader mission
5. A conscious mix of all of these
```

**Answer:** `Mostly my own—my growth, my goals`
**Signal recorded:** `axis3:scope`

---

### [decision] `d_3_assess` *(invisible to user)*

Routing rule: `"Mostly my own—my growth, my goals"` → **`q_3_scope`**

*(Self-focused answer routes to the narrower branching question.)*

---

### [question] `q_3_scope`

> When you focused on yourself yesterday, were you thinking at all about impact on others?

```
1. Purely self-focused; my path forward   ← SELECTED
2. Thought about how my growth helps my team
3. Thought about how my work affects customers
4. Balanced self-interest with others' needs
```

**Answer:** `Purely self-focused; my path forward`
**Signal recorded:** `axis3:selfvsothers` → tally: axis3.self +1

---

### [decision] `d_3_outcome` *(invisible to user)*

Routing rule: `default` → **`r_3_radius`**

---

### [reflection] `r_3_radius`

> ✦ Reflection
>
> Your radius of concern—who you're thinking about and why—says a lot about how you're showing up in the world. Self-focused work isn't selfish. It's necessary for growth, for health, for becoming the best version of yourself. Altrocentric work isn't self-sacrifice. It's connection, it's meaning, it's contribution. Most days we're moving between both. What matters is whether you're *choosing* consciously or reacting to external pressure. You're not supposed to be all-altruistic all the time. Neither should you be purely self-focused. The art is the rhythm.

**[ Press Enter to continue ]**
**Signal recorded:** `axis3:reflection`

---

### [reflection] `r_closing`

> ✦ Reflection
>
> Here's what I notice about you: You're reflective. You notice where your control actually is. You notice what drives your choices. You're conscious of who matters in your decision-making. That awareness is rare. That's the foundation of growth. Tomorrow, here's your experiment: Pick one insight from today—one thing you noticed. And live it consciously for a day. Not perfectly. Just consciously.

**[ Press Enter to continue ]**
**Signal recorded:** `axis3:closing`

---

### [decision] `d_final_route` *(invisible to user)*

Routing rule: `default` → **`n_summary`**

---

### [summary] `n_summary`

> ◈ Your Reflection Summary
>
> Your reflection today: You're someone navigating between agency and circumstance, between what you give and what you receive, and between your own growth and the people around you. That's not complexity—that's maturity. That's the dance of a professional who's thinking deeply about their impact. Keep going.
>
> — What today's session captured —
> **Locus (Agency):** INTERNAL  [ internal: 1 ]
> **Orientation:** ENTITLEMENT  [ entitlement: 1 ]
> **Radius of Concern:** SELF  [ self: 1 ]

**[ Press Enter to continue ]**

---

### [end] `n_end`

> Thank you for taking time to reflect today. See you tomorrow.

---

## Path Summary

```
n_start
  → q_1_opening  (chose: "External factors that shaped the day")
  → d_1_assess   (routed to: q_1_challenge)
  → q_1_challenge (chose: "Circumstances were truly beyond my control")
  → d_1_outcome  (default → r_1_locus)
  → r_1_locus    (reflection on locus/agency)
  → bridge_1_2   (→ q_2_opening)
  → q_2_opening  (chose: "Earning recognition or compensation I felt I deserved")
  → d_2_assess   (routed to: q_2_reflect)
  → q_2_reflect  (chose: "I should have received more")
  → d_2_outcome  (default → r_2_contribution)
  → r_2_contribution (reflection on entitlement/contribution)
  → bridge_2_3   (→ q_3_opening)
  → q_3_opening  (chose: "Mostly my own—my growth, my goals")
  → d_3_assess   (routed to: q_3_scope)
  → q_3_scope    (chose: "Purely self-focused; my path forward")
  → d_3_outcome  (default → r_3_radius)
  → r_3_radius   (reflection on radius of concern)
  → r_closing    (closing reflection)
  → d_final_route (default → n_summary)
  → n_summary    (synthesis + tally display)
  → n_end
```

**Nodes visited:** 17 out of 25
**Nodes skipped (other branch):** `q_1_growth`, `q_2_values`, `q_3_others`
**Final axis tallies:** axis1=internal(1), axis2=entitlement(1), axis3=self(1)
