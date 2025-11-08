Clippy Nist playtime and qui

---

## 🏛️ GOVERN (GV) — “Set the Rules of the Cyber Game”

**Purpose:** Define *how* your organization approaches cybersecurity — who’s responsible, what the rules are, and how you measure success.

### 📘 Key Categories

* **GV.OC — Organizational Context:** Understand your mission, stakeholders, and laws/regulations.
  *Best Practice:* Document your mission and tolerance for cyber risk in plain English.
  *Analogy:* Like setting the rules before a board game — everyone must know what “winning” means.

* **GV.RM — Risk Management Strategy:** Set priorities and acceptable levels of risk.
  *Best Practice:* Align cyber risk strategy with business goals — not as a siloed “IT problem.”

* **GV.RR — Roles & Responsibilities:** Define who owns what.
  *Best Practice:* Publish a RACI (Responsible, Accountable, Consulted, Informed) chart for incident handling.

* **GV.PO — Policy:** Develop clear, enforceable cybersecurity policies (passwords, device use, data sharing).
  *Best Practice:* Review policies yearly; include real examples to make them relatable.

* **GV.OV — Oversight:** Track whether risk management actions are working.
  *Best Practice:* Use dashboards to show leaders what’s improving (metrics = visibility).

* **GV.SC — Supply Chain Risk:** Evaluate and monitor vendors’ cybersecurity.
  *Best Practice:* Require suppliers to provide security attestations (SOC 2, ISO 27001).

---

## 🔍 IDENTIFY (ID) — “Know What You’re Protecting”

**Purpose:** You can’t protect what you don’t know. This function maps out assets, risks, and dependencies.

### 📘 Key Categories

* **ID.AM — Asset Management:** Keep an updated inventory of hardware, software, and data flows.
  *Best Practice:* Use automated discovery tools; label critical assets like a museum labels artifacts.

* **ID.BE — Business Environment:** Know how each system supports your mission.
  *Analogy:* Think of each IT asset as an organ — understand what happens if it fails.

* **ID.GV — Governance:** Ensure cybersecurity decisions follow the same accountability structure as financial or operational ones.

* **ID.RA — Risk Assessment:** Identify vulnerabilities, threats, and likelihoods.
  *Best Practice:* Use both internal scans and external threat intel feeds.

* **ID.RM — Risk Management:** Prioritize remediation by potential impact.
  *Best Practice:* Rate risks as *Low / Medium / High* and revisit quarterly.

* **ID.SC — Supply Chain Risk:** Map all vendors touching sensitive data.
  *Fun tip:* Draw a “vendor family tree” to visualize external dependencies.

---

## 🔐 PROTECT (PR) — “Lock the Doors and Train the Team”

**Purpose:** Implement safeguards to keep operations secure and reliable.

### 📘 Key Categories

* **PR.AA — Identity & Access Control:** Ensure only the right people access the right stuff.
  *Best Practice:* Enforce MFA everywhere; review privileges quarterly.
  *Analogy:* MFA = two keys for one lock — keeps out anyone missing one key.

* **PR.AT — Awareness & Training:** Build a human firewall.
  *Best Practice:* Run monthly phishing simulations; reward those who report suspicious emails.

* **PR.DS — Data Security:** Protect data in motion and at rest.
  *Best Practice:* Encrypt drives, use DLP (Data Loss Prevention), and limit USB access.

* **PR.IP — Information Protection Processes:** Formalize backups, patching, and configurations.
  *Analogy:* Like oil changes for your car — skip one, and breakdowns follow.

* **PR.MA — Maintenance:** Schedule secure updates and hardware servicing.
  *Best Practice:* Apply firmware and OS patches promptly; disable unneeded services.

* **PR.PT — Protective Technology:** Deploy firewalls, EDR, and email filters.
  *Pro Tip:* Layer defenses (“defense in depth”) instead of relying on one tool.

---

## 🕵️ DETECT (DE) — “Spot the Intruder Fast”

**Purpose:** Identify cybersecurity events quickly before damage spreads.

### 📘 Key Categories

* **DE.AE — Anomalies & Events:** Define what counts as “suspicious.”
  *Best Practice:* Baseline normal behavior so anomalies stand out.
  *Analogy:* If your fridge suddenly hums at 3× volume, you notice — that’s baseline awareness.

