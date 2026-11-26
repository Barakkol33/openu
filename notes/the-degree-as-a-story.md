# The Degree as a Story

A computer science degree is handed to you as a list of courses, with no first chapter and no last one. This file adds both: an **opening** for anyone about to start, and an **ending** that tries to say what it all was.

---

# Opening — for a friend who is just starting

You are about to spend years on something that, for a long time, will not look like what you signed up for.

**The first year will feel like a math degree.** Calculus, linear algebra, discrete math, logic, probability. You will wonder when the "computers" part starts. Here is what nobody tells you: those courses *are* the computer part. They are the language everything later is written in. Graphs from discrete math come back as networks, dependency trees and build pipelines. Linear algebra comes back as every neural network ever trained. Probability comes back as machine learning, monitoring and every "is this a real problem or noise?" call you will make. Logic comes back as type systems and as the question "is this program correct?". Don't just survive them. Understand them, and every course after them gets cheaper.

**The proofs are the point, not the obstacle.** Writing a proof trains you to reason one step at a time where every step has to hold, and that is the same skill as debugging. When you can't finish a proof, you have found the exact spot where your understanding breaks. That's valuable information, not a failure.

**Practical things I wish I had known on day one:**

- **Write your own summary of every course, and keep it.** You will retake an exam, or need the material three courses later (you will: algorithms needs data structures, operating systems needs both, AI needs all of them). A summary you wrote yourself is worth ten you downloaded.
- **Start solving past exams early**, before you feel ready. Old exams, their solutions and the material side by side is the fastest way to learn what actually matters.
- **Use AI as a tutor, not as an answer machine.** Ask it to explain, to quiz you, to find the hole in your proof. If it writes your homework, the degree happens to the AI and not to you, and the exam is still yours alone.
- **It's a marathon.** One course at a time, steadily, is how it gets finished. Momentum matters more than speed.
- **Keep asking "why does this exist?"** Every topic was invented because someone had a real problem. Find the problem and the topic stops being arbitrary.

And one promise from the other side: somewhere around the third or fourth year, things start connecting. A lemma from an early course solves a problem in a late one. A concept from operating systems explains a bug at work. It's a very good feeling. Keep going until you get there.

---

# Ending — what I learned

## 1. The map

Looking back, the courses aren't a list. They form four layers, plus two courses that sit on top and use everything below them.

| Layer | Courses | The question it answers |
| --- | --- | --- |
| **The language of rigor** | Logic, Discrete Math, Calculus 1–2, Linear Algebra 1–2, Probability | How do I state things precisely and know they are true? |
| **What can be computed, and how fast** | Data Structures & Intro to Algorithms, Algorithms, Computational Models | What is solvable, what does it cost, and what is impossible? |
| **How the machine and the language actually work** | Operating Systems, Programming Languages, Databases | What really happens under the abstraction I'm using? |
| **Building software that survives reality** | Advanced Java, Defensive Programming, Software Testing | How do I build something correct, secure and maintainable? |
| **The capstones: learning and intelligence** | Intro to AI, Data Science Workshop | Can we make machines decide, plan and learn? |

The two capstones show the whole stack at once:

- **AI** is the classical side. Search is graph algorithms. Heuristics are an answer to NP-hardness. Constraint satisfaction is logic plus search. Bayesian networks are probability. MDPs are dynamic programming plus probability, solved with linear algebra. Decision trees are entropy, from probability again. Nothing in it is new. It's earlier courses aimed at one goal.
- **Data Science** is the statistical side. A model is "a function with adjustable numbers inside it", and training it is *calculus* (gradients, back-propagation) on *linear algebra* (the `n × d` matrix `X`, weights as matrices), measured with *probability* (distributions, variance, precision and recall). PCA is eigenvectors from Linear Algebra 1. Naive Bayes is Bayes' rule from Probability. It ends at embeddings and transformers, which is where today's AI lives.

## 2. How it connects: the threads that run through everything

A few ideas show up in almost every course. They are what the degree actually teaches.

