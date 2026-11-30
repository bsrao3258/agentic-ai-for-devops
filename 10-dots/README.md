# 10 — OpenAI Dots for DevOps

![Conceptual Dots workflow](assets/dots-workflow.svg)

> **Availability note:** Dots availability and interface placement can vary by account, plan, region, and rollout. This module teaches the workflow and preparation steps; it does not assume every reader has a Dots entry in ChatGPT. If Dots is not visible in your account, complete the preparation exercises and revisit the setup when access becomes available.

## Learning outcomes

By the end of this module, you should be able to:

1. Explain the difference between a normal chat and an ongoing personal agent.
2. Prepare a repository-specific context pack without exposing secrets.
3. Write a clear operating brief for a DevOps research and documentation Dot.
4. Design a safe GitHub workflow with review, tests, and human approval.
5. Evaluate an agent's output instead of trusting it blindly.

## 1. Dots in simple words

A normal chat is usually request → answer. A Dot is designed for ongoing work: it can retain useful context, research proactively, use its own cloud computer, and work with apps you choose to connect, subject to the capabilities and permissions available to your account.

Think of it as a persistent assistant with a job description, project context, and boundaries. It is not an unrestricted production operator. You remain responsible for reviewing its findings and approving consequential changes.

### Chat vs ongoing agent

| Normal chat | Ongoing Dot workflow |
|---|---|
| You ask a question when needed | You give it an ongoing responsibility |
| Context is mainly supplied in the conversation | Useful context can persist across work |
| Usually returns an answer | Can research and make progress between chats |
| Actions depend on available tools | Uses supported connected apps and its cloud computer, within permissions |

## 2. Before you start