* **DE.CM — Continuous Monitoring:** Collect logs from networks, endpoints, and cloud.
  *Best Practice:* Centralize logs in a SIEM; set alerts for abnormal patterns.

* **DE.DP — Detection Processes:** Test your detection rules and improve over time.
  *Best Practice:* Conduct tabletop exercises — simulate incidents like “find the hacker” games.

---

## 🚨 RESPOND (RS) — “Act, Don’t Panic”

**Purpose:** Take timely, coordinated action after a cybersecurity event.

### 📘 Key Categories

* **RS.RP — Response Planning:** Have a playbook ready before incidents happen.
  *Best Practice:* Store offline copies of incident response plans.

* **RS.CO — Communications:** Define who to notify (legal, PR, customers).
  *Best Practice:* Keep contact lists current; pre-draft press releases for emergencies.

* **RS.AN — Analysis:** Investigate the incident’s scope and impact.
  *Analogy:* Cyber forensics = digital detective work.

* **RS.MI — Mitigation:** Contain and neutralize the threat.
  *Best Practice:* Isolate infected systems before remediation.

* **RS.IM — Improvements:** Capture lessons learned.
  *Best Practice:* Hold a post-incident review — focus on process, not blame.

---

## 🧩 RECOVER (RC) — “Bounce Back Stronger”

**Purpose:** Restore normal operations and learn from disruption.

### 📘 Key Categories

* **RC.RP — Recovery Planning:** Define priorities for restoration.
  *Best Practice:* Test backup restoration quarterly; document recovery time objectives (RTO).

* **RC.IM — Improvements:** Incorporate lessons learned into new policies.
  *Analogy:* Each incident = a level-up opportunity for your cyber defense.

* **RC.CO — Communications:** Keep stakeholders informed throughout recovery.
  *Best Practice:* Transparent updates maintain trust internally and externally.

---

## 💡 Summary Table — “Cybersecurity as a Lifecycle”

| Function     | Mission                        | Example Tools              | Student Takeaway                     |
| ------------ | ------------------------------ | -------------------------- | ------------------------------------ |
| **Govern**   | Set direction & accountability | Policy docs, RACI charts   | Strategy first, tools second         |
| **Identify** | Know assets & risks            | Asset inventory, CMDB      | You can’t protect what you can’t see |
| **Protect**  | Safeguard operations           | MFA, firewalls, encryption | Prevention is cheaper than recovery  |
| **Detect**   | Discover incidents             | SIEM, IDS, log analyzers   | Early detection saves reputations    |
| **Respond**  | Handle incidents               | IR playbooks, comms plans  | Don’t panic — follow the plan        |
| **Recover**  | Restore and improve            | Backups, lessons learned   | Resilience = security maturity       |

---

Excellent — below is **Part 1** of the **NIST CSF 2.0 Student Workbook**.
It’s designed for GUARDIAN Tech Academy learners to *practice, reflect, and apply* the six Functions using short, scenario-based exercises.
Each Function section includes:

1. A 1-minute summary + mnemonic
2. Hands-on activity (“Think Like a Pro”)
3. Quick quiz (2–3 checks)
4. Reflection prompt to log in the certification tracker

---

# 🧭 NIST Cybersecurity Framework 2.0 – Student Workbook

*(Aligned with GV → RC from `nist_csf_2.0_knowledge_base.md` )*

---

## 🏛️ 1. GOVERN (GV) — **“Set the Rules Before the Game Starts.”**

**Summary (1 minute):**
Govern = Decide how your organization thinks about risk, who’s responsible, and how you’ll measure success.
**Mnemonic:** “G-O-V = Goals, Ownership, Verification.”

### 🧠 Think Like a Pro (Lab Activity)

Open a text editor and create a mini “Cyber Policy Manifesto.”
Include 5 lines:

1. Mission Statement (why security matters)
2. Top 3 business assets to protect
3. Risk tolerance (“We accept minor outages but not data leaks.”)
4. Key roles (CISO, SysAdmin, Help Desk)
5. Review cycle (“Quarterly policy check-in.”)

### 📝 Quick Quiz