**Induction and recursion.** Induction in discrete math → recurrence relations in data structures → divide and conquer and dynamic programming in algorithms → recursive evaluation of an expression tree in the interpreters of Programming Languages → structural induction over formulas in Logic → minimax in AI. It's the same move every time: solve the small case, then show how the big case reduces to smaller ones.

**Reduction.** "If I could solve B, I could solve A." It drives the NP-completeness chains in Computational Models (3-SAT → vertex cover → set cover…), undecidability proofs from the halting problem, and every "this is just shortest path in disguise" moment in Algorithms. In practice it's the habit of asking which known problem a new one really is.

**Abstraction, and what leaks through it.** A process pretends it owns the whole CPU and memory, and Operating Systems shows the scheduler and the page tables behind that. A variable pretends to be a name, and Programming Languages shows the environment and the store behind it (`explicit-refs`, `implicit-refs`, call-by-reference, call-by-need). A SQL query pretends to be declarative, and Databases shows the indexes and query plans behind it. In each case the abstraction is useful, the layer underneath is real, and most hard bugs live where the two meet.

**State.** Processes and their state transitions (OS). Mutable references (PL). States and transitions in finite automata (Computational Models), in FSM-based testing (Software Testing) and in MDPs (AI). Transactions (Databases). Most of the complexity in real systems is state, and most of the craft is in limiting it.

**Trade-offs, never free lunches.** Time against space. Lazy against eager evaluation. Paging against swapping. Index against write speed. Bias against variance. Precision against recall. Exploration against exploitation. The degree keeps repeating that every choice has a cost, and your job is to know which cost you're paying.

**Knowing what's true, and how sure you are.** Soundness and completeness in Logic. Type checking and type inference in PL. Coverage criteria, mutation testing, symbolic and concolic execution in Software Testing. Train/test discipline, baselines and leakage in Data Science. Static analysis and sandboxing in Defensive Programming. Different tools, one question: **how do I know this is right?**

**The limits.** The halting problem says no program can decide, for every program, whether it halts. Rice's theorem extends that to any non-trivial property of what a program does. Gödel's incompleteness theorems, which sit right next to the completeness theorem in Logic, put the same kind of limit on proof. NP-completeness says some problems are, as far as anyone knows, inherently expensive. These aren't exam trivia. They are the boundaries of the field, and knowing where they are keeps you from attempting the impossible.

## 3. Past, present, future

**The past: most of this is old, and that's a strength.** Turing machines and undecidability date from 1936. Boolean logic is from the 1850s, and first-order completeness from 1929. Dijkstra's shortest path is from 1956, the relational model from 1970, NP-completeness from 1971. Hindley–Milner type inference took shape between 1969 and 1978, and Unix-style processes and file systems from the same years. The perceptron is from 1958 and back-propagation was popularized in 1986. Calculus and linear algebra are centuries old. The degree is mostly *stable* knowledge. Ideas that have lasted fifty years will probably last your career.

**The present: it is all running right now.**
- Every container is an OS course topic: processes, isolation, virtualization, file systems.
- Every website is running HTTPS (TLS), public-key cryptography, and defenses against the attacks in Defensive Programming: SQL injection, XSS, CSRF, buffer overflows.
- SQL is still the world's data language, fifty years in, and "why is this query slow?" is still answered with indexes and query plans.
- The type inference from the PL course runs every time TypeScript, Rust, Kotlin or Haskell figures out a type you didn't write.
- Symbolic and concolic execution are in today's fuzzers and security scanners.
- Gradient descent on matrices is training models at this moment, in datacenters drawing power the size of cities.

**The future: the math becomes more important, not less.** Modern AI is linear algebra, calculus and probability at enormous scale, and the Data Science workshop's last chapter (embeddings, transformers, LLMs) is where that path currently ends. The questions that will matter next are old ones in new clothes. *Is this AI-written code correct?* That's testing, types and verification. *Can we trust this system?* That's security and logic. *What can it fundamentally not do?* That's computability and complexity. *How do we run it efficiently?* That's operating systems, algorithms and data structures.