- Check whether Dots is available in your ChatGPT account. If it is not visible, do not assume a setting is broken; availability may be limited or rolling out.
- Review the current official [Dots help documentation](https://help.openai.com/) for availability, setup, connected apps, and controls.
- Confirm which GitHub repository and branch the assistant is allowed to inspect.
- Start with read-only access wherever possible.
- Use a test branch and non-production examples.
- Never provide personal access tokens, passwords, kubeconfig files, private keys, customer data, or unredacted production logs in prompts or context files.

## 3. Prepare repository context

A useful agent needs a compact map of the project, not a dump of every file. Give it:

- Repository purpose and intended audience.
- Current learning path and folder structure.
- Coding conventions and supported Python version.
- How to run tests and examples.
- Current milestone and known limitations.
- Explicit approval boundaries.

This module includes a small Python helper that builds a **sanitized context packet from a text file you provide**. It does not connect to GitHub, ChatGPT, or Dots. It is an offline preparation tool.

### Step 1 — Create a virtual environment

From the repository root:

**Windows PowerShell**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
```

**Linux / WSL2**
```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
```

No third-party packages are required for the context helper.

### Step 2 — Prepare a small project brief

Create `10-dots/project_context.txt` using this structure. Only include information that is safe to share:

```text
PROJECT: Agentic AI for DevOps
PURPOSE: Beginner-to-advanced learning repository.
AUDIENCE: DevOps engineers learning Python and agentic AI.
CURRENT_FOCUS: Dots concepts and safe GitHub workflows.
TESTS: python -m unittest discover -s 07-devops-ai-project/tests -v
RULES: Explain before acting. Prefer read-only analysis.
APPROVAL: Never merge, push, deploy, or change infrastructure without explicit human approval.
LIMITS: Educational examples; no production credentials or live-cluster access.
```

### Step 3 — Build the context packet

```bash
python 10-dots/context_packet.py 10-dots/project_context.txt
```

Expected output:

```text
[OK] Context packet created: 10-dots/CONTEXT_PACKET.md
[OK] Input characters: ...
[OK] Secret-like patterns redacted: 0
Review the packet manually before sharing it.
```

The exact character count depends on your brief. The helper applies basic pattern-based redaction only; it cannot guarantee that every secret or personal detail is detected. Always inspect the output yourself.

## 4. Example Dot operating brief

When Dots is available, adapt this as its task description or operating instructions. Confirm the exact setup fields in the current product UI.

```text
ROLE
You are the research, documentation, and code-review assistant
for the Agentic AI for DevOps learning repository.

MISSION
Help improve learning quality, technical correctness, test coverage,
and beginner friendliness.

WORKING METHOD
1. Inspect the current repository state before proposing changes.
2. Explain the problem and expected benefit.
3. Propose a small, reviewable change.
4. Prepare code and documentation on a separate branch when supported.
5. Run relevant tests and report exact results.
6. Summarize changed files, risks, and limitations.

SAFETY BOUNDARIES
- Start with read-only inspection.
- Never expose or copy secrets.
- Never deploy or modify a live cluster.
- Never merge, push to the protected/default branch, or publish
  a release without explicit approval for that specific action.
- Ask before installing dependencies or changing workflows.
- If uncertain, explain what needs human investigation.

OUTPUT FORMAT
Objective | Evidence | Proposed change | Files affected |
Tests | Risks | Approval required
```

## 5. Real DevOps use case: failed Kubernetes deployment

**Scenario:** A learner reports that a Deployment is unavailable.

A responsible Dot should not immediately restart workloads. It should prepare an evidence-led investigation:

1. Ask for sanitized `kubectl get deploy,pods -n <namespace>` output.
2. Review relevant warning events and sanitized container logs.
3. Separate observed facts from hypotheses.
4. Suggest safe diagnostic commands.
5. Explain possible fixes and their trade-offs.
6. Stop before any state-changing command and request explicit approval.

Example output format:

| Field | Example |
|---|---|
| Observation | Deployment has fewer Ready replicas than desired |
| Evidence needed | Pod status, events, rollout history |
| Hypothesis | Image pull failure, scheduling issue, or failed readiness probe |
| Safe next step | Inspect events and describe the affected Pod |
| Action boundary | No restart, patch, delete, or rollout without approval |

This is a workflow example, not a claim that Dots has native Kubernetes access. Any cluster access would require a separately designed, secured integration and explicit permissions.

## 6. Conceptual screenshots and diagrams

The images in `assets/` are **illustrative diagrams created for this tutorial**, not screenshots captured from the live ChatGPT/Dots interface. Product UI can change, so do not treat these as exact button locations.

![Conceptual agent workflow](assets/dots-workflow.svg)

![Illustrative project workspace](assets/dots-workspace-concept.svg)

### Capture your own real screenshots when access is available

1. Open ChatGPT and locate Dots if enabled for your account.
2. Capture the actual Dot setup screen.
3. Capture the instructions or task brief you configured, with private details hidden.
4. Capture the connected-app permission screen without exposing account identifiers.
5. Capture a sample research result and your review/approval step.
6. Add the images under `10-dots/assets/` and update this guide with accurate captions.

Never publish screenshots containing email addresses, account IDs, repository secrets, access tokens, private customer data, or sensitive infrastructure details.

## 7. A practical weekly operating rhythm

| Session | Dot assignment | Your responsibility |
|---|---|---|
| Monday | Research one relevant agentic-AI topic | Verify sources and relevance |
| Tuesday | Propose one documentation improvement | Review clarity and correctness |
| Wednesday | Suggest a small code example | Run it locally |
| Thursday | Propose tests and edge cases | Check test quality |
| Friday | Prepare a weekly change summary | Approve or reject each change |

Use this as a suggested routine, not an automatic schedule. Configure any recurring work only through controls actually available to your account.

## 8. Exercises

1. Explain in your own words how a Dot differs from a normal chat.
2. Prepare a one-page context brief for a repository you own.
3. Identify five kinds of information that must never enter the context pack.
4. Write a safe investigation plan for a CrashLoopBackOff Pod.
5. Review an agent-generated code change and list the tests you would require before approval.

## 9. Interview questions

**Q1. What is an ongoing personal AI agent?**  
An assistant designed to retain useful context and make progress on assigned work over time, using only the tools and permissions available to it.

**Q2. Why should an agent receive a project context pack?**  
It reduces ambiguity by explaining the repository's purpose, conventions, test commands, constraints, and current priorities.

**Q3. Should an AI agent be allowed to deploy directly to production?**  
Not by default. Use least privilege, read-only diagnostics, policy checks, audit logs, and explicit human approval for consequential changes.

**Q4. How do you evaluate agent-generated code?**  
Inspect the diff, verify dependencies, run unit and integration tests, check security implications, and confirm that the change meets the stated acceptance criteria.

**Q5. What is the difference between a product capability and an integration you build?**  
A product capability is provided by the platform. An integration is separately implemented and secured to connect an agent to another system. Do not assume one implies the other.

## 10. Completion checklist

- [ ] I can explain Dots and its availability limitations.
- [ ] I prepared a sanitized repository context brief.
- [ ] I ran the context packet helper.
- [ ] I wrote an agent operating brief with explicit boundaries.
- [ ] I understand read-only diagnostics versus state-changing actions.
- [ ] I can review a proposed change and its test evidence.

---

**Next module idea:** Build a repository-aware review assistant that reads a project brief, checks a proposed diff, and produces a human-readable review report. Keep GitHub writes and production operations outside its scope until a separate security design is completed.


## 11. Run and test the helper

Copy the sample brief and edit it:

**Windows PowerShell**
```powershell
Copy-Item .\\10-dots\\project_context.example.txt .\\10-dots\\project_context.txt
python .\\10-dots\\context_packet.py .\\10-dots\\project_context.txt
python -m unittest discover -s .\\10-dots\\tests -v
```

**Linux / WSL2**
```bash
cp 10-dots/project_context.example.txt 10-dots/project_context.txt
python 10-dots/context_packet.py 10-dots/project_context.txt
python -m unittest discover -s 10-dots/tests -v
```

Expected test summary: `Ran 4 tests ... OK`. The generated `10-dots/CONTEXT_PACKET.md` is intentionally a local working file; review it and do not commit it if it contains private project details.

The redaction tests demonstrate only a few recognizable patterns. They are not a substitute for a dedicated secret scanner, DLP controls, or a human review.