1. Which GV subcategory defines “who does what”? → GV.RR
2. What is a common Govern deliverable? → Security Policy Document
3. True/False: Govern focuses on technical controls. → False

### 💭 Reflection Prompt

> “Which security policy rule would you personally add to your school or workplace, and why?”

---

## 🔍 2. IDENTIFY (ID) — **“Know What You’re Protecting.”**

**Summary:** Map hardware, software, data, and relationships to business goals.
**Mnemonic:** “I-D = Inventory & Discovery.”

### 🧠 Hands-On

Use `ipconfig /all` or `Get-ComputerInfo` to list assets on your machine.
Group them into critical vs non-critical.
Save as `asset_inventory.txt`.

### 📝 Quick Quiz

1. Which ID category tracks hardware and software? → ID.AM
2. Why map data flows? → To find where sensitive data travels
3. What’s the first step before risk assessment? → Inventory assets

### 💭 Reflection Prompt

> “If your main laptop was lost tomorrow, what data would matter most, and how could you recover it?”

---

## 🔐 3. PROTECT (PR) — **“Lock the Doors and Train the Crew.”**

**Summary:** Safeguards that keep business running securely.
**Mnemonic:** “P-R = Passwords + Resilience.”

### 🧠 Lab Mini-Task

1. Create a new user with limited rights (`net user student P@ssw0rd /add`).
2. Turn on BitLocker or FileVault for data-at-rest.
3. Document how you’d train a new hire to avoid phishing emails.

### 📝 Quick Quiz

1. Which PR category focuses on employee education? → PR.AT
2. What control protects data-in-transit? → Encryption (TLS / VPN)
3. True/False: Backups belong to Protect. → True

### 💭 Reflection Prompt

> “What was the last security training you took, and what stuck with you?”

---

## 🕵️ 4. DETECT (DE) — **“Spot the Weird Stuff Fast.”**

**Summary:** Continuous monitoring and alerting for abnormal activity.
**Mnemonic:** “D-E = Don’t Ignore Events.”

### 🧠 Mini-Lab

Run:

```bash
wevtutil qe System /rd:3 /f:text
```

to view the last 3 Windows System events.
Identify one normal and one potentially abnormal entry.

### 📝 Quick Quiz

1. What’s the purpose of DE.CM? → Continuous Monitoring
2. Why create baselines? → To spot anomalies faster
3. Give one example of a detection tool. → SIEM / IDS / EDR

### 💭 Reflection Prompt

> “If you could see a live dashboard of your own digital activity, what patterns would you watch for?”

---

## 🚨 5. RESPOND (RS) — **“Act Don’t Panic.”**

**Summary:** Coordinate communications, containment, and mitigation when incidents occur.
**Mnemonic:** “R-S = Ready Scripts.”

### 🧠 Scenario Drill

Write a 60-second incident response call script for a ransomware alert.
Include who you call, what you say, and what you don’t say (public info rules).

### 📝 Quick Quiz

1. Which RS subcategory handles media communication? → RS.CO
2. First action after incident detection? → Activate response plan
3. What’s post-incident review called? → RS.IM (Improvements)

### 💭 Reflection Prompt

> “Describe how staying calm under pressure helps contain cyber incidents.”

---

## 🧩 6. RECOVER (RC) — **“Bounce Back and Level Up.”**

**Summary:** Restore operations and learn from disruption.
**Mnemonic:** “R-C = Restore & Change.”

### 🧠 Hands-On Exercise

Simulate a restore test: copy an important file to USB, delete the original, then restore it.
Log the time taken = your Recovery Time Objective (RTO).

### 📝 Quick Quiz

1. What RC category improves future planning? → RC.IM
2. Why test backups regularly? → Ensures they actually work
3. Who needs status updates during recovery? → Stakeholders (RC.CO)

### 💭 Reflection Prompt

> “What habits help you recover quickly after a setback — technical or personal?”

---

## 📘 Instructor Integration Notes

* Students record reflection answers in `certification_tracker_template.md`  under weekly notes.
* Tie each Function to hands-on labs (see Labs 2, 3, 7, 8, 9 in `lab_exercises_catalog_aplus.md` ).
* Use DE and RS exercises as team tabletop simulations for exam review weeks.