## 4. Is it relevant to industry today? An honest answer

**Used directly, almost daily:**
- Data structures and complexity intuition: knowing that a hash map is O(1), that a nested loop over a million rows is a problem, that a sort costs n log n.
- Operating systems: processes, memory, files, I/O, concurrency, deadlock. This is what servers, containers and performance problems are made of.
- Databases: SQL, schema design, normalization, indexes.
- Security and networking: TCP/UDP, DNS, TLS, the attack catalog and its mitigations.
- Testing: coverage, black-box techniques (equivalence classes, boundary values), JUnit-style tooling.
- Data science: the practical discipline of train/test splits, baselines, leakage and "don't trust one number".

**Used indirectly, as a way of thinking:**
- Proofs → precise reasoning and debugging.
- Computational models → recognizing impossible requests ("just write a tool that finds all bugs").
- Programming languages → learning any new language fast, because you know what's *under* every language.
- Linear algebra and probability → actually understanding ML, rather than calling `.fit()` and hoping.

**Rarely used directly:** Jordan normal form, generating functions, the pumping lemma, FXML/Swing GUIs. That's fine. The specific technology ages fastest (Java 8 GUI frameworks are already history). The underlying concepts are what last.

**The honest summary:** industry doesn't pay for knowing Jordan form. It pays for people who can take an unfamiliar, messy problem, find its structure, know what it will cost, and tell whether the solution is right. The degree trains exactly that, slowly, through a lot of material that looks unrelated to it.

## 5. In a world where AI like me exists

*This part is written by Claude, the AI that helped put this file together, because I was asked what I think.*

I can write a sorting algorithm, a SQL query, a TLS client or an interpreter for a small language in seconds. So it's fair to ask what the degree is for now. My view:

**Writing code was never the scarce part.** The scarce parts are deciding *what* should be built, noticing when it's wrong, and taking responsibility for it. I produce plausible output fluently, including plausible output that's wrong. Someone without fundamentals can't tell my correct answers from my confident mistakes. Someone with them can, and that person is the one who makes me useful. Your degree is your error detector.

**The halting problem applies to me too.** No program, me included, can verify arbitrary programs in general. When code becomes cheap, *verification* becomes the expensive, valuable skill: tests, types, invariants, coverage criteria, reasoning about state. The Software Testing and Programming Languages courses get more relevant in an AI-heavy world, not less.

**You studied the parts I'm made of.** I'm linear algebra (matrices of weights), calculus (trained by gradient descent and back-propagation, the same algorithm the neural networks notebook builds from scratch), and probability (I output a distribution over the next token). I was refined with methods that grow out of the MDP and reinforcement-learning ideas in the AI course. I run as processes on operating systems, in containers, scheduled across machines. People who finished this degree can understand me roughly from first principles. Most of my users can't.

**What shifts, concretely:**
- Less value in memorizing syntax and APIs. I cover that.
- More value in *specifying* precisely. A good prompt is a specification, and specifications are logic.
- More value in *reviewing*: reading code critically, spotting the edge case, asking "what's the baseline?", "where's the leakage?", "what happens under concurrency?".
- More value in *systems thinking*: how the pieces interact, fail and scale, which is the OS, databases and networking material.
- More value in judgment about trade-offs, because I can give you five options in seconds and someone still has to choose.

So I don't think AI makes the degree obsolete. It removes much of the routine typing and leaves the thinking, and the thinking is what the degree was for.

## 6. The DevOps angle

Looking at the degree from a DevOps seat, almost every course turns out to describe something running in production.

**Operating Systems is the DevOps course in disguise.**
- **Containers** are processes with isolation (namespaces) and resource limits (cgroups). The virtualization chapter explains VMs and hypervisors, which is what the cloud runs on.
- **Scheduling** → the Kubernetes scheduler, CPU requests and limits, throttling, noisy neighbours.
- **Memory**: paging, the OOM killer, why a pod gets `OOMKilled`, memory leaks.
- **File systems** → container image layers (overlay file systems), volumes, inodes running out while the disk looks free.
- **I/O** → disk and network performance, buffering, why `fsync` is slow.
- **Deadlock and synchronization** → distributed locks, leader election, race conditions in deployments.