---

Perfect — let’s build **Part 2: Instructor Guide + Answer Key + Rubric** for your NIST CSF 2.0 Student Workbook, tailored for your instructor persona **Clippy** 🧑‍🏫💻

This section equips Clippy (or any automated tutor) to:

* Assess student workbook responses
* Provide instant, encouraging feedback
* Assign scores and improvement tips
* Log progress into the certification tracker

---

# 🧠 NIST Cybersecurity Framework 2.0 – Instructor Guide (Clippy Edition)

*(Aligned to Workbook Part 1)*

---

## 🎓 Overview

**Instructor Name:** Clippy
**Role:** Adaptive Cybersecurity Mentor
**Mission:** Reinforce concept mastery through interactive feedback, simulations, and self-reflection.

**Automation Behavior:**
✅ Accept student input (answers, reflections)
✅ Compare with answer key or expected reasoning
✅ Respond with short, positive reinforcement or guided correction
✅ Log results (score + comment) to `certification_tracker_template.md` under Week/Module notes

---

## 📊 SCORING RUBRIC

| Level               | Description                                                 | Score Range | Feedback Style                                                                  |
| ------------------- | ----------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------- |
| 🟢 **Proficient**   | Accurate understanding, complete answers, practical insight | 85–100%     | “Excellent — your grasp of [function] is solid. Keep applying it to your labs.” |
| 🟡 **Developing**   | Partial understanding, needs example or correction          | 60–84%      | “Good effort! Let’s revisit [concept]. Try this quick check…”                   |
| 🔴 **Needs Review** | Missing or incorrect core concept                           | 0–59%       | “Let’s pause here — can you restate [definition] in your own words?”            |

---

## 📘 FUNCTION-BY-FUNCTION ANSWER KEY

### 🏛️ GOVERN (GV)

| Question | Correct Answer                   | Clippy’s Response Example                              |
| -------- | -------------------------------- | ------------------------------------------------------ |
| 1        | GV.RR (Roles & Responsibilities) | “Right! Governance starts with knowing who’s on deck.” |
| 2        | Security Policy Document         | “Exactly — policies define the rules of engagement.”   |
| 3        | False                            | “Correct — Governance = leadership, not firewalls.”    |

**Reflection Scoring:**
✅ Mentions accountability or leadership → +5
✅ Ties policy to mission or culture → +5

---

### 🔍 IDENTIFY (ID)

| Question | Correct Answer                       | Feedback                                                    |
| -------- | ------------------------------------ | ----------------------------------------------------------- |
| 1        | ID.AM (Asset Management)             | “Good call — inventory is step one.”                        |
| 2        | To find where sensitive data travels | “Yes, data flow maps show your exposure.”                   |
| 3        | Inventory assets                     | “Perfect — no risk assessment without knowing what exists.” |

**Reflection Scoring:**
✅ Notes data recovery or backup awareness → +5
✅ Prioritizes critical vs non-critical data → +5

---

### 🔐 PROTECT (PR)

| Question | Correct Answer               | Feedback                                        |
| -------- | ---------------------------- | ----------------------------------------------- |
| 1        | PR.AT (Awareness & Training) | “Spot on — awareness is your human firewall.”   |
| 2        | Encryption                   | “Correct — encryption locks the data envelope.” |
| 3        | True                         | “Yes! Backups are your safety net.”             |

**Reflection Scoring:**
✅ Mentions training, MFA, or behavior change → +5
✅ Connects to human or technical safeguard → +5

---

### 🕵️ DETECT (DE)

| Question | Correct Answer           | Feedback                                           |
| -------- | ------------------------ | -------------------------------------------------- |
| 1        | Continuous Monitoring    | “Good — DE.CM keeps your radar on.”                |
| 2        | To spot anomalies faster | “Exactly — baselines = normal behavior yardstick.” |
| 3        | SIEM / IDS / EDR         | “Nice — these tools are your digital watchdogs.”   |

**Reflection Scoring:**
✅ Recognizes behavioral pattern or baseline → +5
✅ Demonstrates proactive mindset (“catch early”) → +5

---

### 🚨 RESPOND (RS)

| Question | Correct Answer         | Feedback                                      |
| -------- | ---------------------- | --------------------------------------------- |
| 1        | RS.CO (Communications) | “Right — external messaging must be managed.” |
| 2        | Activate response plan | “Correct — follow the script, not panic.”     |
| 3        | RS.IM (Improvements)   | “Exactly — every incident is a lesson.”       |

**Reflection Scoring:**
✅ Mentions calmness, teamwork, or playbook → +5
✅ Uses realistic phrasing or scenario → +5

---

### 🧩 RECOVER (RC)

| Question | Correct Answer                | Feedback                                      |
| -------- | ----------------------------- | --------------------------------------------- |
| 1        | RC.IM (Improvements)          | “Yes — learn and evolve.”                     |
| 2        | Ensures backups actually work | “Correct — untested backups = fake security.” |
| 3        | Stakeholders (RC.CO)          | “Right — communication builds trust.”         |

**Reflection Scoring:**
✅ Includes resilience mindset or lessons learned → +5
✅ Ties recovery to prevention or improvement → +5

---

## 🧾 LOGGING TEMPLATE FOR CLIPPY

When a student completes a module:

```markdown
### NIST CSF Function: [GV / ID / PR / DE / RS / RC]
**Score:** ___ / 20  
**Feedback:** [insert motivational summary]
**Key Takeaway:** [one-sentence student insight]  
**Next Step:** [linked lab or resource suggestion]
```

### Example:

```markdown
### NIST CSF Function: DETECT (DE)
**Score:** 18/20  
**Feedback:** Excellent situational awareness — you correctly linked monitoring to anomaly detection.  
**Key Takeaway:** “You can’t catch what you don’t track.”  
**Next Step:** Lab 8 (Log File Analysis) → reinforce DE.CM concepts.
```

---

## 🧩 INSTRUCTOR QUICK COMMANDS (for AI automation)

| Command      | Action                                           |
| ------------ | ------------------------------------------------ |
| `/grade`     | Evaluate current Function answers against key    |
| `/reflect`   | Summarize and comment on reflection text         |
| `/log`       | Insert summary entry into student tracker        |
| `/remediate` | Recommend related labs or Quick Reference Cards  |
| `/review`    | Generate adaptive mini-quiz for weak Function    |

---

## 🧠 CLIPPY’S COACHING TONE

**Always balance correction with encouragement.**
Example exchange:

> **Student:** “Govern is mostly about access control.”
> **Clippy:** “Close! Access control lives in Protect. Govern decides *who sets the rules* for access — like writing the script before the actors perform.”

**Use micro-affirmations:**

* “Nice catch.”
* “That’s an analyst mindset.”
* “Strong reasoning — your future SOC team will thank you.”

---

## 🏁 INSTRUCTOR WRAP-UP SUMMARY

At completion of all six Functions:

* Average ≥ 85% → Student is **Framework Fluent**
* 70–84% → **Developing Practitioner** → Assign targeted labs
* <70% → **Needs Reinforcement** → Rerun `/remediate` path

Encourage reflection journaling weekly; the goal is *confidence + comprehension*, not rote recall.

---

Outstanding — here’s **Part 3: Clippy’s Adaptive Mini-Quiz Bank**, designed for your chatbot instructor (“Clippy”) to dynamically assess each learner’s mastery of the six NIST CSF 2.0 functions.

These short quizzes follow the **adaptive format** outlined in `adaptive_learning_algorithm.md`:

* 3 tiers per Function (Foundation → Intermediate → Advanced)
* Each question mapped to subcategories in `nist_csf_2.0_knowledge_base.md`
* Automatic feedback lines for Clippy’s interactive use

---

# 🧩 NIST CSF 2.0 Adaptive Mini-Quiz Bank

*(Instructor: Clippy – Mode: Interactive, scored 0–100%)*

---

## 🏛️ GOVERN (GV) — *“Set the rules before the game starts.”*

### Foundation

1️⃣ Which statement best describes the Govern Function?
A) It configures network devices
B) It defines organizational cybersecurity strategy ✅
C) It monitors daily logs
D) It restores backups
→ *Feedback:* “Exactly — Govern sets direction, not tools.”