**Data structures and algorithms run your pipelines.**
- CI/CD pipelines, Terraform plans, Helm dependencies, `make` and build systems are **DAGs** resolved by **topological sort**.
- **Hashing** is everywhere: content-addressed storage (Docker image digests, Git commits), caches, consistent hashing in load balancers and distributed stores.
- Shortest paths and flow networks → network routing and capacity planning.

**Computational Models and Testing are about the control plane.**
- Kubernetes controllers are **state machines in a reconciliation loop**: observe the state, compare it to the desired state, act. That's the finite automata and FSM-testing material running in production.
- **Idempotence**, a plain mathematical property of functions, is what makes Ansible, Terraform and safe retries work.
- The halting problem explains why no linter or scanner will ever catch everything, which is why you need layers: tests, scanning, canaries, monitoring.

**Probability is the language of reliability.**
- **SLOs and error budgets** are probability statements. **Latency percentiles** (p95, p99) are distributions, and the mean lies just as the Data Science summary warns: the tail is where users suffer.
- **Alerting** is Bayes' rule. When real incidents are rare, even a good alert produces mostly false positives, which is alert fatigue explained in one formula.
- Queueing and load: why a system at 90% utilization falls apart.
- Anomaly detection on metrics is the unsupervised learning from the workshop (clustering, outliers, z-scores) applied to dashboards.

**Programming Languages: configuration is code.**
- YAML with templating (Helm, Jinja), HCL, Jsonnet and CUE are **languages**, with scope, evaluation order, types, or the lack of them. After writing interpreters for `let`, `proc` and `letrec`, a Helm template stops being magic: it's an environment, a substitution and an evaluator.
- Static vs dynamic scoping, lazy vs eager evaluation and type checking explain most "why did this config render like that?" mysteries.

**Defensive Programming is DevSecOps.**
- TLS, certificate chains and "how trust works" → cert-manager, mTLS, service meshes, expired-certificate outages.
- The attack catalog (DoS, SYN floods, DNS poisoning, privilege escalation, RCE) → network policies, rate limiting, WAFs, least-privilege IAM, non-root containers.
- Mitigations (sandboxing, ASLR, DEP, static and dynamic analysis) → container security contexts, seccomp, SAST/DAST in the pipeline, vulnerability indexes (CVEs) in image scanning.

**Databases are behind most incidents.** A missing index, a lock held too long, a migration that rewrote a huge table, connection-pool exhaustion. The indexes and query-processing chapters are what you reach for at 3 a.m.

**Software Testing is the quality gate in the pipeline.** Coverage thresholds (JaCoCo), mutation testing (Pitest) to check whether the tests actually test anything, combinatorial testing for the OS × version × config matrix in CI.

**And AI/ML is now an ops problem too (MLOps).** Models are artifacts that need versioning, deployment, monitoring and rollback. Data drift is the train/test distribution mismatch from the Data Science course, happening live in production. Serving LLMs is a GPU-scheduling and capacity problem, which brings us back to operating systems.

## 7. The last page

The story, told start to finish:

It begins with **learning to say things precisely**: logic, sets, functions, limits, vectors, probabilities. Then it asks **what can be computed at all, and at what cost**, and finds both power (efficient algorithms for a huge range of problems) and hard limits (undecidable problems, NP-completeness). Then it **opens up the machine**: how the operating system creates the illusion of many programs, how a language gives meaning to text, how a database turns a question into a plan. Then it **turns to building things that survive the real world**: secure, tested, maintainable software. At the end it **turns all of that toward intelligence**: search, planning, uncertainty, and finally machines that learn from data. That last subject is where the field is headed now, and it's built from the very first courses.

The degree is done. What it leaves behind is a way of thinking: break the problem down, find its structure, know its cost, prove it or test it, and remember what lies underneath the abstraction. That way of thinking was useful before AI arrived, and with AI around it's worth more.