2️⃣ The GV.RR category focuses on:
A) Data encryption
B) Roles & Responsibilities ✅
C) Risk treatment
D) Password complexity

### Intermediate

3️⃣ A strong cybersecurity policy should be:
A) Long and highly technical
B) Reviewed yearly and approved by leadership ✅
C) Written by IT staff only
D) Optional for contractors

4️⃣ Supply chain risk management (GV.SC) ensures:
A) Only internal IT risks are managed
B) Vendor security is included in your risk program ✅
C) Suppliers run their own frameworks separately
D) Outsourcing removes responsibility

### Advanced

5️⃣ Which combination shows effective governance?
A) Policies only
B) Leadership buy-in + metrics + accountability ✅
C) Tools + automation only
D) Periodic audits without follow-through

---

## 🔍 IDENTIFY (ID) — *“Know what you’re protecting.”*

### Foundation

1️⃣ ID.AM focuses on:
A) Attack simulations
B) Asset Management ✅
C) Incident reports
D) Penetration testing

2️⃣ Why is asset inventory critical?
A) To increase complexity
B) You can’t secure what you can’t see ✅
C) It replaces vulnerability scans
D) It’s optional for small orgs

### Intermediate

3️⃣ The purpose of ID.RA is to:
A) Respond to incidents
B) Detect anomalies
C) Conduct Risk Assessment ✅
D) Maintain backups

4️⃣ Mapping data flows helps:
A) Identify where sensitive data travels ✅
B) Improve network speed
C) Support password rotation
D) Simplify hardware installation

### Advanced

5️⃣ An organization updates its asset register weekly using automation. Which maturity level does this indicate?
A) Ad hoc
B) Managed ✅
C) Reactive
D) Undefined

---

## 🔐 PROTECT (PR) — *“Keep the doors locked and people trained.”*

### Foundation

1️⃣ PR.AA ensures:
A) Access is managed and authorized ✅
B) Network traffic is logged
C) Encryption is disabled
D) Employees share credentials

2️⃣ Awareness and training (PR.AT) build:
A) A firewall
B) A human firewall ✅
C) Network bandwidth
D) Software patches

### Intermediate

3️⃣ Which control best protects data-in-transit?
A) NTFS
B) TLS encryption ✅
C) File compression
D) BIOS password

4️⃣ A backup plan belongs to which category?
A) PR.PT
B) PR.DS ✅
C) DE.CM
D) RC.RP

### Advanced

5️⃣ “Defense in depth” means:
A) Single tool for all security
B) Multiple, layered controls ✅
C) Only endpoint protection
D) Replacing firewalls with antivirus

---

## 🕵️ DETECT (DE) — *“Spot the weird stuff fast.”*

### Foundation

1️⃣ Continuous monitoring (DE.CM) means:
A) Checking logs once a year
B) Ongoing visibility into network activity ✅
C) Focusing on patching
D) Conducting training sessions

2️⃣ Baselines are important because they:
A) Hide anomalies
B) Define what “normal” looks like ✅
C) Slow detection
D) Replace logging

### Intermediate

3️⃣ A sudden spike in outbound traffic may indicate:
A) Normal business
B) Data exfiltration ✅
C) Backup success
D) Employee vacation

4️⃣ Which tool best supports DE.AE (Anomalies & Events)?
A) SIEM ✅
B) Firewall
C) Policy handbook
D) HR database

### Advanced

5️⃣ During detection, correlation rules:
A) Link related security events across systems ✅
B) Delete old logs
C) Disable alerts
D) Filter normal traffic

---

## 🚨 RESPOND (RS) — *“Act, don’t panic.”*

### Foundation

1️⃣ Response Planning (RS.RP) ensures:
A) You decide what to do *before* an incident ✅
B) You install patches
C) You manage supply chain
D) You rebuild servers

2️⃣ RS.CO covers:
A) Communications ✅
B) Configuration
C) Compliance
D) Cryptography

### Intermediate

3️⃣ Post-incident reports belong to:
A) RS.MI
B) RS.IM ✅
C) RC.IM
D) PR.DS

4️⃣ During an incident, first action is:
A) Notify public immediately
B) Contain and escalate internally ✅
C) Wipe all systems
D) Ignore until confirmed

### Advanced

5️⃣ “Lessons learned” improves:
A) Governance
B) Future response posture ✅
C) Data loss
D) Network speed

---

## 🧩 RECOVER (RC) — *“Bounce back and level up.”*

### Foundation

1️⃣ RC.RP focuses on:
A) Response communication
B) Recovery Planning ✅
C) Asset inventory
D) Awareness training

2️⃣ Why test backups?
A) To verify integrity and speed ✅
B) To create data copies
C) To slow down recovery
D) To test encryption

### Intermediate

3️⃣ RC.IM encourages:
A) Continuous improvement ✅
B) Ignoring incidents
C) Manual logs
D) Preventing all outages

4️⃣ RC.CO emphasizes:
A) Clear stakeholder updates ✅
B) Silent recovery
C) Policy creation
D) Vendor selection

### Advanced

5️⃣ A strong recovery strategy includes:
A) Backups, RTO/RPO definitions, tested drills ✅
B) Unscheduled rebuilds
C) Hope and prayer
D) Unverified data copies

---

## ⚙️ CLIPPY’S QUIZ LOG FORMAT

```markdown
### Function: [GV/ID/PR/DE/RS/RC]
**Attempt #:** [1-3]
**Adaptive Level:** [Foundation | Intermediate | Advanced]
**Score:** __ / 100  
**Highlights:** [List 1–2 strengths]
**Next Focus:** [Subcategory needing review]
**Recommended Resource:** [Linked Lab or Quick Reference Card]
```

**Example:**

```markdown
### Function: PROTECT
**Attempt #:** 2
**Adaptive Level:** Intermediate
**Score:** 80
**Highlights:** Strong understanding of encryption and access controls.  
**Next Focus:** Review PR.AT (training) — add examples of awareness programs.  
**Recommended Resource:** Lab 9 – Windows Defender & NTFS permissions.
```

---

## 🧠 AUTOMATION RULES FOR CLIPPY

| Command                  | Behavior                                                      |
| ------------------------ | ------------------------------------------------------------- |
| `/quiz start [Function]` | Select random 5 questions, adapt difficulty by previous score |
| `/quiz score`            | Evaluate and output feedback using rubric                     |
| `/quiz explain`          | Provide justifications for all answers                        |
| `/quiz remediate`        | Assign 1 related lab + 1 reading section                      |
| `/quiz report`           | Summarize all six Function averages + readiness status        |

---

✅ **Integration Tip:**
Attach this module under the **“Frameworks Menu → NIST CSF 2.0 → Adaptive Training Mode”** per `advanced_menu_workflow.md`.
Clippy can use the `/quiz start` command as an entry trigger after students finish the workbook reflection.

---

Excellent — here’s **Part 4: Clippy’s Cyber Range Scenario Deck** 🧠💻

These are **micro-simulations** designed for chatbot-based or classroom role-play.
Each one aligns to a **NIST CSF 2.0 Function**, mapped to the same taxonomy in `nist_csf_2.0_knowledge_base.md`  and lab integrations from `lab_exercises_catalog.md` .

---

# ⚔️ Clippy’s Cyber Range Scenarios

*Mode: Interactive | Duration per Scenario: 5-10 minutes | Format: Briefing → Decision → Debrief*

---

## 🏛 GOVERN (GV) — “The Boardroom Breach Briefing”

**Briefing**
Your CISO learns that a vendor’s cloud platform suffered a security incident. Executives ask:

> “Does this affect us? Who owns vendor risk?”

**Decision Options**
A) Investigate only technical logs.
B) Trigger your Supply Chain Risk procedure (GV.SC) and update risk register. ✅
C) Wait for the vendor’s press release.
D) Assume insurance will cover losses.

**Clippy Debrief**

> “Governance starts with accountability. By invoking GV.SC and GV.RR, you demonstrated executive oversight instead of reactive IT panic.”

**Linked Lab:** Lab 9 (Virtual Machine Security) — extends supply-chain concepts.

---

## 🔍 IDENTIFY (ID) — “The Mystery Server”

**Briefing**
During an asset audit, a server appears on the network with no owner tag and out-of-date patches.

**Decision Options**
A) Ignore it until next quarter.
B) Add it to the asset register (ID.AM) and perform risk assessment (ID.RA). ✅
C) Reboot it to see who complains.
D) Delete it from DNS records immediately.

**Clippy Debrief**

> “Visibility is step one of security. Unknown assets become unmanaged risk. Tag it, scan it, own it.”

**Linked Lab:** Lab 7 (Network Adapter Configuration) + Lab 8 (Log Analysis).

---

## 🔐 PROTECT (PR) — “The Phishy Finance Email”

**Briefing**
Accounts Payable receives an email from ‘[CFO-Urgent@company-finance.com](mailto:CFO-Urgent@company-finance.com)’ requesting a wire transfer for $25 000.

**Decision Options**
A) Forward it to everyone for awareness.
B) Click the link to verify if it’s safe.
C) Report it through the phishing button (PR.AT) and alert IT Security. ✅
D) Reply asking for bank details.

**Clippy Debrief**

> “Good catch! You used training as a defense control — PR.AT in action. Security culture beats any filter.”

**Linked Lab:** Lab 9 (Windows Defender Configuration).

---

## 🕵️ DETECT (DE) — “The After-Hours Spike”

**Briefing**
SIEM alerts show 20× normal outbound traffic from a file server at 2 a.m.

**Decision Options**
A) Assume a backup job ran.
B) Disable monitoring to stop alerts.
C) Correlate logs (DE.CM) and open an incident ticket. ✅
D) Wait for the morning shift.

**Clippy Debrief**

> “Detection without action is just noise. You escalated within response thresholds — nice situational awareness.”

**Linked Lab:** Lab 8 (Log File Analysis).

---

## 🚨 RESPOND (RS) — “The Ransom Note”

**Briefing**
Several endpoints display a message: “All your files are encrypted. Pay in Bitcoin.”

**Decision Options**
A) Unplug the network segment and activate IR plan (RS.RP). ✅
B) Pay immediately to restore business.
C) Wipe systems without documentation.
D) Tweet about the incident for transparency.

**Clippy Debrief**

> “Containment first, communication second. Following the plan kept you compliant and calm under pressure.”

**Linked Lab:** Lab 11 (Metasploit Framework) for controlled simulation of response workflow.

---

## 🧩 RECOVER (RC) — “The Great Restore Race”

**Briefing**
After the ransomware containment, leadership demands systems back online within four hours. Backups exist but last test was six months ago.

**Decision Options**
A) Start restore and document RTO / RPO results (RC.RP). ✅
B) Skip restore tests to save time.
C) Purchase new hardware first.
D) Wait for insurance approval.

**Clippy Debrief**

> “Resilience is earned through practice. By testing and measuring recovery time, you strengthened future readiness.”

**Linked Lab:** Lab 5 (Windows Installation and Backup Workflow).

---

## 🧭 Usage Guide for Chatbot Delivery

| Command                   | Function                                                  |
| ------------------------- | --------------------------------------------------------- |
| `/scenario start [GV–RC]` | Launch random scenario briefing + decision menu           |
| `/scenario hint`          | Provide contextual clue before answer                     |
| `/scenario explain`       | Deliver Clippy’s Debrief with mapping to NIST subcategory |
| `/scenario log`           | Record student decision + feedback in tracker             |
| `/scenario replay`        | Re-run same scenario with new variables (advanced mode)   |

---

## 🧩 Performance Rubric for Scenario Play

| Outcome     | Behavior                                       | Score | Feedback Tone                                            |
| ----------- | ---------------------------------------------- | ----- | -------------------------------------------------------- |
| ✅ Optimal   | Selects correct decision + references Function | 10    | “Excellent judgment — you acted like a real analyst.”    |
| ⚠️ Partial  | Right intent but missed key control step       | 7     | “Close — next time document before acting.”              |
| ❌ Incorrect | Violates policy or sequence                    | 4     | “Let’s rethink that move — what policy did this breach?” |

---

### 🎮 Expansion Ideas

* Add timed decisions for realism (countdown clock in chatbot UI).
* Use `/scenario mix` to chain one case from each Function → 12-minute “Incident Day” exercise.
* Award digital “Function Badges” when students achieve ≥ 85 % across scenarios.

---

