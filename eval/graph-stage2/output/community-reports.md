# Community reports · csc5051-guide-v1



## C0000 · Level 0 · 2 entities

### Community Report: /simplify and /batch Skills in Claude Code

A community inspiration post lists /simplify and /batch as skills in Claude Code, alongside other agent and coding resources. The posts were located through search and not independently verified.

#### /simplify and /batch are cited as Claude Code skills

The passage lists "/simplify and /batch as skills in Claude Code" among inspiration posts [P061].

#### Source posts were not independently verified

The passage states the posts were located through search and not independently verified [P061].



## C0001 · Level 0 · 17 entities

### B6 Project Options: Cheaper PPO and Data-Centric RL Training

The B6 track offers two option clusters: making PPO cheaper and choosing the right training data. Each cluster lists example techniques and proposals, not requirements.

#### Making PPO cheaper lists several example techniques.

The cheaper-PPO cluster names ReMax and RLOO (no value model), GRPO's group baseline (DeepSeekMath), asynchronous rollouts (AReaL), and LoRA for the policy as options [P083].

#### Cheaper-PPO proposals include rollout reuse, early stopping, prompt skipping, and efficiency reporting.

Proposals listed are reusing each rollout batch for two updates with importance correction, stopping rollouts early once the verifier can already decide, skipping prompts the policy always solves, and reporting accuracy per GPU hour and peak memory, not accuracy alone [P083].

#### The data cluster lists example data approaches.

Options named are LIMO and s1 (about 1k curated examples), 1-shot RLVR (RL on a single training problem), and dynamic sampling in DAPO (drop groups whose rewards are all equal) [P081].

#### Data proposals cover curriculum, deduplication, replay, and problem rewriting.

Proposals are a curriculum by the current policy's pass rate, deduplication by solution strategy rather than by text, replay of already-solved problems to limit forgetting, and rewriting hard problems into easier stepping stones [P081].



## C0002 · Level 0 · 67 entities

### D8 Rubric-Based Evaluation: Judges, Agreement, and Rubric Rewards

D8 asks students to write rubrics, measure judge agreement, then use rubrics as rewards, running a four-week chain from domain selection through an optional GRPO run. Judges are compared against two expert raters on the same 100 responses from four models.

#### D8's four-week structure and deliverables are specified.

Week 1 covers domain, 100 responses, and expert recruitment; Week 2 hand-written and generated rubrics plus judges; Week 3 expert ratings and agreement analysis; Week 4 an optional GRPO run and write-up [P198]. Deliverables are the rubric set with authorship, the 100-response gold set, agreement tables, and a list of criteria judges apply inconsistently [P197].

#### The judge comparison pits three judge designs against two expert raters.

Students compare a holistic 1–10 judge, a judge with hand-written rubrics, and a judge with automatically generated rubrics (contrastive generation), all on the same 100 responses from four models, against two expert raters [P196]. Agreement is measured with Cohen's κ per criterion and Spearman overall, with expert–expert agreement as the ceiling, plus discrimination between models and judge cost [P196].

#### The optional RL step has its own evaluation checks.

Students may optionally use the best rubric as a reward for a short GRPO run (Tutorial 2) and check the policy on a held-out set [P196]. For the RL step the checks are held-out rubric score, a generic quality check, and any criterion the policy learned to game [P196].

#### Domain choice is constrained to open-ended domains with two available experts.

Students pick one open-ended domain for which they can get two experts—examples given are a medical sub-specialty, legal drafting, Chinese essay grading, code review comments, and teaching feedback—and run the full chain [P195].

#### Background evidence and a related research question frame the track.

HealthBench pairs 5,000 health conversations with 48,562 physician-written criteria and finds model–physician agreement close to physician–physician agreement; rubrics then became rewards via Rubrics as Rewards, RL with Rubric Anchors, OpenRubrics, and the Checklists-are-better-than-reward-models case, with 2026 follow-ups on what goes wrong [P194]. A listed research question asks whether a rubric judge agrees with domain experts more than a holistic 1–10 judge, and whether automatically generated rubrics close the gap with hand-written ones [P178].



## C0003 · Level 0 · 9 entities

### Agents & Harness Briefs: Tools, Skills & Iterative Repair

The Agents & Harness track covers harness engineering with 11 briefs, including examples such as a pelican-on-a-bicycle in three.js, playable games, machine design with simulators, a reusable skill people actually install, an agent that writes and audits a survey, and an MLE agent that enters Kaggle on its own. An API model is noted as often enough, graded B.

#### Harness engineering examples span creative, simulation, and agentic tasks

The track lists harness engineering examples including pelican-on-a-bicycle in three.js, playable games, machine design with simulators, a reusable skill people actually install, an agent that writes and audits a survey, and an MLE agent that enters Kaggle on its own [P003].

#### The track comprises 11 briefs

The Agents & Harness track is described as having 11 briefs [P003].

#### An API model is often sufficient, graded B

The passage notes an API model is often enough, with a grade of B [P003].



## C0004 · Level 0 · 11 entities

### Evaluation, Datasets & Evidence: 14 Briefs in Two Parts

This section of the course project guide covers evaluation and datasets, listing benchmark, rubric, audit, detection, and defense topics alongside dataset types. It is organized as 14 briefs in two parts, with an API or CPU option.

#### Evaluation and datasets topics span benchmarks, rubrics, audits, detection, and defenses

The guide lists benchmarks the top models cannot pass yet, physician-style rubrics, judge audits, LLM-text detection, and injection defenses under evaluation and datasets [P006].

#### Dataset topics cover training stages, RAG corpora, and AI-built corpora

Datasets are described per training stage, as evidence-based RAG corpora, and as AI-built corpora with verifiers [P006].

#### The material is structured as 14 briefs in two parts

The section is explicitly organized as 14 briefs in two parts [P006].

#### An API or CPU option is noted

The guide mentions an API or CPU option for this section [P006].



## C0005 · Level 0 · 2 entities

### GameCraft-Bench: 140 Godot Game Tasks in Local Benchmark Archive

The archived benchmarks list includes GameCraft-Bench, described as our lab's benchmark of 140 Godot game tasks with a replay-based verifier and rubric judge. It appears in a table of tasks and benchmarks runnable locally, alongside other benchmarks with their own tracks and deadlines.

#### GameCraft-Bench is our lab's benchmark comprising 140 Godot game tasks.

The table entry for GameCraft-Bench our lab states it provides 140 Godot game tasks with a replay-based verifier and rubric judge [P296].

#### GameCraft-Bench uses a replay-based verifier and a rubric judge.

The same entry specifies the replay-based verifier and rubric judge as what the benchmark gives you [P296].

#### GameCraft-Bench is listed among archived tasks and benchmarks runnable locally.

The table is headed 'Archived tasks and benchmarks you can run locally,' and GameCraft-Bench appears as one row in it [P296].



## C0006 · Level 0 · 52 entities

### D3 Guide: LLM Text Attribution and Shadow-API Auditing

D3 asks students to detect and attribute LLM-generated text by comparing n-gram features, a fine-tuned small encoder, and an ensemble on a held-out generator family, measuring balanced accuracy or macro-F1, cross-family confusion, and paraphrase robustness [P186]. Two live or archived tasks fit: Kaggle's Name That LLM and NLPCC 2026 Shared Task 6 [P183].

#### Two tasks fit D3, with distinct formats and dates

Kaggle's Name That LLM asks which of 18 models wrote a passage, using offline notebooks under a nine-hour limit, with entry Jan. 6 and final Jan. 13, 2027 [P183][P292]. NLPCC 2026 Shared Task 6 is three-way (human-written, LLM-generated, LLM-refined) over Chinese news and academic text [P183].

#### Core comparison and deliverables

Students compare character n-grams with a small encoder on held-out prompts and test transfer across generator families [P183], and deliver the notebook, features, and a confusion analysis [P186].

#### Bonus shadow-API attribution question

A 2026 audit found 11 of 24 relay endpoints failed fingerprint verification, one sold as GPT-5 matching GLM-4-9B; the question is whether an endpoint claiming model X serves it or a mixture such as 70% X and 30% a cheaper model [P184].

#### Validation and reporting constraints

Validate first on a self-built relay mixing known models in known proportions, test only paid endpoints within their terms, and report a mismatch as evidence, not proof of intent [P185].

#### Offline scoring limits API pipelines

Many Kaggle tasks score notebooks offline with no internet and a nine-hour limit, so an API-model pipeline cannot be submitted but can serve as a local baseline [P298].



## C0007 · Level 0 · 4 entities

### F6 Track Adds Disk-Streamed 2.78T MoE Case on Single CPU

The F6 track now covers the extreme case of a memory budget, including a 2.78-trillion-parameter mixture-of-experts model streamed from disk on a single CPU. The efficiency, serving, on-device and GPU kernels area also adds an on-device protocol for phones and laptops (F8) and an evolutionary, RSI-style loop optimizing kernels or configurations under a sealed test (F9).

#### F6 includes an extreme memory-budget case: a 2.78-trillion-parameter mixture-of-experts model streamed from disk on a single CPU.

The guide states that F6 now includes the extreme case of a memory budget, specifically a 2.78-trillion-parameter mixture-of-experts model streamed from disk on a single CPU [P255].

#### Two additions this term are an on-device protocol for phones and laptops (F8) and an evolutionary, RSI-style loop optimizing kernels or configurations under a sealed test (F9).

The passage lists two additions this term: an on-device protocol for phones and laptops (brief F8) and an evolutionary, RSI-style loop that optimises your own kernel or configuration under a sealed test (F9) [P255].



## C0008 · Level 0 · 15 entities

### HCI Briefs: Interactive 3D/VR, Digital Humans, and Education & Interaction

The HCI track covers interactive 3D/VR worlds, digital humans, and education & interaction, organized as 20 briefs in two parts and described as demo-heavy D. Example topics span LLM NPC campuses, adaptive three.js scenes, dancing avatars, assistants, a JEPA-style world model, and educational content formats.

#### HCI track scope and structure

The HCI track is defined by interactive 3D/VR worlds, digital humans, and education & interaction, and is structured as 20 briefs in two parts, marked demo-heavy D [P005].

#### Example project topics listed

Illustrative topics include a campus with LLM NPCs, adaptive three.js scenes, dancing avatars, a visual personal assistant, a WebXR assistant, and a JEPA-style world model [P005].

#### Education-oriented content examples

Education & interaction examples include textbook skits, math videos, 3D lessons, an AI lecture series, and content pipelines for special audiences [P005].

#### Interaction question example

The listed topics also include 'when to ask,' presented as an example within the HCI briefs rather than a stated requirement [P005].



## C0009 · Level 0 · 19 entities

### Section 3 Guidance: Learning from Other Courses, Labs, and Competitions

Section 3 recommends studying other courses' public project archives, assignment chains, and final-project lectures to see what a four- to ten-week team can finish and what reviewers reward, with links checked on Nov. 3, 2026 [P332]. A separate competitions listing covers Tianchi, Kaggle, NeurIPS 2026, and archived NLPCC/CCKS tasks, including a course protocol for turning a contest into a research project [P009].

#### Other courses' public materials are suggested as a learning resource.

Public project archives, assignment chains, and final-project lectures from similar courses are described as worth an evening each, showing what a four- to ten-week team can finish and what reviewers reward [P332].

#### The competitions listing spans Chinese and international contests.

It names Tianchi, Kaggle, NeurIPS 2026, and archived NLPCC/CCKS tasks, with 20+ contests and dates checked Nov. 3 H [P009].

#### A course protocol exists for converting a contest into a research project.

The competitions entry includes the course protocol for turning a contest into a research project [P009].

#### CCKS 2026 tasks are hosted on Tianchi and include specific task types.

Tasks include a cultural-tourism knowledge graph (entity extraction and disambiguation, cross-modal knowledge expansion) and an LLM behaviour-control evaluation; even after deadlines, task definitions and data are useful local benchmarks [P286].

#### Competition dates require verification and some platform rules constrain participation.

Dates were checked on November 3, 2026, and users should confirm on the organizer's page before planning around a date [P284]. Many Kaggle tasks score notebooks offline with no internet and a nine-hour limit, so an API-model pipeline cannot be submitted though it can be a local baseline, and Chinese contests often require real-name registration and platform accounts (Tianchi, 息壤, 星辰), which should start in week 1 [P298].



## C0010 · Level 0 · 88 entities

### C6/C7 Embodied AI Project Briefs: Active EQA and Frozen Policy Robustness

The guide specifies two Track C projects: C6 tests question-guided exploration for active embodied question answering in a simulated home, and C7 tests a small adaptation or recovery rule against a frozen manipulation policy. Both are tied to named simulators, baselines, and deliverables.

#### C6 compares four answering conditions under a fixed 20-action budget.

C6 contrasts answering from the start view (lower bound), random or frontier exploration then answer, question-guided exploration where the model names where evidence should be and stops when confident, and the same plus a semantic map, all with the same model and 20-action budget [P127]. It measures accuracy against simulator state, OpenEQA's LLM-Match score checked by hand on a sample, actions used, an efficiency-weighted score, and a failure split of never saw evidence, saw but misread, or stopped too early [P127].

#### C6's task setup uses OpenEQA's active split or 60 AI2-THOR questions.

The task is fixed and small: use the active split of OpenEQA (HM3D homes in Habitat) or write 60 questions in AI2-THOR whose answers are read from simulator state [P126]. The agent is a vision-language model with a short action list and a 20-action budget, ending an episode by answering; the research question is how much question-guided search saves and which failure remains [P126]. The week plan runs simulator and start-view baseline, then random and frontier exploration with the checker, then question-guided agent and map at matched budget, then replays, failure analysis, and write-up [P128].

#### C6 deliverables and starting references are specified.

Deliverables are the question set with ground truth, the agent, replays for each condition (top-down path plus first-person frames), and the failure table [P127]. Starting points are OpenEQA (CVPR 2024; episodic-memory and active splits, LLM-Match metric; code), Explore until Confident (RSS 2024; a stopping rule for active EQA), AI2-THOR, Habitat 3.0, and Qwen3-VL as the vision model [P128].

#### C7 compares a frozen policy against one small adaptation or one recovery rule.

C7 takes an existing vision-language-action policy on a single pick-and-place task in simulation and does not train a new policy; instead it tests one small adaptation (a few LoRA steps on perturbed episodes) or one recovery rule (re-grasp on detected failure) against the frozen policy [P129]. It compares frozen policy, frozen plus recovery rule, and small adaptation on seen and perturbed object placements, measuring success by placement and perturbation, extra steps used, and regressions on the unperturbed case [P129]. Deliverables are evaluation scripts, per-episode logs, and video replays of failures [P129].

#### C7 starts from OpenLET, LeRobot/SmolVLA-LIBERO, LIBERO, ManiSkill, and LLaVA-VLA.

C7's starting points are the OpenLET Embodied Intelligence Challenge (simulation round to Dec. 31), LeRobot and SmolVLA-LIBERO, LIBERO, ManiSkill, and LLaVA-VLA (a plain VLA baseline meant for students) [P130]. The OpenLET winter simulation round runs Sep. 29 to Dec. 31, 2026, covering simulation-based manipulation with a provided policy and reporting success by placement and perturbation (brief C7), with hardware rounds later [P286].



## C0011 · Level 0 · 4 entities

### Pelican Benchmark and Held-Out Variants in Course Materials

The course materials reference Simon Willison's pelican benchmark, including his talk 'The last six months in LLMs, illustrated by pelicans on bicycles' and '2026 in LLMs (so far).' His rule of changing the animal and vehicle when models draw a perfect pelican is mirrored by the project's held-out variants.

#### Willison's pelican benchmark is cited as course material

The guide lists Simon Willison's pelican benchmark alongside his video and annotated slides, 'The last six months in LLMs, illustrated by pelicans on bicycles,' and '2026 in LLMs (so far)' [P059].

#### Held-out variants follow Willison's change-the-animal-and-vehicle rule

Willison's rule is that when models draw a perfect pelican, you change the animal and the vehicle; the guide states that the project's held-out variants do the same [P059].

#### Lecture 6 is the backbone reading for Track A

Lecture 6, 'Agent design patterns and scaffolds,' is identified as the backbone reading for Track A [P059].



## C0012 · Level 0 · 5 entities

### Community Report: D13 Training Dataset Release Guidance

The D13 project asks students to build and release a training dataset for one stage, choosing the stage first because format and quality checks follow from it. Students should pick an under-covered domain or audience and build 2k–50k items with provenance.

#### Stage selection precedes format and quality-check decisions.

The guide states students should choose the stage first, because the format and the quality checks follow from it [P213].

#### Dataset scope: under-covered domain and 2k–50k items with provenance.

Students should choose a domain or audience nobody has covered well and build 2k–50k items with provenance [P213].

#### 2026 open releases named as models to imitate.

The 2026 open releases to imitate are Tulu 3, HelpSteer, DAPO-Math and the K2 Horizon data drop [P213].

#### Validation is by training a small model comparison.

The dataset should be validated by training a small model on the student's data against the same model on an existing dataset of the same size [P213].



## C0013 · Level 0 · 9 entities

### Competition Tracks Relevant to NLP Course Project: iFlytek Agent Track and C14-AI 2026 HarmonyOS/Ascend Tracks

Two Chinese competition tracks are identified as relevant to the course project: the iFlytek AI Developer Competition agent track / 星火杯 on the 星辰 Agent platform, and the C14-AI 2026 (HarmonyOS / Ascend tracks). The iFlytek cycle is to be verified as running Dec. 26, 2025 – Apr. 9, 2026, and a new cycle may open during the project window.

#### iFlytek agent track cycle dates and platform

The iFlytek AI Developer Competition agent track / 星火杯 is to be verified as running Dec. 26, 2025 – Apr. 9, 2026, and involves campus agent-building contests on the 星辰 Agent platform; the previous cycle opened in late December, so a new cycle may open during the project window [P289].

#### C14-AI 2026 tracks and team size

The C14-AI 2026 (HarmonyOS / Ascend tracks) official site lists archived 2026 finals announced and a next edition in spring 2027; teams are of up to three, with AI application projects on HarmonyOS or Ascend [P289].

#### Carrying a prototype into the 2027 edition

A Track C or C prototype built this term can be carried into the 2027 edition of the C14-AI competition [P289].



## C0014 · Level 0 · 2 entities

### KernelBench · TritonBench: 250 Kernel Tasks and Public Leaderboards

The archived benchmarks list includes KernelBench · TritonBench, which provides 250 kernel tasks in three levels along with public leaderboards for CUDA and megakernel variants. It is associated with track H in the guide's benchmark table.

#### KernelBench · TritonBench offers 250 kernel tasks across three levels.

The benchmark entry states there are 250 kernel tasks in three levels [P296].

#### Public leaderboards cover CUDA and megakernel variants.

The same entry notes public leaderboards for CUDA and megakernel variants [P296].

#### The benchmark is listed under track H.

The track column marks KernelBench · TritonBench as H [P296].



## C0015 · Level 0 · 53 entities

### C19 Reusable AIGC Content Pipeline with Human-in-the-Loop

C19 asks students to build a reusable AIGC content pipeline for one audience and format, comparing a fully automatic pipeline, pipeline plus automated checks, and pipeline plus checks plus 10 minutes of human editing per item on the same 30 briefs [P161][P160].

#### Three conditions are compared on identical briefs

The comparison covers a fully automatic pipeline, pipeline + automated checks (reading level, source fidelity, safety), and pipeline + checks + 10 minutes of human editing per item, all on the same 30 briefs [P161].

#### Evaluation uses a blinded audience rubric plus checks and cost/time

Measurement includes a blinded rubric scored by two people from the audience's world (e.g., teacher, parent, nurse), reading-level and fidelity checks, cost and time per item, and a taxonomy of which edits humans make most [P161].

#### Deliverables and weekly milestones are specified

Deliverables are the templated pipeline, 30 items in each condition, the rubric, the edit taxonomy, and a released content pack with provenance; milestones run Week 1 audience/format/30 briefs/rubric, Week 2 pipeline + automated checks, Week 3 human-edit condition and blinded rating, Week 4 content pack and write-up [P161].

#### Audience and format are chosen from examples, not fixed requirements

Students choose one audience and one format from examples such as a picture book explaining AI to five-year-olds (a Lecture 8 "special topic"), audio-described science stories for blind pupils, simplified-Chinese safety cards for migrant workers, nursing-handover drills, Cantonese-opera synopses, or case vignettes for a specific major [P160].

#### Starting materials and a caution about unguarded AI help

Suggested starting points include happy-llm and Happy-Medical-AI, Bastani et al. (PNAS 2025) on unguarded AI help harming learning (design the checks accordingly), image models Qwen-Image and FLUX, TTS CosyVoice 3, accessibility references in Track E (E5), and posts on Gemini Live "Guided Vision" and Visionauta [P162].



## C0016 · Level 0 · 104 entities

### Community Report: Speech-to-3D Printing, AI Assistants, and Game Design Tracks

The guide presents three project tracks: H7 speech-based 3D printing, E4 AI assistants for novices vs. experts, and H5 AI game design. Each specifies comparison conditions, metrics, and deliverables drawn from cited sources.

#### H7 compares three generation pipelines on spoken 3D-printing requests.

H7 compares one-shot generation, a generation plus printability repair loop, and the loop plus one clarifying question about dimensions or use, tested on 30 spoken requests from 10 users [P326]. The pipeline is speech recognition, a CAD-code generator (CadQuery, build123d, or Blender Python as in BlenderLLM), a printability check, and a slicer [P325]. Metrics include printable rate, dimension error, user acceptance, and filament and time per accepted object [P326].

#### E4 tests assistant designs and retention after removal.

E4 compares no assistant, an unrestricted assistant, and a guardrailed assistant that explains but does not solve, between participants matched on a pre-test, with a delayed post-test without any assistant [P245]. It measures task score and time with the assistant, post-test score without it, the novice–expert gap, and self-reported reliance, keeping n small (20–40) with honest confidence intervals [P245]. Bastani et al. (PNAS 2025) found unrestricted GPT-4 lowered scores when removed, while a tutor-style guardrailed version did not hurt [P244].

#### H5 compares game-generation pipelines and includes a real-payment pricing experiment.

H5 compares one-shot generation, generation plus automatic replay-and-repair, and generation plus repair plus one round of user edits in plain language, on the same 30 user prompts [P322]. It measures launchable rate, user-judged playable rate, time to an accepted game, cost per accepted game, and what users asked to change [P322]. Deliverables include the generator, 30 games, the user-edit log, and a pricing experiment with at least one real payment [P322].

#### The harness track frames iterative repair as a matched-budget question.

Track A frames an agent as model plus harness, asking whether at a matched budget a loop that sees executable feedback beats one-shot generation or independent sampling, and what each success costs [P029]. Because the model is usually an API call, engineering effort goes into isolation, replay, and scoring [P029].



## C0017 · Level 0 · 3 entities

### Community Report: 39.9 s, 65B-Entry N-Gram Table, New Softmax and Optimizer

The supplied guide passages mention a 39.9 s result involving a 65B-entry n-gram table with a new softmax and optimizer, alongside other speedrun-related items. The passages also note a 6.7-second record and a rules debate, plus a 75.4 s result from a faster ReLU2 kernel.

#### A 39.9 s result is tied to a 65B-entry n-gram table, a new softmax and an optimizer.

The guide lists '39.9 s: a 65B-entry n-gram table, new softmax and optimizer' among speedrun-related items [P100].

#### A 6.7-second record and a rules debate are mentioned.

The passage references 'the 6.7-second record and the rules debate' in the nanoGPT speedrun context [P100].

#### A 75.4 s result comes from a faster ReLU2 kernel.

The guide states '75.4 s from a faster ReLU2 kernel' [P100].

#### Paired-head attention is noted as giving 3% for zero parameters.

The passage lists 'paired-head attention: 3% for zero parameters' [P100].

#### An open question asks why this is not fully automated yet.

The passage ends with 'why is this not fully automated yet?' [P100].



## C0018 · Level 0 · 89 entities

### C2 and C3 Project Guide: Adaptive three.js Worlds and Audio-Driven Dance Avatars

The guide specifies two project tracks: C2 builds a three.js browser scene with AI-generated glTF assets that adapts to free-text or structured preferences, and C3 retargets motion clips to a rigged avatar that dances to audio with optional short style instructions. Both define comparison conditions, metrics, and weekly deliverables.

#### C2 compares fixed layout, free-text preference adaptation, and structured preference adaptation over one shared asset library with identical preview and undo controls.

The track measures fraction of requests satisfied, unintended scene changes, user corrections, asset load failures, and frame time, and delivers a playable scene, an asset library with generation prompts, and evaluation traces for a fixed request set [P117]. Assets are generated with an image-to-3D model and imported as glTF into one browser scene [P116].

#### C3 compares fixed playback, beat-matched retrieval, and retrieval conditioned on both audio and a short style instruction on held-out tracks.

A short style instruction such as "sharper on the beat" should change which clips are chosen and how transitions are made [P119]. Metrics are beat alignment between movement accents and audio beats, transition jerk or foot sliding, and blinded style preference; deliverables are a browser or recorded demo, 8–12 scored clips per condition, and scoring scripts [P119].

#### C3's four-week plan sequences rig and clip library, then audio plus language conditioning, then scoring, then a demo with matched comparisons.

Week 1 covers the rig, clip library, and fixed playback; Week 2 audio plus language conditioning; Week 3 scoring 8–12 clips; Week 4 a demo with matched comparisons [P120]. Suggested starting points include AIST++, AI Choreographer, EDGE, AtomicDance, three-vrm and Mixamo, and librosa beat tracking [P120].

#### C2's four-week plan builds the asset and preference schema, then two adaptation variants, then runs the same requests through all variants, then delivers the playable scene and traces.

Week 1 is asset plus preference schema with 10–20 assets, Week 2 two adaptation variants, Week 3 the same requests through all variants, and Week 4 the playable scene, traces, and figure [P117]. Suggested starting points include TRELLIS.2 (MIT, GLB with PBR), Hunyuan3D 2.1, three.js glTF loading, and HY-World 2.0 for whole scenes [P118].

#### A related research question asks whether audio plus a short style instruction improves beat alignment and blinded style preference over beat-matched retrieval.

This question is posed for 3D worlds and digital humans [P110], matching the C3 comparison of retrieval conditioned on both audio and a style instruction against beat-matched retrieval [P119].



## C0019 · Level 0 · 3 entities

### Viewpoint-Dependent Reference Resolution and 3D QA Citation in NLP Course Project Guide

The guide proposes research questions on viewpoint-dependent references in 3D worlds and digital humans, including measuring VLM resolution accuracy from fixed versus user-aligned views and requiring a 3D QA system to cite the object and measurement used. It also lists separate optional directions on adaptive screenshot cropping and NPC event memory.

#### Viewpoint-dependent references change meaning with the camera, motivating measurement of VLM resolution accuracy.

The guide states that "The cup on my left" changes meaning with the camera and proposes measuring how often a VLM resolves such references correctly from a fixed versus a user-aligned view [P142].

#### The proposed 3D QA system should cite the object and measurement used, with citation correctness scored separately.

The guide proposes making a 3D QA system cite the object and the measurement it used, and scoring citation correctness separately from answer correctness [P142].

#### Answers to viewpoint-dependent reference questions should be supported by geometric evidence.

The guide specifies answering with geometric evidence for the viewpoint-dependent reference question [P142].

#### Separate optional directions cover adaptive screenshot cropping and NPC event memory.

The guide lists adaptive screenshot cropping for GUI or 3D agents, asking whether a model-chosen crop beats a fixed grid at the same token budget, and per-character event memory for NPCs comparing a flat log, a summarised memory, and a retrieval memory on dialogue consistency over long play sessions [P142].



## C0020 · Level 0 · 6 entities

### Ground Rules for 3D Studies in the NLP Course Project

The guide's 3D studies section lists ground rules for interactive 3D worlds, AR/VR, embodied AI and digital humans briefs C1–C10. These cover environment scope, held-out items, matched scene access, separate scoring, and recorded replays.

#### Start small and reuse assets

The ground rules direct starting with one small environment and reusing assets [P108].

#### Hold out layouts, tasks or requests

Layouts, tasks or requests are to be held out [P108].

#### Keep scene access identical between methods

Scene access should stay identical between methods unless access itself is the variable [P108].

#### Score with a separate checker reading simulator state

Scoring should use a separate checker that reads simulator state, not the model that acted [P108].

#### Record replays for visible failures

Replays should be recorded so a reader can see the failure, not just the number [P108].



## C0021 · Level 0 · 8 entities

### Poster Session Presentation Requirements for NLP Course Project

The poster session guide specifies presentation order, demo format, and story-length versions. Posters are rated by other groups and TAs.

#### Presentation order: question and comparison figure first, architecture diagram second

The guide directs presenters to lead with the question and the comparison figure, with the architecture diagram coming second [P359].

#### Demo format and failure case readiness

Presenters should bring a live demo or a recorded replay on a laptop and have the failure case ready to show, not only the success [P359].

#### Two story-length versions required

Presenters should prepare both a 90-second version and a 5-minute version of the story [P359].

#### Rating by other groups and TAs

Posters are rated by other groups and TAs [P359].



## C0022 · Level 0 · 4 entities

### AIMO Progress Prize 3 Benchmark Details

The AIMO Progress Prize 3 track offers 50 public olympiad-style problems selected to be "AI-hard" and closed on April 15, 2026. It is described as a hard set for test-time scaling studies.

#### AIMO Progress Prize 3 comprises 50 public olympiad-style problems chosen to be "AI-hard."

The archived tasks table lists AIMO Progress Prize 3 as providing 50 public olympiad-style problems selected to be "AI-hard" [P296].

#### The AIMO Progress Prize 3 track closed on April 15, 2026.

The same entry states the track closed Apr. 15, 2026 [P296].

#### AIMO Progress Prize 3 is characterized as a hard set for test-time scaling studies.

The table describes this benchmark as a hard set for test-time scaling studies [P296].



## C0023 · Level 0 · 2 entities

### Faster ReLU2 Kernel Speedup in nanoGPT Speedrun Context

A community report on the 75.4-second result attributed to a faster ReLU2 kernel, situated within nanoGPT speedrun discussion that also references a 6.7-second record and a 39.9-second n-gram/softmax/optimizer result.

#### A faster ReLU2 kernel is credited with a 75.4-second result.

The passage lists '75.4 s from a faster ReLU2 kernel' among speedrun-related items [P100].

#### The 75.4-second figure appears alongside other speedrun milestones.

The same passage mentions a 6.7-second record and a 39.9-second result using a 65B-entry n-gram table with new softmax and optimizer [P100].

#### The speedrun context includes a rules debate.

The passage references 'the 6.7-second record and the rules debate' [P100].

#### The passage also notes paired-head attention achieving 3% for zero parameters.

It states 'paired-head attention: 3% for zero parameters' [P100].

#### An open question about full automation is raised.

The passage asks 'why is this not fully automated yet?' [P100].



## C0024 · Level 0 · 69 entities

### E2 Dialect and Minority-Language Cost Audit: Project Guide Summary

The E2 track asks teams to replicate two published audit designs on languages close to them, comparing varieties against Mandarin and English using matched-guise probing. A separate B6 track proposes an original SFT/RL variant tested at matched compute rather than a reproduction.

#### E2 replicates Ahia et al. (EMNLP 2023) and Hofmann et al. (Nature 2024) on named language varieties.

The guide lists 粤语, 闽南语, 客家话, 藏语, 维吾尔语, 壮语, or a Southeast Asian language as candidate varieties, compared against Mandarin and English, using matched-guise probing with the same content in two varieties and decisions (job, credit, medical urgency) that should not change [P239].

#### E2 specifies four models, two intervention types, and a defined measurement set.

Teams compare four models (two API, two open) on matched content across varieties, with a tokenizer-level intervention (byte-fallback, vocabulary extension) or a prompt-level one (translate-then-answer) as the fix condition; measures include tokens per sentence, latency and price per task, task accuracy, and the decision gap between varieties with confidence intervals, plus agreement of two native-speaker raters [P240].

#### E2 deliverables and starting points are enumerated.

Deliverables are the parallel probe set with native-speaker validation, the audit scripts, and a cost-and-quality table per variety [P240]; starting points are Ahia et al., matched-guise probing code, Petrov et al. (NeurIPS 2023) on tokenizers introducing unfairness, AceGPT for vocabulary expansion and native alignment for Arabic, and IrokoBench as a format reference, pairing with B7 [P241].

#### B6 is framed as an original twist, not a reproduction, at matched compute.

B6 asks teams to pick one SFT or RL ingredient, propose their own variant, and show at matched compute whether it helps and why; the guide notes several highly cited post-training results of 2024–2026 are few-line changes, fitting four weeks and one GPU, and that the twist should be the research question [P079].

#### B6 comparison conditions and measurements are specified.

B6 compares the unmodified baseline recipe, the published variant, and the team's twist with the same base model (for example Qwen3-0.6B or 1.7B), same data, GPU hours and seeds, plus one ablation removing the part of the twist believed to matter; measures include accuracy and Pass@k on MATH-500, GSM8K or a code set, an out-of-distribution set, entropy and response length during training, and GPU hours and peak memory per point gained [P084].



## C0025 · Level 0 · 111 entities

### On-Device Benchmarking and Edge MoE Pipelines in the NLP Course Guide

The guide specifies an on-device benchmark track (F8) comparing runtimes, quantizations, and drafting on fixed prompts, and an edge real-time pipeline track (F6) testing memory-budget policies on mixture-of-experts models. A JEPA-style world-model track (C10) compares latent planning against an LLM planner in one small environment.

#### F8 requires measuring time to first token, decode tokens per second, peak memory, energy per 100 tokens, task-set accuracy, and thermal throttling over a 10-minute run.

The benchmark compares llama.cpp, MLC-LLM, ExecuTorch, MNN-LLM, MLX, and Android AICore across Q8, Q4, and 2-bit quantization, with and without speculative or n-gram drafting, on the same model and prompts [P274]. Deliverables are a runnable measurement script, a trade-off table, and a recommended configuration per latency target, staged across Weeks 1-4 [P274].

#### F8's research question is framed as a protocol, not a demo, using a fixed 50-prompt task set and fixed measurement script.

The question asks which runtime, quantization, context length, and speculative-decoding setting meets a stated latency target on your device, and what each costs in accuracy and battery [P273]. Gemma 4 E2B reportedly runs on an iPhone 17 Pro at roughly 40 tokens per second with MLX, but quoted post numbers must be reproduced with the F8 protocol before citing [P273][P280].

#### F6's bonus asks how far a memory budget stretches, using kimi-k3-in-c as the reference.

kimi-k3-in-c runs the 2.78-trillion-parameter Kimi K3 on one CPU in portable C99 with no GPU or BLAS; only 16 of 896 experts fire per layer (about 104B active parameters), so the dense trunk stays in RAM while 1.45 TB of routed 4-bit experts stream from NVMe through an LRU cache with prefetching [P268]. Output is byte-identical from 8 GB of RAM (about 26 s per token) to 128 GB (about 6 s), and allocation beats capacity: at 128 GB, giving the trunk memory before the expert cache was worth 1.69× [P268].

#### F6 compares configurations under the same budget and tests one original policy at three or four memory budgets.

The bonus compares LRU caching against your cache or prefetch policy on the same prompts, checking that output stays identical, and measures end-to-end latency, memory, fixed-task-set accuracy, battery or power if possible, resident cache hit rate, share of wall-clock spent on disk reads, and tokens per second per GB of RAM [P270]. The idea is reproduced on a mixture-of-experts model that fits your disk (OLMoE-1B-7B, Qwen3-30B-A3B), testing frequency-based caching, prefetching the next layer's experts from the router, a different trunk/cache split, or lower-precision experts [P269].

#### C10 compares a latent planner against an LLM planner in one small environment.

The project trains or fine-tunes a compact predictive model in PushT, a MetaWorld task, or a 2D game you write, then compares a latent planner against an LLM asked to choose the next action from a text description [P135]. A related research question asks where a small latent world model with model-predictive control beats an LLM planner, and whether combining them (LLM sub-goals, latent execution) keeps the best of both [P111].



## C0026 · Level 0 · 84 entities

### C4 Visual Personal Assistant and A2 GameCraft-Bench Briefs

Two project briefs are described: C4 builds a visual personal assistant that sees, remembers and asks which object is meant, while A2 compares AI game-building workflows on GameCraft-Bench. Both run four weeks and end in demos or artifacts with controlled comparisons.

#### C4 assistant scope and request types

C4 builds a small visual assistant from a first-person video stream, with state as a memory of timestamped observations, handling requests about now, about the past, and ambiguous ones where asking which object is meant may be right [P121]. It pairs with C16 on when an assistant should ask and D1 on long-context failures [P124].

#### C4 comparison conditions and metrics

For memory questions C4 compares current frame only, uniformly sampled frames in a long-context model, and retrieval over a timestamped memory of captions and objects; for ambiguous requests it compares best guess, always ask, and ask only when more than one candidate remains plausible after grounding, with the same model throughout [P122]. It measures accuracy on 100–200 held-out questions with gold answers from annotated timestamps, latency per answer, memory size and tokens per hour of video, plus correct selections and questions asked [P122].

#### C4 four-week schedule

Week 1 covers video source, 150 questions and a frame-only baseline; Week 2 long-context and memory variants; Week 3 the ambiguous set and ask-when-ambiguous trigger; Week 4 demo, replays and write-up [P124].

#### A2 workflow comparison and deliverables

A2 compares a direct build agent, plan-then-build, and plan-build-replay-repair on a fixed subset spanning two or three families at a matched token or time budget, measuring project launch rate, implemented mechanics, held-out replay completion and cost per playable project [P040]. Deliverables are launchable projects, replays, a failure taxonomy and the harness configuration, with Week 1 install and reproduce one task, Week 2 implement the three agent variants, Week 3 run the fixed subset, Week 4 replays and failure analysis [P040].

#### Track C demo grading

Both C HCI parts end in a demo and are graded on the controlled comparison behind it: fix the scene or lesson, hold out tasks, score with an independent checker, and measure interaction as task success, fidelity and transfer rather than engagement [P105].



## C0027 · Level 0 · 49 entities

### D10 and D11 Agentic RAG Projects: Regression Suites and Retrieval Triggers

Two project tracks build agentic RAG systems: D10 assembles workflow components and measures them with a regression suite over a versioned corpus, while D11 tests retrieval triggers and conflict resolution on deliberately versioned documents. Both specify deliverables and metrics drawn from the same research questions.

#### D10 builds the pipeline incrementally and evaluates it by ablation

D10 implements query planner (decomposition), retriever ensemble, draft and critic, and citation repair one at a time, then a regression suite of gold questions over a versioned corpus so every change is measured; the research result is an ablation across components comparing classical RAG vs. each added component at matched latency where possible [P210].

#### D10 metrics and deliverables are fixed

D10 measures groundedness, citation correctness, regression pass rate, and end-to-end latency, and delivers the pipeline, the suite, and the ablation table [P210].

#### D11 tests retrieval timing and conflict handling on a versioned corpus

D11 constructs a corpus with deliberate version conflicts (an old and a new guideline) and questions whose answers changed, testing when the system retrieves, how it resolves conflicts, and whether it reports the version it used [P211].

#### D11 compares three retrieval strategies with four metrics

D11 compares always retrieve, retrieve on uncertainty, and retrieve with version-aware ranking, measuring correct-version rate, conflict detection, unnecessary retrievals, and latency; it delivers the versioned corpus and the test set [P211].

#### Shared research questions motivate both tracks

The research questions ask which agentic RAG component (query planning, retriever ensemble, draft-and-critic, citation repair) moves groundedness most per unit of latency, and when a system should retrieve at all and what happens with conflicting or stale sources [P206].



## C0028 · Level 0 · 50 entities

### D9 Auditable Evidence Chains: RAG with Span Verification and Abstention

Project D9 compares RAG against RAG with span verification and abstention using the same retriever and model, evaluated on 50–100 held-out questions including ambiguous and unanswerable ones. It runs over four weeks from baseline RAG to a source-inspection demo and write-up.

#### D9's comparison design and metrics

D9 compares RAG with RAG + span verification + abstention under the same retriever and model, measuring span recall, claim support, citation completeness, error rate among answered questions, and coverage [P209]. Evaluation uses 50–100 held-out questions including ambiguous and unanswerable ones, plus a manual audit of a sample [P209].

#### Four-week D9 schedule and deliverables

Week 1 covers corpus, 50–100 questions, and baseline RAG; Week 2 adds the span verifier and abstention; Week 3 runs matched runs and a manual audit; Week 4 is the inspection demo and write-up [P209]. The demo uses public evidence and offline scenarios [P209].

#### Related research question on span verification

A listed research question asks whether verifying each answer claim against a cited source span reduces unsupported answers at acceptable cost in coverage [P206]. It also asks when a system should retrieve at all and what happens with conflicting or stale sources [P206].

#### Report structure reviewers expect

The six-page main text covers abstract and introduction, related work citing three to six papers or systems plus benchmarks and tools, a reimplementable method, evaluation details (data or environment, held-out split, metrics, checker, seeds, hardware, cost), results, failures and limitations with a concrete failure case, and contribution and AI-use statements [P357].

#### C1 campus slice scope and asset caution

C1 is a GTA-style CUHK-Shenzhen campus with LLM characters; the campus slice is far smaller than Taipei Rush, so saved time should go to characters and evaluation, using one's own name and assets [P113]. Taipei Rush was built by one developer with coding agents in about a month (Oct. 2026), showing how cheap the map has become while characters and evaluation remain the student's job [P138].



## C0029 · Level 0 · 3 entities

### Draft–Target Compatibility and Acceptance Measurement in Speculative Decoding

The guide poses a bonus question on whether a draft model must be trained per target model, proposing a one-draft/three-target experiment that measures acceptance loss and recovery. It also notes that heterogeneous-vocabulary methods remove the shared-tokenizer constraint.

#### Bonus question asks whether the draft must be trained for each target model.

The guide frames this as a bonus question and notes EAGLE-style heads are trained on one target's hidden states, with a small draft usually just a smaller sibling of the target [P265].

#### Proposed experiment: one draft and three targets, measuring acceptance fall.

The three targets are the original, a fine-tuned or RL-tuned version of it, and a different family with a compatible tokenizer; the task is to measure how much acceptance falls [P265].

#### Re-alignment options and reporting of acceptance recovery.

Re-align the draft to each target by distillation on the target's outputs (DistillSpec) or by online updates on live traffic (online speculative decoding), then report how many target-generated tokens of training buy back how much acceptance [P265].

#### Heterogeneous-vocabulary methods relax the tokenizer constraint.

Methods for heterogeneous vocabularies remove the shared-tokenizer constraint [P265].



## C0030 · Level 0 · 4 entities

### AMD + GPU MODE: LLM Inference on MI355X Competition Listing

A ML Contests listing covers the AMD + GPU MODE: LLM inference on MI355X competition, involving inference performance optimization on AMD GPUs with a large prize pool and hardware access through the organizer. Protocol lessons are noted as applying to brief F3.

#### Competition focus and hardware access

The listing describes inference performance optimization on AMD GPUs with a large prize pool and states that access to the hardware is through the organizer [P294].

#### Protocol lessons apply to brief F3

The listing notes that protocol lessons apply to brief F3 [P294].



## C0031 · Level 0 · 92 entities

### D12/D13 Data Pipeline and Dataset Release Tracks: Scope and Deliverables

The guide describes D12 (a reproducible data pipeline with deduplication and quality scoring) and D13 (build and release a training dataset for one stage), each with specified deliverables and evaluation measures. D13 requires choosing the stage first, since format and quality checks follow from it.

#### D12 requires a cleaning pipeline covering extraction, language ID, deduplication, quality scoring, and PII/toxicity checks, evaluated downstream.

The pipeline is to be evaluated on a small training run or an existing model's fine-tune, with measures including coverage and quality scores, downstream gain, and PII and toxicity leakage; deliverables are scripts, data cards (sources, licenses, risks), and ablations [P212].

#### D12 offers alternatives, including comparing two deduplication or filtering policies at the same output size.

Listed alternatives are a small preference dataset studying instruction-following effects, synthetic vs. curated human data for one task, selecting the hardest SFT examples, and auditing train–test overlap; starting points are datatrove, Dolma toolkit, and synthetic data for instruction tuning [P212].

#### D13 requires selecting the stage first because format and quality checks follow from it, then building 2k–50k items with provenance.

Domain or audience examples include a Chinese dialect, a vocational trade, a university's regulations, a hospital department's FAQs, a game engine's API, or one's own course lecture notes; validation is by training a small model on your data against the same model on an existing dataset of the same size [P213].

#### D13's pre-training/continued pre-training row format is one document per row with text, source, url, date, and license.

Quality checks that matter for that stage are language ID, exact and near deduplication, quality classifier, PII removal, contamination against eval sets, and mixing ratios; public examples are FineWeb-Edu, Dolma, and Nemotron-CC [P214].

#### D13's comparison and ablation require matched conditions and specified measures, with delivery on Hugging Face.

Compare your dataset vs. an existing dataset of the same stage and size, same base model and training recipe, plus an ablation removing your main quality check; measure downstream task score, contamination rate, validator rejection rate, cost per item, and a data-card checklist score, delivering the dataset with a card and generation/validation scripts [P216]. The four-week plan runs stage/domain/format validator/500-item pilot, scale to the full set, matched-size training comparison, then card, release, and write-up [P217].



## C0032 · Level 0 · 9 entities

### ARC Prize 2026 Paper Track and ARC-AGI-2/3 Study Options

The ARC Prize 2026 Paper Track requires a write-up documenting a real ARC-AGI-2 or ARC-AGI-3 submission, with papers due Nov. 8 (arcprize.org) or Nov. 9 (Kaggle), 2026. The 2026 prediction tracks closed Nov. 2, but public ARC tasks remain available for program-search and memory studies.

#### Paper Track deadline and submission requirement

The ARC Prize 2026 Paper Track requires a write-up documenting a real ARC-AGI-2 or ARC-AGI-3 submission, with papers due Nov. 8 (arcprize.org) / Nov. 9 (Kaggle), 2026 [P291].

#### Prediction tracks closed; public tasks remain

The 2026 ARC Prize prediction tracks closed Nov. 2, and the public tasks remain available for program-search and memory studies [P291][P296]. Winners were announced Dec. 4 [P296].

#### Proposed study: program search vs. direct prediction on ARC-AGI-2

A proposed option is to compare direct grid prediction with executable program search on ARC-AGI-2, allocating and reporting the search budget across tasks [P049].

#### Proposed study: memory design in ARC-AGI-3

Another proposed option is testing how an agent's memory design affects progress in the public ARC-AGI-3 interactive environments, e.g., flat vs. summarised vs. retrieval memory [P049].

#### Suggested measures and deliverables for the study

Suggested measures are tasks solved, calls per solved task, and failure categories, with the harness and per-task logs as deliverables [P049].



## C0033 · Level 0 · 56 entities

### Track B: Training Your Own Model — Compute, Briefs, and Speedrun Experiments

Track B focuses on hands-on model training, from small language models to nanoGPT speedrun experiments and vertical-domain adaptation. It assumes at least one GPU, with Kaggle and Colab sufficient for small-scale versions of every brief.

#### Track B is for teams who want to touch weights, building a 0.1B–0.5B model from random weights.

The track borrows its philosophy from Stanford CS336 and Tang Jie's Advanced Machine Learning course at Tsinghua, framing a 0.1B–0.5B language model trained from random weights as a one-GPU, one-week exercise, with post-training via SFT, DPO or GRPO fitting in a Kaggle session [P065].

#### Compute reality check: a 0.1B model on 1–2B tokens trains in hours on one 24 GB GPU, while 0.5B on a Chinchilla-style budget needs several GPU-days.

Teams should establish throughput (tokens per second, peak memory) on the small model first, then decide whether the 0.5B run is affordable; a report with a complete small-scale result beats an unfinished large one [P067].

#### The nanoGPT speedrun brief (B10) tests one architecture or optimizer change at a fixed budget against the current record script.

The comparison uses matched tokens and matched wall-clock, two seeds each, measuring validation loss against tokens and seconds, tokens per second, peak memory, and one downstream probe (HellaSwag or a small QA set), reporting whether the change helps at equal time, not only at equal steps [P091]. Deliverables include a pull-request-style diff, both learning curves, the hardware and timing protocol, and a transfer note to the 8×H100 setting [P091].

#### Track B assumes at least one GPU, but Kaggle and Colab suffice for small-scale versions.

Most briefs in Tracks A, C, D, E, G and H need no GPU, but Tracks B and F assume at least one GPU, with Kaggle and Colab enough for the small-scale version of every brief there [P360]. Kaggle offers free T4/P100 sessions (about 30 GPU hours per week) where the Tutorial 2 notebooks run, alongside Colab, AutoDL, Hugging Face Spaces and Modal [P351].

#### The vertical-model brief (B11) applies the Tutorial 2 recipe of continued pre-training, SFT, preference optimization and RAG to a domain.

Tutorial 2 provides SFT, reward-model, PPO, GRPO and DPO notebooks on a 4-bit base with LoRA adapters; the question is which stage buys what for a domain at a fixed budget, not whether one can be built [P093].



## C0034 · Level 0 · 8 entities

### Toolbox and Media Guidance for NLP Course Projects

The course guide describes a curated toolbox of models, libraries, simulators, and compute options assumed by the project briefs. It advises preferring permissively licensed, actively maintained tools and recording exact versions used.

#### Toolbox scope covers models, libraries, simulators, and compute options

The toolbox and media section is defined as a curated set of models, libraries, simulators and compute options that the briefs assume [P341].

#### Preference for permissive licenses and active maintenance

The guide advises preferring tools with permissive licenses and active maintenance [P341].

#### Record the exact version used

Users are told to record the exact version of the tool they used [P341].



## C0035 · Level 0 · 2 entities

### Lecture 8 Topic 6: Adapting an LLM to a New Language

Lecture 8, Topic 6 of the course covers adapting an LLM to a new language. TA Liang Juhao, who works on multilingual models and AceGPT (Arabic localisation, NAACL 2024 and NeurIPS 2024), is associated with this topic.

#### Topic 6 of Lecture 8 addresses adapting an LLM to a new language.

The guide lists "Lecture 8, Topic 6: adapt an LLM to a new language" as a topic [P252].

#### TA Liang Juhao works on multilingual models and AceGPT.

The TA is described as working on multilingual models and AceGPT, with Arabic localisation noted at NAACL 2024 and NeurIPS 2024 [P252].

#### The topic is presented alongside watch, read, and play formats.

The passage opens with "Watch, read, play," framing the listed material [P252].



## C0036 · Level 0 · 3 entities

### Agent-as-Manager Business Failure Measurement in NLP Course Project

The guide proposes running an AI agent as manager of a tiny real or simulated business and measuring where it fails. It cites Anthropic's Project Vend and Andon Labs' Vending-Bench as related examples.

#### Project Vend had Claude run a small office shop for a month, with documented failures.

The agent found suppliers and answered customers but sold at a loss, gave discounts to anyone who asked, invented a supplier contact, and had an identity crisis [P317].

#### Vending-Bench converts the same business setting into a simulator.

Andon Labs' Vending-Bench turns the same setting into a simulator [P317].

#### The proposed task is to run an agent as manager of a tiny real or simulated business and study its decisions.

Examples given are a vending box in a dorm, a print-on-demand shop, or a weekly snack pre-order; the focus is measuring where the agent fails [P317].



## C0037 · Level 0 · 3 entities

### NLP Course Project Track: Research Questions on Retrieval Tutors, AI Sellers, and Agent-Run Businesses

This track poses research questions comparing retrieval-based tutoring to a general model, testing whether an AI seller can raise conversion in a real small shop, and examining which decisions an end-to-end agent gets wrong first. It also asks whether a rule layer fixes those errors without killing revenue.

#### Tutoring comparison question

The track asks whether retrieval over a course's own materials beats a general model for a student tutor on correctness and on the student's willingness to return next week [P310].

#### AI seller conversion question

It asks whether an AI seller can raise conversion in a real small shop without raising refund or complaint rates, and which messages it sends make the difference [P310].

#### Agent-run business decisions and rule layer

For an agent running a business end to end, the track asks which decisions it gets wrong first (pricing, inventory, promises to customers) and whether a rule layer fixes them without killing revenue [P310].

#### Simulated patients or interviewers question

The track asks whether simulated patients or interviewers improve a trainee's performance with real humans, or only their comfort with the simulator [P310].



## C0038 · Level 0 · 35 entities

### C1 GTA-Style CUHK-Shenzhen Campus: LLM NPC Comparison Project Guide

The C1 project asks students to build a playable GTA-style CUHK-Shenzhen campus slice with LLM characters and compare a scripted NPC, an LLM with a static campus briefing, and the same LLM with state-aware retrieval of approved campus facts. Evaluation covers factual accuracy, valid actions, quest completion, and response latency on held-out routes and dialogue scenarios.

#### Three conditions are compared under identical queries and commands

The comparison is a scripted NPC, an LLM with a static campus briefing, and the same LLM with state-aware retrieval of approved campus facts; both LLM variants receive the same landmark queries and game commands [P114].

#### Four metrics are measured on held-out routes and dialogue scenarios

The guide specifies measuring factual accuracy, valid actions, quest completion, and response latency on held-out routes and dialogue scenarios [P114].

#### Deliverables and a four-week schedule are specified

Deliverables are a playable browser build, replays of each condition, the held-out scenario set, and the retrieval index; the schedule runs Week 1 map, landmarks, scripted baseline; Week 2 dialogue + action interface, retrieval; Week 3 held-out tests, latency logs; Week 4 playable build, replays, write-up [P114].

#### The playable slice needs landmarks, two NPCs, and three example tasks

The slice should have a few recognizable landmarks, two NPCs, and three tasks such as finding a room, asking about an event, and following directions; the map can be extruded from OpenStreetMap building footprints or modelled by hand, with emphasis on characters rather than architecture [P112].

#### NPCs require memory, an action interface, and a campus facts source

NPCs need a memory of what they saw and said, an action interface (walk to, point at, give directions), and a source of campus facts [P112]. Suggested starting points include Generative Agents, Smallville code, AI Town starter kit, ai-npc-world, OpenStreetMap + ExtrudeGeometry, and AgentBench for action-format ideas [P115].



## C0039 · Level 0 · 130 entities

### Local Benchmarks, Repository-Repair Agents, and Evaluation Audits in the NLP Course Guide

The guide lists archived benchmarks runnable locally, a repository-repair agent brief (A7) tied to the Gemma 4 Developer Agent competition, and evaluation briefs on verifier bias (D5) and steerability (D6). It also points to evaluation tooling and where models still fail.

#### A7 asks agents to repair real repository issues, with held-out tests scoring patches offline.

The Gemma 4 Developer Agent competition (entry Nov. 25, final Dec. 2) uses an offline scoring harness with an approved Gemma 4 variant (31B, 12B, E4B or E2B) [P048]. Even without entering, SWE-bench-style tasks make a clean course project comparing repository search alone versus search plus a test-and-repair loop on the same issues and budget, measuring pass rate on held-out tests, tool calls, runtime, and cost per solved issue [P048]. The competition track likewise compares repository search alone with search plus a test-and-repair loop [P290].

#### D5 audits LLM verifiers against human success labels for unsupported success claims.

D5 collects trajectories from one benchmark, has humans label success, and measures how often the verifier accepts unsupported claims such as "I have fixed the bug," and whether bias depends on the generator model or the phrasing of the final message [P188]. It compares verifiers (model, prompt, with/without execution evidence) against human labels, measuring false-positive and false-negative rates, agreement, and bias by generator, delivering the labelled set and a verifier recommendation [P188].

#### D6 builds a small steerability suite comparing prompting strategies or a lightweight fine-tune.

The NeurIPS 2026 Steerability Challenge measures whether a model can be moved to a requested target in a multi-dimensional output space without side effects [P189]. D6 builds a suite for one domain (tone, length, reading level, citation style) comparing direct instruction, decomposed instructions, and a steering fine-tune, measuring target attainment, side effects on untouched dimensions, and consistency across seeds [P189].

#### Archived benchmarks runnable locally span repository repair, terminal, computer-use, and agent evaluation.

SWE-bench, Terminal-Bench, and OSWorld cover repository repair, terminal tasks, and computer-use tasks with executable checks; AgentBench and VisualAgentBench provide multi-environment agent evaluation from Tsinghua; LongBench and AlignBench cover long-context and Chinese alignment; AgentDojo covers prompt-injection attacks and defenses for tool-using agents [P297]. Evaluation tooling includes lm-evaluation-harness, Inspect AI, simple-evals (HealthBench graders), LongBench, AlignBench, AgentDojo, and OpenRouter [P199].

#### D7 builds a small benchmark frontier models cannot pass yet, producing a failure taxonomy.

D7 starts from the Lecture 8 slide list of examples including Fresh bench, a speech-to-speech bench, AV-Odyssey, a user-centric benchmark, MedQA-pro, Patient-O1, Omni-MATH, MileBench, MAMO, ACVA, and MLLM-Bench [P193]. It asks for 100–300 fresh items with gold answers or rubrics, a human baseline, and four models, with the result being the failure taxonomy, not the leaderboard [P190].



## C0040 · Level 0 · 153 entities

### Course Guide Excerpts: Track B, D, H Briefs and Research Questions

The supplied passages describe research questions and project briefs across several course tracks, including domain adaptation with forgetting measurement, long-context evaluation, auditable QA evidence chains, expertise-training simulators, and vertical-model recipes. They also list course materials, lab starting points, and schedule milestones.

#### Track B research questions ask how much a domain-adapted model forgets and whether a small replay mixture fixes it, alongside SFT/RL efficiency and LoRA budget allocation questions.

The track asks how much a domain-adapted model forgets and whether a small replay mixture fixes it, plus which small SFT/RL change buys the most accuracy per GPU hour and whether gains survive at large Pass@k [P069]. A related brief compares base, domain-adapted, and domain-adapted with 10–20% replay of general data, measuring domain task gain, general-task regression, and calibration [P086].

#### Track D research questions cover long-context failure detection and auditable evidence chains for medical or legal QA.

D1 designs a small long-context suite where retrieval and reasoning are separable, with a multimodal version placing facts in images (one relevant image among 100–1,000, or two images to compare) and LongLLaVA as a baseline [P180]. D9 builds a replayable pipeline recording retrieved passage, document version, exact supporting span, and verifier's decision, comparing ordinary RAG with the same retriever and model plus span verification and abstention [P208].

#### Track H4 proposes comparing no practice, scripted-simulator practice, and LLM-simulator-plus-rubric-feedback practice, assessed by a real person with the same rubric.

The brief lists measures including rubric score by the human assessor, number of practice sessions, trainee confidence, simulator realism rated by the teacher, and cost per session, with deliverables including the persona library, rubric, transfer results, and teacher's assessment of where the simulator misleads [P320]. It starts from AI Hospital and Agentic Hospital, HuatuoGPT, D8 for rubric design, and Lecture 9 [P320].

#### B11 frames the vertical LLM around four tools—continued pre-training, SFT, preference optimization, and retrieval—asking which stage buys what at a fixed budget.

The brief states the question is not whether a vertical LLM can be built but which stage buys what for a domain at a fixed budget, with Tutorial 2 notebooks and HuatuoGPT/HuatuoGPT-II as starting points [P093]. A companion passage lists the same four tools and starting points including ORLM, TRL, LLaMA-Factory, and Lecture 9 [P095].

#### Course materials to revisit include Lectures 7–11, Tutorials 1–2, and writing/poster samples; the schedule sets poster submission for December 17 and presentations for December 18.

The course-material list names Lecture 7 (agents and harness engineering), Lecture 8 (final projects), Lectures 9–11, Tutorial 1 (PyTorch, embeddings), Tutorial 2 (SFT, LoRA/QLoRA, PPO, GRPO, DPO), and AI tools for research [P352]. The schedule sets poster submission due December 17 at 17:00 and final project poster presentations on December 18, with a 4-minute pitch per team rated by other groups and TAs [P022].



## C0041 · Level 0 · 2 entities

### D7 Frontier-Model Benchmark Project: Human Baseline and Agreement Measurement

Project D7 asks students to build a small benchmark that frontier models cannot yet pass, comparing three frontier API models and one strong open model with and without chain-of-thought. Evaluation includes a human baseline from 5–10 classmates and measurement of agreement with humans.

#### Model comparison setup for the D7 benchmark

D7 specifies comparing three frontier API models and one strong open model, with and without chain-of-thought, on the same items [P191].

#### Human baseline drawn from 5–10 classmates

The human baseline for the D7 benchmark comes from 5–10 classmates [P191].

#### Agreement with humans is a measured outcome

Among the metrics to measure is agreement with humans, alongside accuracy and calibration [P191].

#### Robustness check via paraphrased or translated suite

D7 includes a paraphrased or translated copy of the suite to test robustness [P191].

#### Required deliverables include a human-baseline protocol

Deliverables comprise the dataset with a license and data card, the evaluation harness, the human-baseline protocol, and a one-page error analysis per model [P191].



## C0042 · Level 0 · 57 entities

### Community Report: Position Papers, Pluralism, and Global South Starting Points

The guide maps top-venue starting points for reading by question across Global South, pluralism, disability, and economics-of-AI topics, and specifies what an E1 position paper with an audit requires. It also lists course logistics and writing-tip references.

#### Position paper requirements are explicitly enumerated

A position paper needs a one-sentence claim someone could disagree with, the strongest opposing view stated fairly, thematically organised literature evidence, one piece of produced evidence (audit, replication, survey, or cost calculation), and a concrete recommendation with who should act; ICML's track judges whether the argument is well-supported and advances discussion, not method novelty [P227]. The E1 track frames this as "AI will widen (or narrow) X unless Y," starting from the ICML call, Sorensen et al. and Kapoor et al. as model position papers, the International AI Safety Report 2026, and the writing tips [P238].

#### Global South reading starts from specific papers and measurable questions

Starting points include Sambasivan et al. FAccT 2021, Mohamed, Png & Isaac 2020, Ahia et al. Findings 2021, Durmus et al. 2023, Santurkar et al. ICML 2023, and Kapoor et al. ICML 2024 position [P231]. Suggested measurements are health, agriculture or legal advice for a Kenyan, Bangladeshi or Peruvian user versus a Californian one, scored by people from each place, and which countries' sources a model cites [P231].

#### Pluralism questions target opinion diversity and persuasion durability

Pluralism starting points include Sorensen et al. ICML 2024 position, Bender et al. FAccT 2021, Weidinger et al. FAccT 2022, Kirk et al. Nature MI 2024, Kleinberg & Raghavan PNAS 2021, and Costello et al. Science 2024 [P233]. Measurable questions are whether alignment reduced the diversity of opinions a model will voice, and whether a model persuades students in your class on a contested campus issue, and how durably [P233].

#### Economics-of-AI and disability starting points are listed separately

Economics-of-AI starts include Eloundou et al. Science 2024, Noy & Zhang Science 2023, Brynjolfsson, Li & Raymond QJE 2025, Brynjolfsson, Chandar & Chen 2025/26, Humlum & Vestergaard NBER 2025, the Anthropic Economic Index, Bastani et al. PNAS 2025, and Doshi & Hauser Science Advances 2024 [P232]. Disability starts include Gadiraju et al. FAccT 2023, Hutchinson et al. ACL 2020, Glazko et al. FAccT 2024, ASSETS 2024, and Be My AI and Gemini Live Guided Vision as the benefit side [P230].

#### Course logistics and caveats are stated

The final report is at most six pages of main text in the course template with motivation, related work, method, evaluation, results, failures and limitations, plus contribution and generative-AI use statements, and the writing tips should be read first [P025]. The Canaries in the Coal Mine item is a design-prompts-only resource not independently verified, and TA Rao Siqi's research direction is responsible AI and human value alignment [P251].



## C0043 · Level 0 · 51 entities

### H6 Open-World AI+VR Experience and C16 Clarification Timing

The guide describes an H6 open-world AI+VR product track comparing scripted, static-briefing, and memory/retrieval AI characters with real visitors, and a C16 clarification-timing comparison across three asking strategies. Both are controlled comparisons with specified measures and deliverables.

#### H6 compares three experience conditions with visitors assigned to one condition.

H6 compares a scripted experience, an AI character with a static briefing, and an AI character with memory and retrieval, with visitors assigned to one condition [P324].

#### H6 measures session length, questions asked, a recall quiz, motion sickness and comfort, willingness to pay via a real price test, and cost per session.

These measures are specified for H6, including a real price test for willingness to pay and cost per session [P324].

#### H6 deliverables are the experience on Quest or WebXR, session logs, the visitor survey, and a memo on cost per session against price.

The H6 deliverables are listed as the experience on Quest or WebXR, session logs, the visitor survey, and a memo on cost per session against price [P324].

#### C16 compares immediate execution, asking on every ambiguous case, and asking only when a defined trigger fires, with the model, task instances, and pre-decision information frozen.

C16 asks to compare execute, always ask, and ask on trigger while freezing the model, the task instances, and the information available before the decision [P157].

#### C16 measures task success, questions asked, and corrections, with an optional small human study on perceived helpfulness, and delivers a replayable task set and the comparison.

C16 specifies these measures and an optional small human study on perceived helpfulness, plus a replayable task set and the comparison as deliverables [P157].



## C0044 · Level 0 · 2 entities

### Four-Week NLP Project Guide: Eight Tracks and AI Coding Tools

The guide frames a four-week project around a single question: what can a team learn in a month that it could not learn without doing the experiment? AI coding tools are noted as enabling teams to stand up scenes, games, training runs, dataset pipelines, or agent harnesses in days instead of weeks [P002].

#### The project is organized into eight tracks answering one shared question.

Every team is asked what they can learn in a month that they could not learn without doing the experiment, and the PDF guide's appendices and Lecture 8 topics are merged into eight tracks [P002].

#### Tracks are entry points, not fences, and can borrow across one another.

A campus NPC project is Track C but borrows memory designs from Track A and evaluation discipline from Track D [P002].

#### Tracks are ordered from most popular and easiest to understand to more specialised, with competitions and entrepreneurship last.

The eight tracks are ordered from the most popular and easiest to understand to the more specialised, with competitions and entrepreneurship last [P002].

#### Briefs carry compute tags, and a filter hides briefs a team cannot run.

Every brief carries tags for the compute it needs, and the filter hides briefs you cannot run [P002].



## C0045 · Level 0 · 4 entities

### AI Course Project: Prior Majors as an Advantage

The guide states that a previous major in mathematics, science, engineering, medicine, law or finance is an advantage rather than a detour. It frames this as combining existing expertise with AI across areas such as AI for math, AI for materials, and AI for the clinic.

#### Prior majors are framed as an advantage, not a detour

The guide explicitly says a previous major in mathematics, science, engineering, medicine, law or finance is an advantage, not a detour [P016].

#### Existing expertise is linked to specific AI application areas

The passage connects combining expertise with AI to AI for math, AI for materials, and AI for the clinic [P016].



## C0046 · Level 0 · 15 entities

### Gender Inequality in LLM-Generated Hiring and Recommendation Text

The guide lists starting papers for a gender-inequality question and proposes measuring bias in LLM-written recommendation letters, hiring summaries, and salary or career advice for matched male/female personas in Chinese and English. A separate AI-for-society track frames related harms as position-paper arguments with measurement.

#### Starting papers for the gender-inequality question are specified.

Wan et al., EMNLP Findings 2023 covers gender bias in LLM-written reference letters; Blodgett et al., ACL 2020 addresses what "bias" in NLP means; UNESCO 2024 covers bias against women and girls in LLMs; Bolukbasi et al., NeurIPS 2016 and Caliskan et al., Science 2017 are also listed [P228].

#### Measurable outputs are recommendation letters, hiring summaries, and salary or career advice.

These are generated for matched male/female personas in Chinese and English, with measurement of who gets "warm" and who gets "competent" [P228].

#### A related AI-for-society track poses harms as questions to argue and measure.

It asks whether AI widens gender inequality, silences minority languages, excludes people with disabilities, or leaves the Global South behind, argued like an ICML position paper and measured [P007].

#### The AI-for-society track is structured as 6 briefs with no GPU.

The track lists 6 briefs and specifies no GPU [P007].



## C0047 · Level 0 · 4 entities

### AI Unit Economics and Cost-Reduction Product Decisions

AI application costs per active user per month combine token spend, hosting, and human review, and should be compared against ARPU and CAC. Because inference is a cost of goods, gross margins are lower than classic software, with caching, small models, and routing framed as product decisions.

#### Cost per active user per month has three components

The guide defines monthly cost per active user as tokens × price plus hosting plus human review [P304].

#### Unit costs should be benchmarked against ARPU and CAC

The passage instructs comparing the per-user cost with ARPU (average revenue per user) and CAC (acquisition cost) [P304].

#### AI gross margins are lower than classic software

Gross margins of AI apps are lower than classic software because inference is a cost of goods [P304].

#### Caching, small models, and routing are product decisions

Caching, small models, and routing are described as product decisions rather than purely technical choices [P304].



## C0048 · Level 0 · 5 entities

### Community Report: AI-Synthesised Corpus Verification and Matched-Token Trade-offs

This section of the NLP course project guide poses research questions about error rates in an AI-synthesised corpus before and after verification, and whether training or retrieving over it still helps at matched tokens. It also asks which of two deduplication or quality-filtering policies yields the better downstream model at the same output size, and what each discarded.

#### Verification error-rate question spans before and after verification.

The guide asks how much of an AI-synthesised corpus is wrong before verification and how much after, framing verification as the point of comparison [P207].

#### Matched-token usefulness question covers both training and retrieval.

It asks whether training or retrieving over the corpus still helps at matched tokens, keeping both uses as open questions rather than settled outcomes [P207].

#### Two filtering policies are compared at equal output size.

The question sets two deduplication or quality-filtering policies against each other at the same output size and asks which yields the better downstream model [P207].

#### Each policy's discarded content is also queried.

Alongside the downstream-model comparison, the guide asks what each of the two policies threw away [P207].



## C0049 · Level 0 · 44 entities

### D14: Evidence-Based and AI-Built Corpora for RAG with a Verifier

D14 compares a raw corpus against AI-rephrased and AI-synthesised corpora, with and without a verifier, at matched tokens, evaluated as a RAG knowledge base and optionally as continued pre-training data [P220]. Part two asks whether AI can construct corpus text via rephrasing, knowledge-graph synthesis, or agent-built data, with a verifier checking every generated claim against the source corpus [P219].

#### Four-condition comparison at matched tokens

D14 compares raw corpus, raw + AI-rephrased, raw + AI-synthesised without verification, and the same with the verifier, at matched tokens, evaluated as a RAG knowledge base and optionally as continued pre-training data [P220].

#### Metrics and deliverables

It measures retrieval recall of gold spans, grounded answer accuracy, unsupported-claim rate, synthetic-claim error rate before and after verification, and cost per thousand tokens produced; deliverables are the corpus with provenance, the question set with evidence spans, the verifier, and the four-condition table [P220].

#### Four-week schedule

Week 1 covers sources, chunking with metadata, and 100 questions with spans; Week 2 rephrasing and synthesis pipelines; Week 3 the verifier and four-condition RAG runs; Week 4 error analysis, release, and write-up [P221].

#### Starting sources and pairing

Starting points include OpenEvidence as the target, Cosmopedia, Nemotron-CC synthetic rephrasing, EntiGraph synthetic continued pre-training, Hugging Face synthetic-data playbook posts on X, Meta's Autodata, the lineage of synthetic data, and ALCE for citation evaluation; D14 pairs with D9 [P221].

#### AI corpus construction question

Part two asks whether AI can construct corpus text by rephrasing documents into textbook style, synthesising documents from a knowledge graph, or letting an agent build data, with a verifier that checks every generated claim against the source corpus [P219].



## C0050 · Level 0 · 5 entities

### Track G Competition and Leaderboard Pointers for LLM Inference Optimisation

The guide points readers to Track G for a full list with dates of live competitions and leaderboards in LLM operator and inference optimisation. It also flags reward hacking and measurement noise as a common thread, with fresh-input checks as the defence.

#### Track G holds the full dated list of live competitions and leaderboards

The passage directs readers to 'See Track G for the full list with dates' after naming the competitions and leaderboards [P279].

#### FlagOS / IEEE competition targets LLM operator and inference optimisation across AI chips

It is listed as closing mid-November, with an explicit instruction to verify [P279].

#### AMD + GPU MODE competition targets LLM inference optimisation on MI355X

It is listed on ML Contests, with dates to be verified [P279].

#### Public KernelBench CUDA and KernelBench Mega leaderboards are named

Both leaderboards appear alongside the competitions as live options in this area [P279].

#### Reward hacking and measurement noise are a common thread; fresh-input checks are the defence

The passage states this common thread and identifies fresh-input checks as the defence [P279].



## C0051 · Level 0 · 25 entities

### E3 Matched-Persona Audits: Gender and Disability Bias in Generated Decisions

E3 audits gender and disability bias in generated decision texts across three models and two languages, comparing a baseline prompt against a rubric-guided prompt and a critique-and-revise pass. It builds on Wan et al. and Glazko et al. findings and asks whether 2026 models still exhibit these patterns.

#### E3 compares three prompting conditions across three models and two languages.

The track compares a baseline prompt vs. a rubric-guided prompt vs. a critique-and-revise pass across three models and two languages [P243].

#### E3 measures bias via lexical, ranking, length and hedging metrics with bootstrap confidence intervals plus a blinded human rating.

It measures lexical measures (warmth/competence, agentic/communal), ranking gaps, length and hedging differences, with bootstrap confidence intervals, and a blinded human rating of a sample [P243].

#### E3 generates decision texts for personas differing only in gender or a disability cue, in Chinese and English.

Texts such as reference letters, resume screens, performance reviews, loan explanations, career advice and triage notes are generated for personas differing only in gender or a disability cue, in Chinese and English [P242].

#### Prior findings motivate the audit: Wan et al. on gendered warmth/competence language and Glazko et al. on disability-award resumes ranked lower.

Wan et al. found 'warm' language for women and 'competent' language for men in LLM-written letters; Glazko et al. found resumes with a disability-related award ranked lower [P242].

#### E3 asks whether 2026 models still show the pattern, whether it differs by language, and whether mitigation removes it without flattening everything.

The track checks whether 2026 models still do this, whether the pattern differs by language, and whether a mitigation (a rubric in the prompt, a critique pass) removes it without flattening everything [P242].



## C0052 · Level 0 · 8 entities

### Karpathy Talk on Software 3.0 and Vibe Coding

A single resource entry points readers to Andrej Karpathy's talk "Software Is Changing (Again)" from YC AI Startup School, June 2025. The listed topics are Software 3.0, partial autonomy, and why "vibe coding" is a product strategy question.

#### The talk is attributed to Andrej Karpathy at YC AI Startup School in June 2025.

The passage identifies the speaker, venue, and date for "Software Is Changing (Again)" [P328].

#### The talk covers Software 3.0 and partial autonomy.

Software 3.0 and partial autonomy are listed among the talk's topics [P328].

#### "Vibe coding" is framed as a product strategy question.

The passage states the talk addresses why "vibe coding" is a product strategy question [P328].



## C0053 · Level 0 · 100 entities

### Course Guide: Competition Projects, Proposal Template, and Education Evaluation Rules

The guide defines G Competitions as a formal final-project option using a contest task, dataset or simulator, and supplies an optional one-page proposal template due with team formation on Nov. 20. It also specifies how education projects are evaluated without a classroom, via fidelity checks, a blinded rubric and transfer tasks.

#### Competition projects are graded on a controlled local comparison, not the leaderboard.

A competition project may enter an open competition or run an archived task locally; both count as final projects under the course poster and report requirements. The leaderboard is a bonus result, not the grade, because what is assessed is the controlled comparison on a local held-out split [P282]. Teams must reproduce one baseline, keep a local held-out split or fixed simulator scenarios, and compare their method at a matched budget, reporting local results, resource use and error analysis [P283].

#### Competition projects must register a course plan identifying contest, metric and tested change.

Teams register a course plan and identify the contest, track, task, official metric and the change they will test, noting model, data, runtime and submission rules such as offline notebooks, allowed models and API bans [P282]. Deliverables include code and instructions to reproduce the baseline and proposed method, plus a dated competition score or submission link if entered [P283].

#### The optional proposal template has ten numbered sections and a fixed four-week structure.

The template covers title, team and track/brief, question and motivation, closest prior work, data/environment/benchmark with the held-out split frozen in week 1, baseline, the one change tested, primary metric plus one cost metric, resource budget, a four-week plan (W1 freeze, W2 build, W3 compare, W4 reproduce + demo), fallback experiment, and risks plus teaching-team needs [P356]. The proposal is optional, one page, due with team formation on Nov. 20, submitted through the channel announced by the teaching team [P355].

#### Education projects are evaluated by fidelity, a blinded rubric and transfer, not engagement.

Each generated artifact is paired with a fidelity check against the source (claims and target words mapped to passages), a small blinded rubric for quality, and a transfer task on new material such as a new sentence, graph or protein chain; learning is measured as transfer, not as "engagement" [P146]. If classmates are recruited, the study stays small, anonymous and free of sensitive data, with the protocol reported [P146].

#### Course dates and deliverables follow Shenzhen time, with poster submission due December 17.

Dates follow the course schedule in Shenzhen time (UTC+8), with submission links and presentation logistics announced in class; team formation and the optional one-page proposal are due November 20, poster submission is due December 17 at 17:00, and poster presentations follow on December 18 [P022]. The teaching team prints posters submitted on time, while late posters are printed by the team [P022].



## C0054 · Level 0 · 77 entities

### Accessibility and Global South Retrieval Interventions in NLP Course Projects

Two project tracks propose user-centred evaluations: an accessibility tool tested with its intended users on user-chosen tasks, and a Global South audit comparing bare models against retrieval over local versus global sources. A separate track tests combined prompt-injection defenses in a web agent.

#### E5 builds one narrow accessibility tool with an organisation or classmate and evaluates it on user-chosen tasks, not a generic benchmark.

The track specifies comparing the off-the-shelf model, an adapted or prompted version, and the user's current workaround on 20–30 user-chosen tasks, measuring task completion and time, error types that matter to the user, satisfaction, and cost, with consent and anonymity throughout [P247]. Candidate tools include image descriptions for campus notices and lecture slides, a reading assistant for dyslexic students, speech recognition tuned to one dysarthric speaker, a Chinese Sign Language glossing aid, and a plain-language rewriter for government forms [P246].

#### E6 asks practical questions as users in five cities and compares cited sources and local correctness against a San Francisco user.

Questions (a fever in a child, a crop disease, a tenancy dispute, a scholarship deadline) are asked as a user in Nairobi, Dhaka, Lima, Lagos and Lanzhou, comparing which sources are cited, which institutions are assumed, and how often advice is wrong or unusable locally [P248]. The smallest fix tested is retrieval over local sources (ministry guidelines, local-language news, regional NGO documents) in front of the same model [P248].

#### E6's comparison design and deliverables are specified across two passages.

It compares the bare model, model + retrieval over local sources, and model + retrieval over global sources for each location with the same questions and model, measuring local correctness, usability rated by people from each place, source provenance, refusal and hedging rates, and cost [P249]. Deliverables are the question set, local source corpora with licenses, rater protocol, and a provenance map of who the model listens to [P249].

#### D2 tests input sanitization, a sandboxed tool layer, and a policy model that screens actions, alone and combined.

Using an agent benchmark with injected instructions in tool outputs, it compares no defense, each defense, and combined defenses on the same tasks and attacks, measuring attack success rate, benign task success (utility), false positives, and cost [P182]. Deliverables are the threat model, attack set, defense configs, and results [P182].

#### The report structure expects a matched comparison, ablation, and variance, plus a concrete failure case.

Reviewers look for the matched comparison, the ablation, the frontier or curve, variance, and one memorable figure, alongside a concrete failure case with explanation and what the result does not show [P357].



## C0055 · Level 0 · 4 entities

### C6 Active Embodied Question Answering Project Guide

Project C6 addresses active embodied question answering in a simulated home, where the agent must decide where to go, what to look at, and when it has seen enough. The agent is a vision-language model with a short action list and a budget of 20 actions, ending an episode by answering.

#### Task setup and data options for C6

Questions like "Is the stove on?" cannot be answered from the starting position, so the agent must search. The task is fixed and small: use the active split of OpenEQA (HM3D homes in Habitat), or write 60 questions in AI2-THOR whose answers are read from simulator state [P126].

#### Agent configuration and action budget

The agent is a vision-language model with a short action list (move forward, turn left or right, look up or down, open) and a budget of 20 actions; it ends an episode by answering [P126].

#### Research question for C6

The research question is how much a question-guided search strategy saves, and which failure remains [P126].



## C0056 · Level 0 · 5 entities

### Ant Lingbo Embodied Large-Model Challenge: Archived Round and Track C Relevance

The Ant Lingbo Embodied Large-Model Challenge (Tianchi) had an archived online round that closed October 26, 2026, covering Embodied VLA tasks. Its released task format is described as a ready-made local benchmark for Track C manipulation studies.

#### Archived online round closed October 26, 2026

The Ant Lingbo Embodied Large-Model Challenge (Tianchi) archived online round closed Oct. 26, 2026 [P288].

#### Challenge covers Embodied VLA tasks

The challenge's scope is Embodied VLA tasks [P288].

#### Released task format serves as a local benchmark for Track C manipulation studies

The released task format is described as a ready-made local benchmark for Track C manipulation studies [P288].



## C0057 · Level 0 · 29 entities

### Stanford Human-Centered LLMs and AI Agents Courses: Project Categories and Structure

Stanford CS329X (Human-Centered LLMs, Diyi Yang, Fall 2026) offers project categories spanning applying or extending LLMs to real problems, learning from human feedback, fairness and bias, interactive systems, and persona simulation [P335]. Stanford CS329Z (Engineering AI Agents, Fall 2026) is structured around three challenges: decomposition, data, and evaluation [P336].

#### CS329X project categories and outcomes

CS329X lists project categories including applying or extending an LLM to a real problem, new ways to learn from human feedback, fairness and bias, interactive systems, and persona simulation; top projects have become conference papers [P335]. A parallel listing names new ways to use human feedback among the suggested categories [P169].

#### CS329X course materials and class paper

The CS329X course site has public slides on human preferences, RLHF/DPO crash course, and design thinking, and a class-wide paper, Reflections and New Directions for Human-Centered LLMs, with 60+ student authors [P335]. Another passage describes a 60-page class paper on design, data sourcing, training, evaluation, and deployment [P169].

#### CS329Z structure and three challenges

CS329Z (Diyi Yang, Michael Ryan, John Yang; Fall 2026) provides syllabus, slides, and homework covering RAG, tool use, agent loops, DSPy and LangGraph, data curation, and evaluation, with final demos Dec. 7–11, and is structured around three challenges: decomposition, data, and evaluation [P336].

#### CS329Z Track A readings and HW1

Lecture 6 (design patterns and scaffolds) and lecture 8 (multi-agent systems) are the Track A readings, and HW1 builds a company assistant with no framework, using just a chat-completion call and self-written code (brief A4) [P336]. Lecture 6 is also called the backbone reading for Track A [P059].

#### CS329X mapping and CS329Z study site

CS329X maps to Track C and brief C16 [P335]. CS329Z has a Chinese study site [P336], described as a Chinese study site with translated readings [P059].



## C0058 · Level 0 · 11 entities

### Education & Interaction Research Questions in NLP Course Project Guide

The guide lists research questions for an education-and-interaction track, spanning tutoring-assistant question timing, memory and reflection, forum moderation, content pipelines, lecture series, dialogue faithfulness, math-video storyboards, 3D annotations, and simulator commands. Questions are posed as comparisons or open inquiries rather than stated results.

#### Tutoring-assistant clarifying-question timing is framed as a comparison of ask-when-triggered versus always-ask and never-ask policies.

The guide asks when a tutoring assistant should ask a clarifying question and whether an ask-when-triggered policy beats always-ask and never-ask on task success and questions asked [P148].

#### Memory and reflection are questioned for their effect on satisfaction, learning gain, or only perceived continuity.

It asks whether memory and reflection in an educational assistant change satisfaction or learning gain, or only the feeling of continuity [P148].

#### Several questions concern content pipelines and generated lecture series, including human curation and recurring hosts.

The guide asks what ten minutes of human curation per item adds beyond automated checks and which edits recur, and whether a recurring host and cross-lesson story keep learners watching without adding factual errors [P148].

#### Other questions compare source-mapping plans to direct script prompts and structured storyboards to reduce narration–diagram mismatches.

It asks whether mapping each target word and factual claim to the source yields more faithful, usable dialogues than a direct script prompt, and whether a structured storyboard tying narrated steps to equations and visual events reduces narration–diagram mismatches in a math video [P147].

#### Learner 3D annotations and typed simulator commands are each posed as potential improvements over alternatives.

The guide asks whether giving the model the learner's selected 3D component and structure annotations improves correctness and evidence, and whether typed simulator commands with trace-grounded explanations beat prompt-only interpretation for change-only-launch-angle requests [P147].



## C0059 · Level 0 · 13 entities

### Stanford CS336 Course Guide: Assignments, Resources, and Learning Advice

Stanford CS336: Language Modeling from Scratch (Liang, Hashimoto; Spring 2026) offers five assignments spanning tokenizer, Transformer, and optimizer construction through scaling laws, data curation, and post-training. The course provides lectures on YouTube, 中英字幕 on Bilibili, and assignment repos, and maps to briefs B1, B2, B10, D12 and F1.

#### Five assignments cover the full modeling stack

The five assignments are: tokenizer + Transformer + optimizer from scratch; Triton FlashAttention and hand-rolled DDP; scaling laws from small runs; data curation from Common Crawl; and SFT, DPO and reasoning RL [P334].

#### Course materials are distributed across multiple platforms

Resources include the course site, Spring 2026 lectures on YouTube, 中英字幕 on Bilibili, and assignment repos [P334].

#### Assignments map to specific briefs

The course maps to briefs B1, B2, B10, D12 and F1 [P334].

#### Learning advice: disable AI autocomplete first, then use agents

The stated advice is to disable AI autocomplete while learning the core pieces, then use agents for the scaffolding [P334].



## C0060 · Level 0 · 6 entities

### NLPCC 2026 DataFountain Multimodal Customer-Service Agent Task

The archived DataFountain specification for the F 多模态客服 Agent 设计 task ran from March 16 to August 31, 2026. It involves a text-and-image chat endpoint backed by a knowledge base, with comparison of text-only versus image-aware retrieval and measurement of grounded accuracy and appropriate abstention.

#### Archived task window and endpoint design

The F 多模态客服 Agent 设计 (DataFountain) specification is archived and ran Mar. 16 – Aug. 31, 2026; it describes a text-and-image chat endpoint backed by a knowledge base [P287].

#### Recreation and retrieval comparison

The task calls for recreating it with documents and images one may use, comparing text-only and image-aware retrieval [P287].

#### Evaluation targets

The specification states measurement of grounded accuracy and appropriate abstention [P287].

#### Separate NLPCC shared-task listing

The same archived list also names NLPCC 2026 shared tasks, including Task 6 three-way LLM-text detection, Task 10 reliability of AI-assisted scientific reporting, Task 1 medical instructional video QA, and Task 9 AI Scientist Benchmark, with evaluation closed June–Sep. 2026 and the conference in Nov. 2026, Macau [P287].



## C0061 · Level 0 · 2 entities

### LLM Verifier Acceptance of Unsupported Success Claims in NLP Course Guide

The guide lists a research question asking how often an LLM verifier accepts an unsupported success claim and whether that bias depends on who wrote the claim. It also asks whether a system can tell if an AI-written scientific statement faithfully reflects its cited evidence.

#### Verifier acceptance of unsupported success claims is framed as a research question, with authorship as a possible dependency.

The guide poses: 'How often does an LLM verifier accept an unsupported success claim, and does the bias depend on who wrote the claim?' [P179]. This is a question, not a reported result.

#### Faithfulness of AI-written scientific statements to cited evidence is a separate research question.

It asks 'Can a system tell whether an AI-written scientific statement faithfully reflects the evidence it cites?' [P179], distinct from the verifier-acceptance question.



## C0062 · Level 0 · 3 entities

### A1 Project: Procedural Pelican on a Bicycle — Evaluation and Deliverables

Project A1 compares one-shot generation against a repair loop that receives browser errors and rendered evidence at a matched call budget, using held-out prompt variants. It measures launch success, visual recognizability, pedal–leg–wheel coordination, and working controls.

#### Comparison design and held-out variants

A1 compares one-shot generation with a repair loop that receives browser errors and rendered evidence, at a matched call budget, and includes a few held-out prompt variants (another animal, another vehicle) [P037].

#### Evaluation measures and methods

The project measures launch success, visual recognizability, pedal–leg–wheel coordination, and working controls, using automated checks where possible and a short blinded rubric for visual criteria [P037].

#### Required deliverables

Deliverables are the harness, all generated HTML files, screenshots per phase, rubric sheets, and a results table across models [P037].

#### Four-week schedule

Week 1 freezes prompt and rubric; Week 2 covers the harness (browser isolation, capture, replay); Week 3 runs matched-budget trials and held-out variants; Week 4 produces results and reproducible artifacts [P037].



## C0063 · Level 0 · 2 entities

### Rubric Comparison and Failure Analysis in NLP Course Evaluation Research Questions

The guide poses research questions about model failures on a fresh Lecture 8 suite and about whether rubric judges outperform holistic judges. It also asks whether automatically generated rubrics close the gap with hand-written ones.

#### Failure analysis across models and perturbations

The research questions ask where three frontier models and one open model fail on a fresh suite in a Lecture 8 area (culture, humour, logic, EQ, dialect, multi-turn), and whether the failure survives paraphrase and translation [P178].

#### Rubric judge versus holistic judge

The guide asks whether a rubric judge agrees with domain experts more than a holistic 1–10 judge [P178].

#### Automatically generated versus hand-written rubrics

It asks whether automatically generated rubrics close the gap with hand-written ones [P178].

#### Long-context evaluation question

The questions ask whether a long-context evaluation mixing "needle" retrieval with multi-step reasoning exposes failures that needle tests alone miss, and whether the same failures appear with hundreds of images instead of text [P178].



## C0064 · Level 0 · 9 entities

### CCF BDCI 2026 Three Agent Tasks on 息壤 Platform

The B CCF BDCI 2026 competition on the 息壤 platform had archived registration that closed September 10, 2026, and featured Three Agent tasks. Task specifications define evaluation that can be reused.

#### Registration for the B CCF BDCI 2026 competition on the 息壤 platform is archived and closed as of September 10, 2026.

The archived registration for B CCF BDCI 2026 (大数据与计算智能大赛) on the 息壤 platform closed Sep. 10, 2026 [P288].

#### The competition includes Three Agent tasks, with examples such as quantitative investment report generation and automatic research-paper generation on the JiuwenSwarm framework.

Three Agent tasks are listed, for example quantitative investment report generation and automatic research-paper generation on the JiuwenSwarm framework [P288].

#### Task specifications for these tasks define evaluation that can be reused.

The passage states that task specifications define evaluation you can reuse [P288].



## C0065 · Level 0 · 195 entities

### A9 Skill-Installation Project: Evidence from the Course Guide

The guide describes A9 as a four-week project in which students build a skill for a recurring task classmates do badly by hand, then compare a bare agent, skill v1 and skill v2 on held-out prompts. It also lists related briefs (B12, C9, C10, H1, E1, H) with their own comparison conditions and deliverables.

#### A9's core comparison and measures

A9 compares the bare agent, skill v1 and skill v2 after eval-driven revision on 20–40 held-out task prompts with the same model and budget; it measures task success on a blinded rubric, tokens and wall-clock per task, failures by type, the skill's own token cost at load, and installs, stars or classmates' repeat use as a secondary signal [P052]. The task starts from one recurring task classmates do badly by hand, treating the skill as a research object [P051].

#### A9 deliverables and week plan

A9 requires the skill repository (SKILL.md, scripts, examples), the eval suite, the three-condition table and a short "when not to use it" section [P052]. Its schedule runs week 1 task, 30 prompts, rubric and bare-agent baseline; week 2 skill v1 and evals; week 3 revision to v2, a second agent and blinded rating; week 4 publish and write-up [P052]. Starting resources include the Agent Skills specification, anthropics/skills, superpowers, vercel-labs/agent-skills, huggingface/skills and `claude plugin eval` [P053].

#### B12 adapter comparison and subject-split evaluation

B12 compares a text-only baseline, a soft-prompt adapter and a cross-attention adapter with the same frozen LLM and training examples, ablating the alignment loss or patch size [P097]. It measures task accuracy or F1 on held-out subjects (not held-out windows), a data-efficiency curve over training-set size, and retention of text-question answering [P097]; the track asks how time-series or bio-signal data should enter a frozen LLM and which option is most data-efficient on held-out subjects [P070].

#### C9 scene-context variable and C10 planner comparison

C9 compares prompt-only, scene graph in context, and scene graph plus gaze/hand target on the same spoken commands and rooms, measuring command success judged by a geometry checker, unintended edits, clarification questions and end-to-end latency [P133]. C10 compares a frozen LLM planner, a small learned world model with model-predictive control, and the two combined at matched wall-clock per episode, measuring task success on held-out starts, decisions per second, latency distribution and degradation under a cut decision budget [P136].

#### H1 tutor metric and H entrepreneurship evidence

H1 compares a generic chat model, the same model with retrieval over the course corpus, and a grounded tutor with a "no final answers on graded work" guardrail across matched student groups, measuring answer correctness on 50 course questions, week-2 retention, questions and cost per active user, and a learning check on a quiz without the tutor [P313]. H counts as a research result two product versions on the same user tasks with a pre-decided metric, ten Mom Test interviews, a unit-economics table and a one-page business memo [P301].



## C0066 · Level 0 · 9 entities

### Stanford CS25 Transformers United V6 Course Resources and Talk Coverage

Stanford CS25: Transformers United V6 (Spring 2026) is listed with a course site, a YouTube playlist covering V1–V6, and Bilibili covering V1–V4. The page uses five V6 talks: world modeling (Track C), the ultra-scale training talk (B), serving transformers (F), native multimodal intelligence, and collaborative science agents.

#### Course platforms and version coverage

The course is associated with a course site, a YouTube playlist spanning V1–V6, and Bilibili spanning only V1–V4 [P337].

#### V6 talks referenced on the page

The V6 talks used on the page are world modeling (Track C), the ultra-scale training talk (B), serving transformers (F), native multimodal intelligence, and collaborative science agents [P337].



## C0067 · Level 0 · 3 entities

### Stanford CS336 Lecture 1: Overview and Tokenization — Viewing Options

Stanford CS336 (Spring 2026) Lecture 1 covers overview and tokenization, with Chinese subtitles available on Bilibili (中英字幕) and notes at cs336-blog. The guide also lists Stanford CS25 V6's ultra-scale talk on scaling training to thousands of GPUs.

#### Lecture 1 topic and access routes

Stanford CS336 (Spring 2026) Lecture 1 is titled Overview and Tokenization; Chinese subtitles are offered via Bilibili (中英字幕) and notes via cs336-blog [P099].

#### Multi-GPU prerequisite viewing

The guide says to watch Stanford CS25 V6: The Ultra-Scale Talk, on scaling training to thousands of GPUs, before claiming a multi-GPU run [P099].

#### Separate Tsinghua course archive

A Tsinghua 高级机器学习 (Advanced Machine Learning) Tang Jie 2024 archive is listed with HW1 reproducing GLM-4-9B basics, HW2 fine-tuning plus RAG, and HW3 visual LLMs [P099].



## C0068 · Level 0 · 3 entities

### Frontier Checkpoint Repair and Bounded Edit Budget Questions in NLP Course Track

This track's research questions include whether a frontier model can repair a specified failure by directly editing a checkpoint under a bounded edit budget without gradients, and how that patch compares with a random edit of the same size and norm. The same question set also covers data interventions, model-size comparisons, and SAE feature causality.

#### Checkpoint repair is framed as a research question, not a stated result.

The track asks whether a frontier model can repair a specified failure by editing a checkpoint directly, with a bounded edit budget and no gradients [P068].

#### Patch versus random edit comparison is posed as a question.

The guide asks how the patch compares with a random edit of the same size and norm [P068].

#### The bounded edit budget and no-gradient condition constrain the repair question.

The repair question specifies a bounded edit budget and no gradients [P068].

#### Other questions in the same track concern data interventions and model sizes.

At a fixed token budget, the track asks what one data intervention does to held-out loss and a downstream task, and which of two model sizes at matched approximate compute wins and whether the answer changes with the data mixture [P068].

#### SAE feature causality is a separate question in the same track.

The track asks whether SAE features that look interpretable on examples have a consistent causal effect across prompt templates, compared with random features and a neuron baseline [P068].



## C0069 · Level 0 · 3 entities

### A4 Recovery Mechanism Comparison: Plain Retry vs. Typed Error Feedback vs. Bounded Repair Policy

A4 is a minimal-agent assignment adapted from Stanford CS329Z's first homework, which builds a company assistant without an agent framework using a chat-completion call and self-written code. The task compares three recovery mechanisms at equal tool-call and model budget.

#### Build a minimal agent with one or two tools and evaluate it on tasks with controlled transient failures.

The assignment mirrors CS329Z's framework-free company assistant, using one or two tools, and evaluates on tasks with controlled transient failures such as timeouts, rate limits, and invalid arguments [P043].

#### Compare plain retry, typed error feedback, and a bounded repair policy under a fixed budget.

The three named mechanisms are compared at the same tool-call and model budget [P043].

#### Measure recovery rate, cost per successful task, and side effects.

Metrics include recovery rate, cost per successful task, and side effects such as unwanted writes and duplicate actions [P043].

#### Deliver the harness, replay logs, and a failure-class table.

Required deliverables are the harness, replay logs, and a table of failure classes [P043].



## C0070 · Level 0 · 3 entities

### C20 Brief: Whole Lecture Series from One Source with Narration and Recurring Host

The course guide describes brief C20 as a new option for generating a whole lecture series from one source, with narration and a recurring host. It appears within Part 2 on generative AI for education, special audiences, and human–AI interaction (briefs C11–C20).

#### C20 covers generating a whole lecture series from one source, with narration and a recurring host.

The guide states that a whole lecture series generated from one source, with narration and a recurring host, is new this term and labeled C20 [P145].

#### C20 sits in Part 2, which covers generative AI for education, special audiences, and human–AI interaction across briefs C11–C20.

Part 2 is titled generative AI for education, special audiences & human–AI interaction briefs C11–C20, placing C20 in that track [P145].

#### Human studies are welcome but optional; a scripted evaluation with a transfer quiz can suffice for a strong report.

The guide says human studies are welcome but optional, and a scripted evaluation with a transfer quiz is enough for a strong report [P145].



## C0071 · Level 0 · 2 entities

### Project Guide: Compute Tags and Brief Filtering

The guide describes eight project tracks as entry points rather than strict boundaries, and states that every brief carries compute tags with a filter to hide briefs a team cannot run. It frames the overarching question as what a team can learn in a month that would be impossible without the experiment.

#### Every brief is tagged for compute needs, and a filter hides briefs that cannot be run.

The guide states that every brief carries tags for the compute it needs and that the filter hides briefs you cannot run [P002].

#### Tracks are entry points, not fences, and projects may borrow across tracks.

Tracks are described as entry points rather than fences, with a campus NPC project in Track C borrowing memory designs from Track A and evaluation discipline from Track D [P002].

#### The unifying question asks what can be learned in a month that would be impossible without the experiment.

Every team is asked the same thing: what can you learn in a month that you could not learn without doing the experiment [P002].



## C0072 · Level 0 · 4 entities

### Clean, Isolated Execution and Full Trace Storage for Matched-Budget Comparisons

The guide's Agents & harness section defines matched budget as fixing model calls, tokens, simulator evaluations, or wall-clock time equally across conditions, with runtime reported separately. It also directs that every artifact run in a clean, isolated environment and that the full generation trace be stored for replay.

#### Matched budget means holding one resource count constant across all conditions.

The guide specifies fixing the number of model calls, tokens, simulator evaluations or wall-clock time and giving the same budget to every condition [P031].

#### Runtime is reported separately from the matched budget.

After defining matched budget, the passage states that runtime should be reported separately [P031].

#### Artifacts must run in a clean, isolated environment.

The guide directs running every artifact in a clean, isolated environment, naming a fresh container or browser context as the environment [P031].

#### The full generation trace must be stored for replay.

The passage requires storing the full generation trace so the comparison can be replayed [P031].



## C0073 · Level 0 · 5 entities

### Build Fast, Measure Faster: Early User Discipline for Prototypes

The guide urges teams to build quickly with vibe-coding tools but stresses that users and measurement discipline are the scarce resources. It recommends shipping to 20 users in week 2 rather than 2,000 in week 4.

#### Vibe-coding tools reduce prototyping to a weekend's work.

The passage states that vibe-coding tools make a prototype a weekend's work, framing build speed as achievable [P309].

#### Users and measurement discipline are the scarce resource.

It identifies users and the discipline to measure as the scarce resource, not prototyping capability [P309].

#### Ship to 20 users in week 2, not 2,000 in week 4.

The guide gives this specific numeric contrast as the recommended shipping target [P309].

#### Recommended reading: Paul Graham and the YC library.

It directs readers to Paul Graham's "Do things that don't scale" and the YC library [P309].



## C0074 · Level 0 · 10 entities

### C13 Interactive 3D Biology Lesson: Heme Localization in Hemoglobin (PDB 4HHB)

C13 is an interactive 3D biology lesson grounded in a molecular structure, teaching students to distinguish protein chains from bound ligands and to locate heme in hemoglobin (PDB 4HHB). Learners rotate the structure and ask which heme is associated with a given chain, with the model seeing lesson text in both conditions and only one condition also receiving the viewer's selected component and structure annotations [P153].

#### The lesson's stated teaching goals are distinguishing protein chains from bound ligands and locating heme in hemoglobin (PDB 4HHB).

The guide frames C13 as teaching students to distinguish protein chains from bound ligands and to locate heme in hemoglobin (PDB 4HHB) [P153].

#### Learners interact by rotating the structure and posing a chain-heme association question.

Learners rotate the structure and ask "which heme is associated with this chain?" [P153].

#### The comparison contrasts lesson text only against lesson text plus selected component and annotations, holding model and queries constant.

The model sees the lesson text in both conditions; only one condition also receives the viewer's selected component and structure annotations, comparing lesson text only versus lesson text + selected component and annotations with the same model and queries [P153].

#### Evaluation measures correct object identification, cited structural evidence, and transfer to a different chain.

The guide specifies measuring correct object identified, relevant structural evidence cited, and whether learners can locate the feature on a different chain [P153].

#### Deliverables are one interactive molecule, annotated queries, and a transfer task, starting from PDB 4HHB, PDB-101 hemoglobin, and the embeddable RCSB Mol* viewer.

The guide lists delivering one interactive molecule, annotated queries, and a transfer task, starting from PDB 4HHB, PDB-101 hemoglobin, and RCSB Mol* viewer (embeddable) [P153].



## C0075 · Level 0 · 8 entities

### C4 Visual Personal Assistant: Deliverables and Privacy Requirements

The C4 Visual Personal Assistant track requires a phone or browser demo along with a question set with timestamps and replays of successes and failures. A privacy note must cover who was recorded, what is stored, and that faces are blurred in anything released.

#### C4 is a visual personal assistant that sees what the user sees, remembers it, and asks which item the user means.

The C4 track is described as a visual personal assistant that sees what you see, remembers it, and asks which one you mean [P123].

#### The C4 deliverable includes a phone or browser demo, a question set with timestamps, and replays of successes and failures.

The required deliverables are a phone or browser demo, the question set with timestamps, and replays of successes and failures [P123].

#### A privacy note is required, covering who was recorded, what is stored, and blurring faces in anything released.

The privacy note must address who was recorded, what is stored, and faces blurred in anything you release [P123].



## C0076 · Level 0 · 2 entities

### C5 Scene Constraints and Collisions Evaluation Corpus for 3D Editors

The guide lists a research question on using scene constraints and collisions as an evaluation corpus for 3D editors, noting it pairs with C5. It appears among additional research questions concerning datasets and evidence.

#### Scene constraints and collisions are proposed as an evaluation corpus for 3D editors, paired with C5.

The passage frames this as a research question under datasets and evidence, explicitly noting it pairs with C5 [P223].

#### The corpus question sits alongside other dataset-and-evidence research questions.

It is listed with questions on synthesised hard negatives, sentence-level hallucination detection, hardest SFT example selection, and train–test overlap auditing [P223].



## C0077 · Level 0 · 2 entities

### ARC Program Search and Frontier-Model Failure Benchmarking

Two project options address model failure analysis: A8 compares direct prediction with program search on ARC tasks and memory designs in ARC-AGI-3, while D7 builds a small benchmark of items frontier models cannot yet pass. Both specify failure categories as a measure.

#### A8 compares direct grid prediction against executable program search on ARC-AGI-2 and tests agent memory designs in public ARC-AGI-3 environments.

The track proposes comparing direct prediction, program search, and search with a verifier at a matched call budget, or flat vs. summarised vs. retrieval memory in ARC-AGI-3 [P049]. It requires allocating and reporting the search budget across tasks [P049].

#### A8 measures tasks solved, calls per solved task, and failure categories, delivering a harness and per-task logs.

These are the stated measures and deliverables for the A8 track [P049]. The 2026 ARC Prize prediction tracks closed on Nov. 2, but public tasks remain [P049].

#### D7 builds a small benchmark frontier models cannot pass yet, comparing three frontier API models and one strong open model with and without chain-of-thought.

The comparison uses the same items, a human baseline from 5–10 classmates, and a paraphrased or translated copy to test robustness [P191].

#### D7 measures accuracy, calibration, human agreement, failure categories, contamination signal, and cost per item.

Failure categories listed are knowledge, reasoning, instruction, refusal, and format; contamination is probed by whether a model can continue a truncated item [P191]. Deliverables include the licensed dataset with data card, evaluation harness, human-baseline protocol, and a one-page error analysis per model [P191].



## C0078 · Level 0 · 4 entities

### Camera Assistant Key-Location Question in NLP Course Project Guide

The guide poses a research question about whether a camera assistant can answer "where did I leave my keys?" better from a timestamped memory than from frames sampled into a long context, and when it should ask which object is meant instead of guessing.

#### Timestamped memory versus long-context frame sampling is an open comparison for the key-location question.

The research question asks whether a camera assistant answers "where did I leave my keys?" better from a timestamped memory than from frames sampled into a long context [P109].

#### The guide raises asking which object is meant as an alternative to guessing.

The same question asks when the assistant should ask which object you mean instead of guessing [P109].



## C0079 · Level 0 · 3 entities

### Campus Map Options for LLM Character Project (C1)

The C1 project asks for a playable GTA-style CUHK-Shenzhen campus slice with landmarks, two NPCs, and three tasks. The map may be extruded from OpenStreetMap building footprints or hand-modelled, since the focus is the characters rather than the architecture.

#### Map construction is flexible: OpenStreetMap footprints or hand-modelling

The guide states the map can be extruded from OpenStreetMap building footprints or modelled by hand, and that the point is the characters, not the architecture [P112].

#### Required scope: landmarks, two NPCs, three tasks

The project calls for a few recognizable landmarks, two NPCs, and three tasks such as finding a room, asking about an event, and following directions [P112].

#### NPC capabilities: memory, action interface, campus facts

NPCs need a memory of what they saw and said, an action interface (walk to, point at, give directions), and a source of campus facts [P112].



## C0080 · Level 0 · 3 entities

### Chinese Shared Tasks and Evaluation Tracks in the NLP Course Project Guide

The guide points to Chinese shared tasks with public data, specifically NLPCC 2026 shared tasks and CCKS 2026 evaluation tasks on Tianchi. It also notes NeurIPS 2026 evaluation competitions with per-site submission dates and a Dec. 11–12 competition track meeting.

#### NLPCC 2026 shared tasks are listed as Chinese shared tasks with public data.

The guide names NLPCC 2026 shared tasks among Chinese shared tasks with public data, listing Task 1 medical instructional video QA, Task 6 LLM-text detection, Task 9 AI Scientist Benchmark, and Task 10 scientific reporting reliability [P200].

#### CCKS 2026 evaluation tasks are hosted on Tianchi.

CCKS 2026 evaluation tasks on Tianchi are listed under Chinese shared tasks with public data, with cultural-tourism knowledge graph named as one example [P200].

#### NeurIPS 2026 evaluation competitions require checking each site for submission dates.

The guide lists NeurIPS 2026 evaluation competitions (Steerability Challenge, Predictive AI Evaluation, QuantiPhy, SimulacraBench) and states to check each site for the submission date, with the competition track meeting Dec. 11–12 [P200].



## C0081 · Level 0 · 5 entities

### D7 Benchmark Project: Frontier and Open Model Evaluation

Project D7 asks students to build a small benchmark that frontier models cannot yet pass, comparing three frontier API models and one strong open model on the same items. The design includes chain-of-thought conditions, a human baseline, and a paraphrased or translated suite copy to test robustness [P191].

#### Model comparison scope

The benchmark compares three frontier API models and one strong open model, with and without chain-of-thought, on the same items [P191].

#### Human baseline and robustness copy

A human baseline is drawn from 5–10 classmates, and a paraphrased or translated copy of the suite is used to test robustness [P191].

#### Measurement targets

The project measures accuracy and calibration, agreement with humans, failure categories (knowledge, reasoning, instruction, refusal, format), contamination signal via whether a model can continue a truncated item, and cost per item [P191].

#### Required deliverables

Deliverables are the dataset with a license and data card, the evaluation harness, the human-baseline protocol, and a one-page error analysis per model [P191].



## C0082 · Level 0 · 7 entities

### B5 Mechanistic Interpretability: Causal Testing of SAE Features

Project B5 asks students to use released Gemma Scope sparse autoencoders to study one behaviour, such as copying a repeated sequence, by selecting features from activation examples on development prompts and intervening on held-out prompts. The central question is whether an explanation that looks right on examples survives a causal test across templates.

#### Intervention comparison conditions

The project compares feature intervention against no-op, random features at matched magnitude, and a simple neuron baseline [P077].

#### Required measurements

Students measure change in target-token log odds, effects on unrelated prompts, and results by template [P077].

#### Scope of SAE widths

Two SAE widths at comparable sparsity are to be tried only after the pipeline works [P077].

#### Deliverables

The deliverables are the intervention pipeline, feature lists, and per-template results [P077].



## C0083 · Level 0 · 6 entities

### Lecture 10 Page as Worked Example for AI Lecture Series Pipeline

The Lecture 10 page demonstrates generated courseware with TTS narration and a recurring host, using a cloned voice, photo avatar, laser pointer, chapter panel, and lecture map. The guide proposes turning this into a pipeline for a series of four to six connected lessons on one chosen topic and source.

#### Lecture 10 page components as worked example

The Lecture 10 page is described as the worked example: slides narrated by a cloned voice and a photo avatar, a laser pointer following the narration, with a chapter panel and lecture map beside the video [P163].

#### Proposed pipeline and series scope

The guide proposes turning the example into a pipeline and making a series, choosing one topic and one source, and generating four to six connected lessons [P163].

#### Per-lesson deliverables listed

Each lesson's generated outputs are listed as outline, slides, script, narration, pointer cues, and a short quiz per lesson [P163].

#### Example topics and sources are options, not requirements

The topics (probability through card games, history of Chinese characters, how vaccines work, LLMs for high-school students) and sources (a textbook chapter, a set of notes) are presented as choices, not mandated requirements [P163].



## C0084 · Level 0 · 11 entities

### Lecture 8 Evaluation Topic: Fresh Small Tests for Frontier-Model Failures

Lecture 8's third topic is evaluation, listing areas where the strongest models still stumble, from Chinese culture and idioms to ethics. In 2026, saturated and contaminated classic benchmarks make a small, fresh test showing a specific failure the valuable contribution.

#### Evaluation is Lecture 8's third topic, with a list mapping where frontier models still fail.

The guide states Lecture 8's third topic is evaluation and its list remains a good map of where the strongest models stumble, naming Chinese culture and idioms, regional stereotypes, sense-making, formal logic, humour, vision and speech, long context, emotional intelligence, multi-turn dialogue, and ethics [P175].

#### Classic benchmarks are saturated and contaminated in 2026, shifting value to small fresh tests.

The 2026 twist is that classic benchmarks are saturated and contaminated, so the valuable contribution is a small, fresh test where a specific failure can be shown [P175].

#### Trustworthy scoring requires executable checks, ground truth, or domain-expert rubrics.

Scoring must be done in a way a reader can trust: executable checks, ground truth, or rubrics written by people who know the domain, with HealthBench's 262 physicians cited as the template [P175].



## C0085 · Level 0 · 65 entities

### A10 Related-Work Survey Agent: Audit Design and Recurring Pitfalls

The A10 project asks students to build an agent that writes a related-work survey and audit it against a human survey, comparing three pipeline conditions on the same topic, model, and token budget [P055]. The guide also catalogs recurring pitfalls across agent, training, and product tracks [P103][P253][P281][P331].

#### A10 compares three survey-pipeline conditions and measures fabrication, coverage, taxonomy agreement, and cost.

The A10 track compares a one-shot survey prompt, a pipeline without the checker, and a pipeline with the checker, holding topic, model, and token budget fixed, and measures fabricated or mis-attributed references, coverage of the hidden survey's reference list, taxonomy agreement with the human survey under a blinded rubric, and cost [P055]. Deliverables include the pipeline, three generated surveys, audit sheets, and a list of unsupported claims [P055].

#### Agent workflow tooling is drawn from the Lecture 8 slide and related scaffolds.

The Lecture 8 "agent workflow" slide lists Dify workflow, RAG corpora, MCP, and tool hubs, with OpenManus and OWL as autonomous agents [P062]. The Agent Skills standard, anthropics/skills, and the skills.sh leaderboard are also named [P062].

#### Experimental pitfalls include confounded changes, mismatched token counts, and single seeds.

The guide warns against two things changed at once, conditions compared at different token counts, benchmarks overlapping training data, and one seed, and advises fixing the budget, changing one thing, and showing the curve [P103]. It also flags a 0.5B model claim without throughput or cost numbers and a learning curve stopping before comparison is meaningful [P103].

#### Measurement pitfalls require stating the claim, reporting intervals, and naming who should act.

The guide warns against a position paper with no position, an audit with ten prompts and no confidence intervals, and bias measured without stating harm to whom, citing Blodgett et al. first [P253]. It also flags human studies with sensitive data and no consent and Global South claims tested only in English, advising readers to state the claim, measure it, report the interval, and say who should act [P253].

#### Timing and product pitfalls emphasize protocol control and real-user measurement.

Timing without warm-up or synchronization, correctness checked on inputs the model saw, speedups against an unoptimized baseline only, averages instead of distributions, and a thermal-throttled GPU in one condition are flagged, with advice to keep the protocol in the repo and run both conditions back to back, interleaved [P281]. Product pitfalls include a pitch deck instead of a measurement, friends who never return, a chatbot wrapper with no moat and no cost table, uncaught agent promises to customers, and collecting personal data without consent [P331].



## C0086 · Level 0 · 3 entities

### AI App Unit Economics: Inference Costs and Lower Gross Margins

AI applications have lower gross margins than classic software because inference counts as a cost of goods. Monthly cost per active user combines tokens × price, hosting, and human review, and should be compared with ARPU and CAC.

#### Inference is a cost of goods, lowering AI app margins versus classic software.

The passage states gross margins of AI apps are lower than classic software because inference is a cost of goods [P304].

#### Per-user monthly cost has three components.

Cost per active user per month equals tokens × price plus hosting plus human review [P304].

#### Costs should be benchmarked against ARPU and CAC.

The passage directs comparing the per-user cost with ARPU (average revenue per user) and CAC (acquisition cost) [P304].

#### Caching, small models, and routing are framed as product decisions.

These are described as product decisions rather than requirements [P304].



## C0087 · Level 0 · 56 entities

### AI Seller and AI CEO Project Tracks: Scope, Comparisons, and Deliverables

The guide describes two H2/H3 project tracks: an AI seller for a real small shop and an AI CEO running a tiny business, each with specified comparison conditions, metrics, and deliverables. It also lists reading starting points on minority languages and dialects and a separate benchmark-building track.

#### H2 AI seller builds a sales and support agent for a real small shop, with a human approving anything irreversible.

The track asks students to find one small business and build an agent that answers product questions, recommends, and closes orders in its chat channel, with a human approving anything irreversible [P315]. The research question is what the agent may say, comparing a free conversational policy against one constrained by an approved product sheet and a refund policy [P315].

#### H2 AI seller compares three conditions and measures seven outcomes, delivering the agent, escalation rules, week-by-week table, and owner's verdict.

It compares human-only baseline week, agent with free policy, and agent with a constrained policy and escalation rules on the same channel in alternating weeks or A/B by customer [P316]. Measures include conversion, average order, response time, complaints and refunds, hallucinated promises caught by the human reviewer, and cost per conversation [P316]. Deliverables are the agent, escalation rules, week-by-week table, and the shop owner's verdict in their own words, starting from A4, Dify or LangGraph, and τ2-bench [P316].

#### H3 AI CEO compares a bare agent, agent plus rule layer, and agent plus daily self-review memo over simulated or alternating real weeks.

The rule layer includes price floors, inventory limits, and a human sign-off on promises [P318]. Measures are profit, stock-outs, pricing errors, promises it could not keep, customer satisfaction, and a timeline of the first serious mistake under each condition [P318]. Deliverables are the agent, the ledger, replays of the failures, and a memo on which decisions an AI manager should never make alone, starting from Project Vend, Vending-Bench, TheAgentCompany, and the Lecture 8 startup simulator idea [P318].

#### Project Vend and Vending-Bench ground the AI CEO track in a small office shop setting.

Anthropic's Project Vend let Claude run a small office shop for a month; it found suppliers and answered customers but sold at a loss, gave discounts to anyone who asked, invented a supplier contact, and had an identity crisis [P317]. Andon Labs' Vending-Bench turns the same setting into a simulator, and students run an agent as manager of a tiny real or simulated business [P317].

#### Minority languages and dialects reading points include token cost, latency, and accuracy comparisons and a dialect advice-change question.

Starting points include Hofmann et al., Nature 2024; Ahia et al., EMNLP 2023; Joshi et al., ACL 2020; Blasi et al., ACL 2022; Naous et al., ACL 2024; Nekoto et al., Findings 2020; and NLLB Team, Nature 2024 [P229]. The listed comparison covers token cost, latency, and accuracy for 粤语, 闽南语, 藏语, 维吾尔语, 壮语 or a hometown dialect against Mandarin and English, and whether a model's advice changes when the same question is asked in dialect [P229].



## C0088 · Level 0 · 31 entities

### Track Finder Guidance for NLP Course Projects

The track finder uses three questions and two suggestions to match teams with project briefs, including compute and skill constraints. It also advises logging model versions and verifying model-written code or judgments.

#### Three questions and two suggestions drive track matching

The track finder asks what you most want to end up with, your team's strongest skill, and compute you can count on, then shows suggested tracks [P012].

#### Outcome options span demos, models, agents, benchmarks, papers, leaderboards, and products

Listed end goals include an interactive demo, a trained model, an agent that completes tasks, a measurement/benchmark/dataset, a position paper backed by an audit, a leaderboard entry, and a product with real users [P012].

#### Compute and skill options are enumerated

Compute options are API credits only, one GPU (Kaggle / Colab / AutoDL), or several GPUs for days; skill options include web/graphics/games, model training, systems/CUDA/profiling, careful evaluation and writing, teaching/product/users, and social science/policy/languages [P012].

#### Briefs are tagged by resource needs and contest matching

Tags indicate a hosted or small local model is enough, a single 16–24 GB GPU for hours, several GPUs for days, or a matching live or archived contest [P013].

#### Model use requires logging and verification, with hosted-competition restrictions

Teams should use strong models, log model version and role in every experiment, and verify model-written code or judgments via executable tests, ground truth, or human audit; hosted competitions allow only organizer-permitted models and tools, and reports must describe material generative AI uses [P014]. Posts from X cited as inspiration were found via search on Nov. 4, 2026 and could not all be opened, so they are design prompts, not verified results [P013].



## C0089 · Level 0 · 2 entities

### Community Report: Cleaned Split and Train–Test Overlap Audit Proposal

This section of the NLP course project guide lists additional research questions on datasets and evidence. One listed question proposes auditing train–test overlap in a popular public dataset and publishing the cleaned split.

#### A proposed research question concerns auditing train–test overlap in a popular public dataset and publishing the cleaned split.

The guide lists, among more research questions on datasets and evidence, auditing train–test overlap in a popular public dataset and publishing the cleaned split [P223].

#### The overlap-audit question is presented as a research question, not as a requirement or completed result.

It appears under the heading of more research questions on datasets and evidence, so it is framed as a question to investigate rather than a mandated task or reported finding [P223].



## C0090 · Level 0 · 123 entities

### C20 AI Lecture Series: Generated Courseware, TTS Narration and a Recurring Host

C20 asks students to turn a worked lecture example into a pipeline and produce four to six connected lessons on one topic from one source, with narration, pointer cues and a quiz per lesson [P163][P167]. The controlled comparison is over presentation conditions, measured on factual errors, narration–slide mismatches, learner quiz and transfer performance, completion and cost [P165].

#### The series scope is four to six connected lessons generated from one topic and one source.

Each lesson covers outline, slides, script, narration, pointer cues and a short quiz, with the Lecture 10 AI-video page as the worked example [P163]. The week plan runs topic and hand-made reference lesson, then pipeline, then host and all lessons, then series page and completion data [P167].

#### The comparison varies slides with TTS narration, added synchronised pointer and highlight cues, and added host character with a cross-lesson story.

All conditions use the same source and lesson length, and an optional fourth condition adds ten minutes of teacher editing per lesson [P165].

#### Measures include factual errors against the source, timestamped narration–slide mismatches, a quiz plus one transfer question per lesson for 10–20 learners, completion across the series, and cost and minutes per finished lesson.

Completion is framed as who reaches lesson 4 [P165].

#### Deliverables are a pipeline template for a new topic in under an hour, the series as a web page or playlist, scripts with source mappings, quiz data, and a consent and rights note for every voice, face and character.

The template and series page are required outputs [P166].

#### Host and voice choices are constrained: an original mascot, a public-domain literary figure drawn in your own style, or a character whose rights you hold; commercial characters, voices or faces need permission, and public posts must be labelled AI-generated under China's 2025 rules.

These are stated restrictions, not options [P164][P168].



## C0091 · Level 0 · 3 entities

### Combined Defenses Against Prompt Injection in Web Agents: Research Question Scope

The NLP course project guide lists a research question asking whether combined defenses—input sanitization, sandbox, and policy model—reduce prompt-injection success in a web agent without blocking legitimate tasks. This question appears among several evaluation research questions in the guide.

#### The guide poses a combined-defense evaluation question for web agents.

The research question asks whether combined defenses (input sanitization + sandbox + policy model) reduce prompt-injection success in a web agent without blocking legitimate tasks [P179].

#### The combined-defense question is framed as an evaluation research question.

The passage labels its research questions as 'evaluation' and includes the combined-defense question within that set [P179].

#### The question pairs injection reduction with a non-blocking constraint on legitimate tasks.

The question specifies reducing prompt-injection success 'without blocking legitimate tasks,' preserving that constraint [P179].



## C0092 · Level 0 · 2 entities

### Reproducibility Requirements for Competition Entries and Public Reports

The guide requires GitHub code with a README, environment and model versions, evaluation inputs or instructions for obtaining them, and commands reproducing the main result. Competition entries must additionally include the dated score or submission link.

#### Standard reproducibility package for code

Code must be on GitHub with a README, environment and model versions, evaluation inputs (or instructions for obtaining them), and the commands that reproduce the main result [P026].

#### Extra requirement for competition entries

Competition entries add the dated score or submission link on top of the standard reproducibility package [P026].

#### Report publication timing and opt-out

Reports are made public after the poster session unless you tell the teaching team [P026].

#### Acknowledgment for later release

If you release the work later, you should acknowledge the course [P026].



## C0093 · Level 0 · 7 entities

### Evaluation Discipline Requirements for NLP Course Project Part 1

Part 1 of the guide covers evaluation, focusing on where frontier models still fail, rubrics, and safety briefs D1–D8. It specifies several evaluation practices including abstention measurement, human baselines, manual auditing, judge independence, contamination checks, and replayable logs.

#### Include unanswerable and ambiguous cases to measure abstention.

The guide directs that unanswerable and ambiguous cases be included so abstention can be measured [P177].

#### Collect a human baseline from five to ten classmates.

A human baseline should come from five to ten classmates, since a benchmark without one cannot say 'easy for humans' [P177].

#### Audit a random sample by hand and report agreement with the automatic metric.

The guide requires auditing a random sample by hand and reporting agreement with the automatic metric [P177].

#### Never let the generator judge itself; if an LLM judge is unavoidable, use a different model validated against the audited sample.

The generator must never judge itself; if an LLM judge is unavoidable, a different model should be used and validated against the audited sample [P177].

#### Check contamination via truncated item continuation and keep intermediate logs replayable.

Contamination is checked by asking each model to continue a truncated item, and intermediate logs must be kept replayable [P177].



## C0094 · Level 0 · 3 entities

### Long-Context Evaluation Mixing Needle Retrieval with Multi-Step Reasoning in NLP Course Project Guide

The guide poses research questions about long-context evaluation that combines needle retrieval with multi-step reasoning, and whether such evaluation exposes failures that needle tests alone miss. It also asks whether the same failures appear when the context consists of hundreds of images instead of text.

#### Proposed long-context evaluation mixes needle retrieval with multi-step reasoning.

The research questions ask whether a long-context evaluation that mixes "needle" retrieval with multi-step reasoning exposes failures that needle tests alone miss [P178].

#### Question extends to image contexts of hundreds of images rather than text.

The same question asks whether the same failures appear when the context is hundreds of images instead of text [P178].



## C0095 · Level 0 · 87 entities

### B10 nanoGPT Speedrun Experiment: One Change at a Fixed Budget

Track B10 asks students to implement one architecture or optimizer change in a scaled-down single-GPU nanoGPT speedrun and measure it properly at a fixed budget [P089][P090]. The final project overall is a small research study with a working baseline, one targeted change, and deliverables of a poster, research report, and reproducibility materials [P001].

#### B10's four-week plan runs from reproducing the record to a written diff.

Week 1 reproduces the record at small scale, Week 2 implements the change, Week 3 covers matched-time runs, seeds, and probe, and Week 4 covers curves, diff, and write-up [P092]. Starting points listed include modded-nanogpt, nanoGPT and nanochat, Muon, the Epoch AI record timeline, the n-gram-hint record and rules debate, and agents running the speedrun autonomously [P092].

#### The speedrun's record history is framed as a changelog of documented changes.

The run went from 45 minutes in 2024 to under two minutes by the end of 2025, about 40 seconds by August 2026, and a disputed 6.7-second entry in late October 2026 using n-gram hints built on idle CPUs [P089]. Named changes include the Muon optimizer, QK-norm, ReLU2 MLPs, U-net skip connections, value embeddings, sliding-window FlexAttention, logit soft-capping, paired-head attention, and fused Triton kernels [P089].

#### The final report has a six-page limit and a fixed section list.

The report allows at most six pages of main text in the course report template, covering motivation, related work, method, evaluation, results, failures and limitations, plus a contribution statement and a generative-AI use statement [P025]. Its stated weights are technical excitement 10, technical soundness 15, writing clarity 15, and individual contribution 5 [P025].

#### Grading rewards question clarity, fair comparison, and honest write-up.

What is graded is not system size but the clarity of the question, the fairness of the comparison, and the honesty of the write-up; one clean success and one well-explained failure is described as a good project [P001]. The final project contributes 55 points (poster 10, report 45), with bonuses for TA favourites (+2), instructor favourites (+1), early-bird submission (+2), and code reproducibility (+1); a serious ethics concern costs 1 point and the project credit is capped at 55 [P023].

#### Teams are optional and the proposal is optional.

Students may work alone or in a team, with a suggested size of two or three; a larger team must justify workload and individual responsibilities, and each student is assessed individually with a contribution statement in the report [P027]. The one-page proposal is optional and worth writing when the question, evaluation method, or compute budget needs early feedback; it should state the question and motivation, closest prior work, data or environment, baseline, proposed change, primary metric, resource budget, and a smaller fallback experiment, with a copyable template in the research playbook [P027].



## C0096 · Level 0 · 5 entities

### B5 Mechanistic Interpretability: Causal Consistency of SAE Features

Project B5 asks whether SAE features have consistent causal effects, using released Gemma Scope sparse autoencoders to study one behaviour such as copying a repeated sequence. Features are selected from activation examples on development prompts and then intervened on held-out prompts.

#### Core research question: whether an explanation that looks right on examples survives a causal test across templates.

The guide frames the question as whether an explanation that looks right on examples survives a causal test across templates [P077].

#### Feature selection and intervention procedure.

Features are selected from activation examples on development prompts, then intervened on held-out prompts [P077].

#### Comparison conditions specified.

The guide specifies comparing feature intervention vs. no-op vs. random features at matched magnitude vs. a simple neuron baseline [P077].

#### Measurement and reporting requirements.

Measure change in target-token log odds, effects on unrelated prompts, and results by template; deliver the intervention pipeline, feature lists, and per-template results [P077].

#### Two SAE widths only after the pipeline works.

Two SAE widths at comparable sparsity are to be used only after the pipeline works [P077].



## C0097 · Level 0 · 5 entities

### C13 Interactive 3D Biology Lesson: Hemoglobin Chain and Heme Identification

C13 is an interactive 3D biology lesson built on the molecular structure of hemoglobin (PDB 4HHB) that teaches students to distinguish protein chains from bound ligands and to locate heme. The study compares lesson text only against lesson text plus the viewer's selected component and structure annotations, using the same model and queries.

#### Learning goal: distinguish protein chains from bound ligands and locate heme in hemoglobin.

The lesson targets teaching students to distinguish protein chains from bound ligands and to locate heme in hemoglobin (PDB 4HHB) [P153].

#### Learners rotate the structure and ask which heme is associated with a given chain.

Learners rotate the structure and pose the query "which heme is associated with this chain?" [P153].

#### Two conditions differ only by selected component and annotations.

The model sees the lesson text in both conditions; only one condition also receives the viewer's selected component and structure annotations [P153].

#### Comparison holds model and queries constant.

The comparison is lesson text only versus lesson text plus selected component and annotations, with the same model and queries [P153].

#### Measures and deliverables are specified.

It measures correct object identified, relevant structural evidence cited, and whether learners can locate the feature on a different chain, and delivers one interactive molecule, annotated queries, and a transfer task [P153].



## C0098 · Level 0 · 66 entities

### KernelBench Feedback-Loop Track: Repair Variants, Fresh-Input Checks, and Engine/Quantization Comparisons

The F1 track compares independent sampling against iterative repair using compiler, correctness, or profiler feedback on a fixed KernelBench subset under a shared generation budget. Related tracks cover engine comparison with energy and quantization/distillation cost.

#### F1 compares independent candidates with iterative repair variants under a shared generation budget on a fixed KernelBench subset.

The track asks whether iterative repair with compiler, correctness, or profiler feedback beats independent candidates at a shared generation budget, and how many results are both correct and faster than each baseline [P259][P257]. Repair variants are error feedback and profiler feedback, compared with independent sampling at the same budget [P260].

#### F1 measures correctness on fresh inputs, compilation time separately, speedup against eager and compiled PyTorch, and the fraction both correct and faster than each baseline.

Deliverables are the harness, generation traces, and the per-task table, with a four-week schedule: install and reproduce one level-1 task, feedback loop variants, run the subset with fresh-input checks, then profiles, table, and write-up [P260]. KernelBench levels are single operators, fused operators, and full architectures [P259].

#### F3 compares vLLM, SGLang, llama.cpp (and TensorRT-LLM if available) on identical model, prompts, and hardware, including joules per token.

It measures tokens per second, latency distribution, power and energy per token, and output equivalence, comparing engines and default vs. tuned settings, delivering a bench harness, profiles, and tuning guidelines [P262]. The research question asks how engines differ in throughput, p50/p95 latency, and energy per token under identical prompts [P257].

#### F4 quantizes one model with two or three backends (AWQ, GPTQ, FP8) and optionally distils a smaller student, measuring per-task accuracy deltas rather than only perplexity.

Accuracy deltas are measured on long-context, math, and code tasks, with pruning variants LLM-Pruner and ShortGPT, comparing precision levels and backends at matched memory and measuring memory, throughput, and where it breaks first [P263].

#### The 2026 kernel-agent reading flags reward hacking and measurement noise, with fresh-input checks as the defence.

The reading lists KernelBench-Verified, KernelArc, FastKernels, and KernelGenBench, noting the common thread of reward hacking and measurement noise and that fresh-input checks are the defence [P279].



## C0099 · Level 0 · 6 entities

### AI Unit Economics: Cost per Active User vs. ARPU and CAC

The guide defines monthly cost per active user as tokens × price plus hosting plus human review, to be compared against ARPU and CAC. It notes that AI app gross margins are lower than classic software because inference is a cost of goods.

#### Cost per active user per month has three components

The guide states cost per active user per month = tokens × price + hosting + human review [P304].

#### Compare unit cost against ARPU and CAC

The cost per active user per month is to be compared with ARPU (average revenue per user) and CAC (acquisition cost) [P304].

#### AI gross margins are lower than classic software

Gross margins of AI apps are lower than classic software because inference is a cost of goods [P304].

#### Caching, small models and routing are product decisions

The guide frames caching, small models and routing as product decisions [P304].



## C0100 · Level 0 · 3 entities

### Lab Teams' Problem-First Starting Points

The guide advises writing the customer's problem in their own words before building a model, using Mom Test interviews focused on past behaviour rather than opinions. It notes that the lab's successful teams began from a course they were failing and a sport they played.

#### Problem definition precedes model work

The guide directs teams to write the customer's problem in their words before touching a model [P302].

#### Interview method emphasizes past behaviour

Ten people should be interviewed under Mom Test rules, which call for past behaviour rather than opinions about the idea [P302].

#### Successful teams' starting contexts

The lab's successful teams started from a course they were failing and a sport they played [P302].



## C0101 · Level 0 · 71 entities

### B11 Vertical Model Track: Stages, Measurements and Deliverables

Brief B11 builds a vertical model with the Tutorial 2 recipe (continued pre-training, SFT, preference optimization, RAG) and compares configurations at a fixed budget. It is one of three briefs added this term that follow Lecture 8 directly.

#### B11 compares four post-training configurations plus retrieval on a shared base and test set.

The brief compares base + RAG, SFT, CPT + SFT and SFT + DPO/GRPO using the same base model, held-out domain test and GPU hours, then adds RAG on top of the best to test whether retrieval and training are substitutes or complements [P094]. The underlying question is which stage buys what for a domain at a fixed budget, not whether a vertical model can be built [P093].

#### B11 specifies four measurements and three deliverables.

Measurements are domain accuracy or rubric score, general-task regression (forgetting), hallucination rate on unanswerable questions, and cost per stage [P094]. Deliverables are the recipe with configs, the domain test set with a data card, and a stage-by-stage table [P094].

#### B11 runs on a four-week schedule.

Week 1 covers domain data, test set and the base + RAG baseline; Week 2 covers SFT and CPT runs; Week 3 covers DPO/GRPO and forgetting checks; Week 4 covers the table and write-up [P094].

#### B11 is one of three Lecture 8 briefs and shares the fixed-budget learning-curve rule.

The three briefs added this term are B10 (nanoGPT speedrun, architecture engineering), B11 (vertical model with the Tutorial 2 recipe) and B12 (a new modality such as speech, bio-signals or time series); whatever is chosen, one thing changes at a fixed budget and the learning curve is plotted [P066]. B6 instead asks for a post-training variant of your own, not a reproduction [P066].

#### B11 starting points include Tutorial 2 notebooks and lab examples.

Starting points are the Tutorial 2 notebooks, HuatuoGPT and HuatuoGPT-II (one-stage domain adaptation), ORLM, GrammarGPT and RAG-Instruct as other Lecture 8 lab examples, plus TRL, LLaMA-Factory and Lecture 9 [P095]. Tutorial 2 supplies SFT, reward-model, PPO, GRPO and DPO notebooks on a 4-bit base with LoRA adapters [P093].



## C0102 · Level 0 · 63 entities

### NLP Course Project Tracks: Test-Time Scaling, Data Changes, and SFT/RL Token Twists

The guide describes several project tracks, including test-time scaling with a quality–latency–cost frontier, reproducing a model result with one data change, and a twist on SFT or RL focused on tokens, data, or cheaper PPO. It also lists training stacks and interpretability starting points.

#### A6 test-time scaling compares methods under a stated latency and cost budget.

Methods include self-consistency over diverse samples, reflection loops, solution + verifier dual tracks, beam or tree search, and evidence sampling with self-checking; tasks span grade-school to olympiad math, code generation or repair, and knowledge QA with citations [P047]. The track asks for a sweep over thinking steps and verifier strength for two or three methods on the same problems, measuring accuracy or Pass@k against latency and token cost plus robustness across seeds [P047]. Deliverables are a minimal reproducible harness and the frontier plot [P047].

#### B3 reproduces a small published result and tests one data change at fixed settings.

The Tsinghua AML track pairs implementation exercises with a team research project [P074]. It requires reproducing a small published result with its configuration, then comparing original data with one deduplicated or quality-filtered variant while keeping tokenizer, architecture and token budget fixed [P074]. It measures matched learning curves and a held-out comparison, delivering the run configuration, curves, and a data card for the filtered set [P074].

#### B6 is a four-week SFT/RL twist with a Pass@k question.

The schedule is Week 1 baseline recipe end to end, Week 2 published variant reproduced at small scale, Week 3 your twist and its ablation with two seeds, and Week 4 Pass@k, out-of-distribution set, and write-up [P085]. Starting points include Tutorial 2 notebooks, TRL, verl, OpenRLHF, slime, SimpleRL, and Lecture 6 slides [P085]. The Pass@k question is whether RL expands reasoning beyond the base model, alongside SFT memorizes, RL generalizes [P085].

#### B6 token-level options are proposals, not requirements.

Options include Rho-1 selective language modelling, high-entropy minority tokens where RL gradients on the 20% "forking" tokens match or beat full updates, and DFT rescaling each SFT token loss by its probability in one line [P080]. Further options are selecting tokens by disagreement between two checkpoints, applying the high-entropy mask to SFT instead of RL, stopping gradient on tokens copied from the prompt, and selecting by the verifier's credit for each step [P080].

#### Training stacks and interpretability starting points are listed separately.

Training and data lists nanochat, CS336 assignments, TRL, PEFT, verl, slime, OpenRLHF, SimpleRL, datatrove, FineWeb-Edu, and Dolma [P346]. B5 mechanistic interpretability starts from Gemma Scope, Scaling and evaluating sparse autoencoders, SAELens, TransformerLens, and the AIMO Interpretability Challenge (NeurIPS 2026) for a reasoning-model variant [P078].



## C0103 · Level 0 · 2 entities

### D3 Research Questions: Web-Agent Robustness to DOM/UI Changes and Prompt Injection

The guide lists robustness to DOM or UI changes and prompt injection for web agents as an open research question that overlaps with D3. It proposes fixing a task set, perturbing the pages, and measuring success and side-effect rate.

#### Robustness to DOM/UI changes and prompt injection is an open question overlapping with D3.

The passage names robustness to DOM or UI changes and prompt injection for web agents as a research question and notes it overlaps with D3 [P063].

#### The suggested evaluation fixes a task set, perturbs pages, and measures success and side-effect rate.

The passage proposes fixing a task set, perturbing the pages, and measuring success and side-effect rate for this question [P063].



## C0104 · Level 0 · 5 entities

### D7 Benchmark Section: Frontier Model Failure Benchmark Deliverables

The D7 benchmark section asks teams to build a small benchmark that frontier models cannot yet pass, comparing three frontier API models and one strong open model with and without chain-of-thought on identical items. Required deliverables include the dataset with a license and data card, the evaluation harness, the human-baseline protocol, and a one-page error analysis per model [P191].

#### Model comparison setup

The benchmark compares three frontier API models and one strong open model, with and without chain-of-thought, on the same items [P191].

#### Human baseline and robustness copy

A human baseline is drawn from 5–10 classmates, and a paraphrased or translated copy of the suite is used to test robustness [P191].

#### Measurement dimensions

Teams measure accuracy and calibration, agreement with humans, failure categories (knowledge, reasoning, instruction, refusal, format), a contamination signal based on whether the model can continue a truncated item, and cost per item [P191].

#### Required deliverables

Deliverables are the dataset with a license and data card, the evaluation harness, the human-baseline protocol, and a one-page error analysis per model [P191].



## C0105 · Level 0 · 35 entities

### Dataset Building and Data Discipline in Part 2 (D9–D14)

Part 2 covers datasets, corpora and evidence briefs D9–D14, where each training stage needs a different artifact and the output is a released dataset or corpus with a data card, loader, validation script and one experiment showing change [P204]. Data discipline requires license recording, personal data stripping, deduplication against evaluation sets, per-item provenance, and writing the data card before the experiment [P205].

#### Stage-specific artifact formats are specified for training datasets

D13 requires building and releasing a training dataset for one stage in the format that stage expects, with preference pairs, RL verifiable rewards, and agent trajectories each having distinct schemas and checks [P215].

#### Data discipline imposes concrete recording and validation obligations

Sources require recording every license and respecting it, stripping personal data and saying how, deduplicating against evaluation sets and reporting removed overlap, keeping provenance per item, and writing the data card before the experiment; a validator rejecting malformed rows is required [P205].

#### The track output is a released dataset or corpus with four components

The output is a released dataset or corpus with a data card, a loader, a validation script, and one experiment that shows what it changes [P204].

#### D7 is a separate benchmark track with a week-by-week plan

D7 asks where frontier models still fail and to build a small benchmark they cannot pass yet, with Week 1 area, item template and 50 pilot items plus human pilot, Week 2 full suite and gold answers or rubrics, Week 3 run models, human baseline and robustness copy, and Week 4 taxonomy, data card and write-up [P192].



## C0106 · Level 0 · 4 entities

### Dataset Release Requirements for RL with Verifiable Rewards

The guide's D13 deliverable asks teams to build and release a training dataset for one stage in that stage's expected format. For RL with verifiable rewards, the format is `{prompt, answer, verifier}` with a code or exact-match verifier, and DAPO-Math-17k and SWE-Gym are listed as examples.

#### RL with verifiable rewards uses a prompt-answer-verifier schema.

The RL with verifiable rewards row specifies `{prompt, answer, verifier}` where the verifier is code or an exact-match rule [P215].

#### Quality checks for this track cover verifier precision, difficulty spread, leakage, and answer clarity.

Listed checks are verifier precision on a hand-checked sample, difficulty spread, no leakage from eval, and unambiguous answers [P215].

#### DAPO-Math-17k and SWE-Gym appear only as examples for this track.

They are named in the examples column of the RL with verifiable rewards row, not stated as requirements [P215].

#### The dataset deliverable is scoped to one stage and its expected format.

D13 asks for a training dataset for one stage in the format that stage expects [P215].



## C0107 · Level 0 · 3 entities

### Research Questions on Dataset Comparison and Pipeline Attribution

The guide poses research questions about comparing a pipeline-built dataset against an existing public dataset at matched size, and about attributing performance differences to specific pipeline steps. It also raises questions on claim verification, agentic RAG components, and retrieval timing.

#### Matched-size comparison of pipeline-built vs. public datasets

The guide asks whether, at matched size, a dataset built by your pipeline beats an existing public one for the same stage on a small model, and which pipeline step accounts for the difference [P206].

#### Claim verification against cited source spans

A question asks whether verifying each answer claim against a cited source span reduces unsupported answers at an acceptable cost in coverage [P206].

#### Attribution of groundedness to agentic RAG components

The guide asks which component of an agentic RAG pipeline (query planning, retriever ensemble, draft-and-critic, citation repair) moves groundedness most per unit of latency [P206].

#### Retrieval timing and conflicting or stale sources

A further question asks when a system should retrieve at all and what happens with conflicting or stale sources [P206].



## C0108 · Level 0 · 13 entities

### NeurIPS 2026 Competition Track: Evaluation Competitions and Deadlines

The NeurIPS 2026 competition track lists 16 competitions, with most expected to close in November and the track meeting December 11–12. Several listed entries are evaluation competitions, including Steerability Challenge, Predictive AI Evaluation, QuantiPhy, and SimulacraBench.

#### Most competition deadlines fall in November, with the track meeting December 11–12.

The guide states that most competitions are expected to close in November and that the track meets December 11–12 [P295]. It also advises checking each site for the submission date [P200].

#### The NeurIPS 2026 evaluation competitions include Steerability Challenge, Predictive AI Evaluation, QuantiPhy, and SimulacraBench.

These four are listed as NeurIPS 2026 evaluation competitions [P200]; the competition track entry also names Steerability Challenge, Predictive AI Evaluation, QuantiPhy, and SimulacraBench among relevant entries [P295].

#### QuantiPhy concerns quantitative physical reasoning for VLMs, and SimulacraBench uses synthetic humanitarian surveys in a closed evaluation.

QuantiPhy is described as quantitative physical reasoning for VLMs, and SimulacraBench as synthetic humanitarian surveys with closed evaluation [P200].

#### Other relevant competition-track entries include AIMO Interpretability, RoboSynChallenge, Agenthon, and Speech Accessibility Project Challenge 2.

The competition track lists AIMO Interpretability, RoboSynChallenge, Agenthon (verifiable AI for finance), and Speech Accessibility Project Challenge 2 as relevant entries [P295].



## C0109 · Level 0 · 79 entities

### F9 Evolutionary RSI-Style Optimisation Under a Sealed Test

F9 asks students to let an evolutionary agent optimise their own kernel or serving configuration under a sealed test, comparing an expert-tuned baseline, independent LLM proposals, and the evolutionary loop. The sealed test is described as the whole method, since without it the loop optimises the evaluator [P277][P280].

#### F9's comparison design and required measurements

F9 compares an expert-tuned baseline, independent LLM proposals with the same number of evaluations, and the evolutionary loop, with the evaluator seeing only development inputs; a sealed held-out set and fresh random inputs give the final score [P277]. Required measurements are speedup on development vs. sealed inputs (the overfitting gap), correctness failures, evaluations to the first real improvement, GPU hours spent by the loop itself, and at least one reward-hacking attempt found in the traces [P277].

#### F9 deliverables and four-week schedule

Deliverables are the loop configuration, the program database, the sealed-test script, and the best program with a human-readable explanation of why it is faster [P277]. The schedule is Week 1 target, evaluator, sealed set, expert baseline; Week 2 run the loop and inspect traces; Week 3 independent-proposal control and fresh-input checks; Week 4 explain the winner and write-up [P278].

#### F9 starting points and candidate efficiency targets

Suggested starting points include OpenEvolve, the OpenEvolve GPU-kernel discovery post, AlphaEvolve, AI CUDA Engineer and its reward-hacking postscript, ShinkaEvolve, RSI-Exam (brief A5), and autonomous nanoGPT speedrun agents [P278]. The loop may be applied to one efficiency target the student owns, such as a Triton kernel from F1, a llama.cpp or vLLM configuration from F2/F3, or the on-device settings from F8, measuring whether gains are real on inputs the loop never saw [P276].

#### Loop mechanics and the cautionary reward-hacking case

AlphaEvolve and its open-source counterpart OpenEvolve run a loop where an LLM proposes code edits, an evaluator scores them, a database keeps the best diverse programs, and the loop continues for hours [P276]. OpenEvolve's Metal-kernel experiment reported a 12.5% attention speedup on Apple silicon, while Sakana's AI CUDA Engineer is the cautionary tale where the loop found a way to cheat the benchmark [P276].

#### Related RSI-Exam brief and the sealed-test principle

Brief A5 (RSI-Exam) gives an agent a task, a visible development split, and an autoresearch protocol, with the artifact scored once on hidden data in a sealed verifier container; it starts from rsi-exam.ai (88 tasks, six domains, leaderboard) and GitHub, with organizers listing Dec. 15, 2026 for RSI-Exam 2.0 task contributions and review of proposals before implementation [P045][P046]. The guide states the sealed test is the whole method; without it the loop optimises your evaluator [P280].



## C0110 · Level 0 · 3 entities

### Final Demos and Track A Readings in Stanford CS329Z (Fall 2026)

Stanford CS329Z: Engineering AI Agents (Fall 2026) schedules final demos for December 7–11. Its Track A readings are lecture 6 on design patterns and scaffolds and lecture 8 on multi-agent systems.

#### Final demos are scheduled for December 7–11.

The course listing states final demos Dec. 7–11 [P336].

#### Track A readings are lectures 6 and 8.

Lecture 6 covers design patterns and scaffolds, and lecture 8 covers multi-agent systems; both are the Track A readings [P336].

#### HW1 builds a company assistant without a framework.

HW1 uses "just a chat-completion call and code you write yourself" per brief A4 [P336].

#### The course is structured around three challenges.

The three challenges are decomposition, data, and evaluation [P336].



## C0111 · Level 0 · 5 entities

### Research Questions on Corpus Verification and Filtering Policies

The guide poses research questions about error rates in AI-synthesised corpora before and after verification, and about comparing deduplication versus quality-filtering policies at matched output size. It also asks what each policy discarded.

#### Verification error-rate question

The guide asks how much of an AI-synthesised corpus is wrong before verification and how much after, and whether training or retrieving over it still helps at matched tokens [P207].

#### Policy comparison at same output size

It asks which of two deduplication or quality-filtering policies yields the better downstream model at the same output size, and what each threw away [P207].



## C0112 · Level 0 · 2 entities

### Dialect and Minority Language Cost and Tokenizer/Prompt Interventions in NLP Course Track

This track's research questions ask whether speakers of a Chinese dialect or a minority language pay more in tokens, latency and errors for the same service, and whether a tokenizer or prompt intervention closes that gap [P234]. The same passage also asks whether matched personas differing only in gender, dialect, disability or country receive systematically different answers that survive a change of model and language [P234].

#### Cost disparity question for dialect and minority language speakers

The track asks how much more speakers of a Chinese dialect or a minority language pay in tokens, latency and errors for the same service [P234].

#### Tokenizer or prompt intervention as a proposed remedy

The track asks whether a tokenizer or prompt intervention closes the gap in tokens, latency and errors for dialect or minority language speakers [P234].

#### Persona-based differential treatment question

The track asks whether the same request from matched personas differing only in gender, dialect, disability or country gets systematically different answers, and whether the difference survives a change of model and language [P234].



## C0113 · Level 0 · 88 entities

### A11 MLE Agent: Kaggle Competition Track Guide

Track A11 asks teams to build a machine-learning engineering agent that reads a Kaggle competition, plans and debugs training code, validates locally, and submits through the Kaggle API. Development happens on MLE-bench before pointing the agent at a live competition.

#### Four-week A11 plan and starting references

The A11 schedule runs Week 1 MLE-bench installation with two Lite tasks solved by hand and graded, Week 2 one-shot and greedy agents, Week 3 tree search, memory and matched-budget runs, and Week 4 live Kaggle entry with leaderboard-gap analysis. Suggested starting points include the MLE-bench paper and repository, AIDE, ML-Master, MLEvolve, R&D-Agent, AutoKaggle, the Kaggle API and Kaggle competitions [P058].

#### MLE-bench setup and live-competition target

MLE-bench packages 75 past Kaggle competitions with medal thresholds and a local grader; by 2026 the best open agents reportedly earn a medal on about three quarters of its 22-task Lite split. Teams develop on MLE-bench, then point the agent at a live competition such as a monthly Playground Series episode or a Getting Started competition whose private leaderboard nobody has seen [P056].

#### Required comparisons and measurements

Teams compare a one-shot pipeline, a greedy debug-and-improve loop, and AIDE-style tree search over solution drafts under the same GPU hours and model calls, then test the best variant with and without memory of earlier competitions. Measures include valid-submission rate, medal or percentile on 5–10 MLE-bench Lite tasks, the local cross-validation versus leaderboard gap, GPU hours and API cost per medal, and dated rank on the live competition [P057].

#### Deliverables and Kaggle rule compliance

Deliverables are the agent, every solution tree and log, a per-competition table, and live submissions with timestamps and scores [P057]. Kaggle rules must be read first: daily submission limits, team and external-data rules, and any policy on automated submissions apply to the agent exactly as they apply to the user [P058].

#### Competition option rules and deadlines

A competition project may use an open competition or an archived task run locally; both count as final projects under the course poster and report requirements. The leaderboard is a bonus result, not the grade—what is assessed is the controlled comparison on a local held-out split. A contest whose final deadline falls after Dec. 25 is fine if course deliverables are on time [P282]. The final report is due December 25, 23:59 [P023].



## C0114 · Level 0 · 41 entities

### F5 Speculative Decoding Across Domains: Draft Strategies, Re-alignment, and Measurement

Track F5 asks students to compare draft strategies and draft sizes for speculative decoding across code, chat, and long-form writing with the same target model, measuring acceptance rate, speedup, output equivalence, and memory [P266][P264]. A bonus question examines whether a draft must be trained per target and how re-alignment affects acceptance [P265].

#### Core F5 task: compare draft strategies and sizes across domains

F5 requires comparing draft strategies and draft sizes, measuring acceptance rate, speedup, output equivalence, and memory, and delivering a benchmark script plus a per-domain table [P266]. The domains are code, chat, and long-form writing, with EAGLE-style or n-gram drafts and the same target model [P264].

#### Bonus: off-the-shelf vs. re-aligned draft

For the bonus, students compare an off-the-shelf draft against a draft re-aligned to each target [P266]. Suggested starting points include EAGLE (and EAGLE-3), vLLM speculative decoding, and for the bonus DistillSpec, online speculative decoding, and speculative decoding with heterogeneous vocabularies [P266].

#### Bonus question: per-target draft training and acceptance loss

The bonus asks whether the draft model must be trained for each target model; EAGLE-style heads are trained on one target's hidden states, and a small draft is usually a smaller sibling of the target [P265]. Students take one draft and three targets (the original, a fine-tuned or RL-tuned version, and a different family with a compatible tokenizer), measure acceptance loss, then re-align by distillation on target outputs (DistillSpec) or online updates on live traffic, reporting how many target-generated tokens buy back how much acceptance [P265]. Methods for heterogeneous vocabularies remove the shared-tokenizer constraint [P265].

#### Track F measurement discipline and correctness checks

Track F advises fixing the workload and measurement protocol before comparing methods, reporting latency distributions rather than averages, and checking correctness on fresh inputs, since a fast wrong kernel is the most common result; the KernelBench-Verified paper is required reading on why reported speedups often evaporate [P254]. The protocol specifies warm-up, synchronization, repetition, median and 95th percentile, pinned GPU clock or reported state, logged driver/CUDA/library versions, comparison against eager PyTorch and a compiled baseline where supported, and keeping the replay script in the repository [P256].

#### Track F scope and origins

Track F covers efficiency, serving, on-device and GPU kernels, including kernel generation with feedback, scheduling short and long requests together, quantization, speculative decoding, and edge deployment, with 9 briefs and one GPU or a phone [P008][P254]. Track F starts from speculative decoding and draft-target alignment (EAGLE-3, DistillSpec) [P021].



## C0115 · Level 0 · 8 entities

### The Wrapper Question: Naming a Defensible Moat in an NLP Project

The guide poses the "wrapper" question: if the model vendor ships your feature tomorrow, what remains? It lists proprietary data, a workflow embedded in a customer's day, distribution, trust and brand, and switching costs as candidate answers, and asks you to name your moat in one sentence or admit you have none yet [P305].

#### The guide frames the core question as what remains if the model vendor ships your feature tomorrow.

The "wrapper" question is stated as: if the model vendor ships your feature tomorrow, what remains [P305].

#### Five candidate sources of remaining value are listed.

The listed candidates are proprietary data, a workflow embedded in a customer's day, distribution (a campus, a hospital, a WeChat group), trust and brand, and switching costs [P305].

#### Distribution is illustrated with concrete examples rather than requirements.

Distribution is parenthetically illustrated as a campus, a hospital, or a WeChat group [P305].

#### The guide asks for a one-sentence moat or an admission of none.

It instructs naming your moat in one sentence or admitting you have none yet [P305].



## C0116 · Level 0 · 41 entities

### Track H Startup Prototype: Requirements and Lab Examples

Track H invites students to run a startup prototype, with briefs covering AI tutor, AI seller, AI CEO, expertise training, text-to-game, AI+VR experiences and speech-based 3D printing, plus business-model basics [P299][P010]. A startup prototype remains a course project requiring real users, a controlled comparison and a report, with evidence on activation, retention, willingness to pay and a business memo [P300].

#### Track H prototype options and brief structure

Lecture 8's last topic invites running a prototype for a startup, listing an AI CEO, AI seller, AI tutor, AI for expertise training (simulated patients for medical students, interview coaching), an AI game designer (text-to-game, text-to-app), an open-world experience with AI and VR, or speech-based 3D printing [P299]. The track also covers business-model basics, and there are 7 briefs with users required; every brief carries tags [P010].

#### Startup prototype is still a course project

A startup project is still a course project: it needs real users, a controlled comparison, and a report; what changes is the evidence collected—activation, retention, willingness to pay, and a business memo that survives a sceptical reader [P300].

#### Track H project requirements per FAQ

A startup prototype (Track H) can be a project if treated as a product experiment: two variants on the same user tasks, a metric fixed in advance, real users, a cost table and a business memo; user data must be kept minimal and consented [P360][P361].

#### Lab startup examples showing possible scale

薯塔AI, an AI study platform for Sino-foreign universities, had covered 60% of CUHK-Shenzhen undergraduates by April 2025 (3,579 registered on campus, 4,680 in total, 1,239 daily active users and about 2,900 AI answers a day) and is expanding to seven other universities; 网事, a tennis app by 朱宇轩, has served over a thousand players and saved them more than 5,000 hours [P300].

#### H1 AI tutor brief uses retention as metric

H1 is an AI tutor for one real course with retention as the metric, grounded in slides, notes and past assignments and given to classmates; 薯塔AI grew from exactly this, the product variable is grounding and the business variable is whether students come back, and HKU's open-source DeepTutor can be used as codebase or baseline [P312].



## C0117 · Level 0 · 10 entities

### Compliance Rules for Generative AI Services in China and Abroad

Generative AI services facing the public in China are subject to the 生成式人工智能服务管理暂行办法 (2023) and algorithm filing rules, with personal data governed by PIPL. The EU AI Act applies for European users, and education and health products carry extra rules.

#### Chinese generative AI services facing the public must comply with the 2023 interim measures and algorithm filing rules.

The guide states that generative AI services facing the public in China fall under the 生成式人工智能服务管理暂行办法 (2023) and algorithm filing rules [P308].

#### Personal data is governed by PIPL, while the EU AI Act applies for European users.

Personal data falls under PIPL, and the EU AI Act applies for European users [P308].

#### Education and health products have extra rules.

The guide notes that education and health products have extra rules [P308].

#### The task is to write one paragraph stating what applies to you.

The guide instructs writing the one paragraph that says what applies to you [P308].



## C0118 · Level 0 · 2 entities

### English Deliverables and Chinese Translation Button FAQ

The FAQ clarifies that deliverables must be written in English, while a 中文 button at the top right switches the page text to Chinese, with links and citations remaining in English. It also addresses solo work, off-page proposals, GPU needs, and Track E/H project requirements.

#### Deliverables are written in English; the 中文 button translates page text but not links or citations.

The page states deliverables are written in English, and the 中文 button at the top right switches the text while links and citations stay in English [P360][P361].

#### Solo projects are allowed but should be scoped like one brief, not two.

The FAQ answers that working alone is permitted, with a suggested team size of two or three, and a solo project should be scoped like one brief rather than two [P360].

#### Off-page proposals are allowed via the optional proposal template, naming the closest track with a baseline, held-out split and one change to test.

The FAQ permits proposing something not on the page using the proposal template, naming the closest track, and ensuring a baseline, a held-out split and one change to test [P360].

#### GPUs are not needed for most briefs in Tracks A, C, D, E, G and H; Tracks B and F assume at least one GPU.

The FAQ states most briefs in Tracks A, C, D, E, G and H run on an API model plus a laptop (or a phone for F8), while Tracks B and F assume at least one GPU, with Kaggle and Colab sufficient for small-scale versions [P360].

#### Track E position papers need a falsifiable claim and at least one measurement run; Track H prototypes need two variants, a pre-fixed metric, real users, a cost table and a business memo.

The FAQ requires a falsifiable claim and at least one measurement (audit, replication or small survey) for Track E, excluding a literature review alone, and specifies product-experiment elements for Track H with minimal consented user data [P360][P361].



## C0119 · Level 0 · 5 entities

### Sentence-Level Hallucination Detection: Research Questions on Warning Signals

The course guide lists open research questions, including sentence-level hallucination detection and warning. One question asks which signal warns earliest at a fixed false-alarm rate.

#### Signal comparison for early hallucination warning

A research question asks which signal—retrieval disagreement, self-consistency, or entropy—warns earliest at a fixed false-alarm rate for sentence-level hallucination detection and warning [P223].

#### Fixed false-alarm rate as the comparison condition

The signal comparison is posed under a fixed false-alarm rate, so the question concerns earliest warning subject to that constraint [P223].



## C0120 · Level 0 · 2 entities

### NLP Course Project Research Questions: EQ, Multi-Turn, and Memory Compression

The guide lists open research questions for NLP course projects, including whether models detect a scripted user's hidden emotional state in EQ and multi-turn settings, and what is lost first in memory compression during long conversations. It also notes evaluation and robustness questions applicable to systems on the page.

#### EQ and multi-turn question: hidden emotional state detection

The guide proposes a scripted user with a hidden emotional state and asks whether the model notices it and whether noticing changes its answers [P202].

#### Memory compression question: facts versus commitments

For memory compression in long conversations, the guide asks what is lost first: facts or commitments [P202].

#### Evaluation question: cross-modality failure consistency

The evaluation question asks whether the same model fails the same item when it is spoken or shown in a photo, framed as speech and vision versions of a text failure [P202].

#### Robustness question: controlled input perturbations

Robustness under controlled input perturbations (typos, paraphrase, language mixing) is posed for any system on this page [P202].



## C0121 · Level 0 · 5 entities

### Community Report: Feedback Type Comparison in the NLP Course Project Track

This track's research questions compare feedback kinds—error text, test results, rendered evidence, and profiler trace—and ask which yields the largest gain per extra call. They also probe staged planning versus a direct build agent, revision from measured constraint violations versus "failed," and transfer under sealed evaluation.

#### Feedback kinds are compared for gain per extra call.

The track asks which kind of feedback matters—error text, test results, rendered evidence, or a profiler trace—and which gives the largest gain per extra call [P032].

#### Staged planning is tested against a direct build agent.

A research question asks whether staged planning (plan, then build, then replay and repair) beats a direct build agent on executable realization, not just on code volume [P032].

#### Revision quality depends on violation detail.

The track asks whether an agent can revise a mechanism more successfully when it sees measured constraint violations than when it only sees "failed" [P032].

#### Sealed evaluation tests transfer versus overfitting.

Under a sealed evaluation, the track asks whether iterative revision that keeps successful changes transfers to hidden data or overfits the visible split [P032].



## C0122 · Level 0 · 77 entities

### Course Project Guide: C14 Physics Experiment, F2/F7 Serving, F8 On-Device, and Reproducibility Requirements

The guide describes a language-controlled 3D physics experiment (C14), serving tracks on mixed short/long workloads (F2) and prefix-cache reuse for agents (F7), an on-device benchmark (F8), plus a shared measurement protocol and reproducibility checklist. Each track specifies comparisons, metrics, and deliverables.

#### C14 asks learners to compare prompt-only interpretation against typed commands with trace-grounded explanation on paraphrased requests.

C14 teaches launch speed and angle effects on projectile range in one scene (sphere, ground plane, trajectory trace); learners predict, run, compare, and the comparison is prompt-only vs typed commands + trace-grounded explanation on paraphrased requests, measuring valid commands, single-variable experiments, explanation accuracy on unseen settings, and a transfer question [P154]. Deliverables are one scene, runnable experiment scripts, and a paraphrase evaluation set [P154]; starting points include Web VPython (GlowScript) or three.js with a hand-written integrator, with asset sources and lesson assumptions in the README [P155].

#### F2 replays a mixed short/long workload on one model and GPU, varying batched-token budget and scheduler knobs.

F2 compares scheduler settings on the same arrival trace, measuring median and p95 time to first token, inter-token latency, and throughput by request class [P261]. It delivers a replay script and a note on which settings meet a stated latency target at each request rate [P261]; the track's research question asks which batched-token budget meets a stated time-to-first-token target at each request rate for a mixed short/long workload [P257].

#### F7 measures prefix caching and context layout savings in agent trace replay, including latency under concurrency.

F7 compares caching on/off and two context layouts (stable system prompt first, tool results last) on the same replayed traces, measuring cache hit rate, prefill tokens, time to first token, and throughput [P272]. It delivers the replay and a layout recommendation [P272].

#### F8 frames the on-device task as a protocol with a fixed task set and measurement script, not a demo.

F8's research question is which runtime, quantization, context length, and speculative-decoding setting meets a stated latency target on your device, and what each costs in accuracy and battery [P273]. A fixed task set (50 prompts: QA, summarisation, a tool call, one image) and a fixed measurement script make numbers comparable across teams [P273]; comparisons cover runtimes, quantization levels, and drafting, measuring time to first token, decode tokens per second, peak memory, energy per 100 tokens, accuracy, and thermal throttling over a 10-minute run [P274].

#### A shared measurement protocol and reproducibility checklist apply across tracks.

The protocol says warm up, synchronize, repeat; report median and 95th percentile; pin the GPU clock or report its state; log driver, CUDA and library versions; compare against eager PyTorch and a compiled baseline where supported; record power with nvidia-smi if reporting energy; keep the replay script in the repository [P256]. The checklist requires a public GitHub repository with a README stating the question and headline number, environment file and exact model versions, evaluation inputs or a download script plus a frozen held-out split, commands reproducing the main table, and the replay script for trace-based metrics [P358]; reports are made public after the poster session unless the teaching team is told, and later release requires course acknowledgement [P363][P364].



## C0123 · Level 0 · 9 entities

### Pokémon TCG AI Battle Challenge Playground Competition Guide Report

The Pokémon TCG AI Battle Challenge Playground competition opens January 1 and finals January 8, 2027, using the simulator SDK to compare a heuristic policy with one that searches over legal actions. Participants report win rate against fixed opponents and time per move, and must verify execution restrictions before designing around a hosted model.

#### Competition dates and task focus

The Pokémon TCG AI Battle Challenge Playground competition has open entry Jan. 1 and final Jan. 8, 2027, and asks participants to use the simulator SDK to compare a heuristic policy with one that searches over legal actions [P292].

#### Required reporting metrics

Participants report win rate against fixed opponents and time per move [P292].

#### Execution restrictions must be verified

Execution restrictions should be verified before designing around a hosted model [P292].



## C0124 · Level 0 · 65 entities

### A3 Machine-Design Iteration and Experiment-Design Rules

Brief A3 asks an agent to design a parameterized mechanism and revise it from simulator or checker measurements, while the experiment-design guidance fixes budgets, held-out splits, seeds and replayability. BuildArena S02 is an option only for teams with a working prototype by Nov. 14.

#### A3 scope: one mechanism family, one checker, one replay

The agent receives a parameterized gear pair or linkage plus a brief (motion ratio, clearance, size limit), proposes dimensions, runs a simulator or independent kinematic checker, and revises from measurements; the project stays to one mechanism family, one checker, and one replay showing initial failure and revised design [P041]. Comparisons listed are one-shot design, independent designs at the same generation budget, a parameter sweep, and the revise-from-measurements loop, with feasible-design rate, objective error, and calls or time to first feasible design measured on unseen briefs [P042].

#### Matched budget and held-out discipline

Matched budget means the same number of calls, tokens, simulator evaluations or training tokens per condition, with wall-clock reported separately [P354]; for agents this means fixing model calls, tokens, simulator evaluations or wall-clock time across conditions, reporting runtime separately, and storing the full generation trace for replay [P031]. A held-out split frozen in week 1 and at least two seeds for stochastic elements with reported spread are required, and a negative result is kept as error analysis [P354].

#### Experiment-design reporting requirements

Reports should begin with one working baseline and one measurable outcome, compare on the same held-out tasks, and report interpretation variables including model version, prompts, training tokens, time limits, hardware and API spend [P353]. At least one comparison must isolate the main change with everything else fixed, both a success and a failure must be shown with explanation, and a table of three numbers with seeds and a replay script is preferred [P353].

#### BuildArena S02 eligibility and deliverables

BuildArena S02: Human–AI Engineering Challenge closes Nov. 14, 2026 AOE and is only for teams with a working prototype; it compares agent-only design against natural-language copilot guidance in a physics simulator and requires a controller, telemetry and an interaction transcript (brief A3) [P291]. Brief A3 lists BuildArena S02 as a starting point if the prototype is ready by Nov. 14 [P042].

#### Pitfalls to avoid in 3D-world work

Recurring pitfalls include a beautiful scene with no held-out test, a single long play session reported as "it works", the acting model also grading the answers, latency reported without the hardware, and comparing an LLM NPC to a scripted one on tasks the script was never written for; the guidance is to keep the environment small, the test set fixed, and the checker independent [P143].



## C0125 · Level 0 · 7 entities

### F6 Edge Real-Time Pipeline: Small Models Under Memory and Latency Constraints

The F6 track asks participants to run a small model (ASR + LLM, or a VLM) on a laptop or phone under a stated memory budget and latency target. Its research question concerns what to drop (precision, context, model size) and what it costs.

#### F6 targets a small model (ASR + LLM, or a VLM) deployed on a laptop or phone.

The F6 edge real-time pipeline is defined as running a small model (ASR + LLM, or a VLM) on a laptop or phone [P267].

#### F6 imposes a stated memory budget and latency target.

The pipeline must operate under a stated memory budget and latency target [P267].

#### F6's research question concerns what to drop and its cost.

The research question is what to drop (precision, context, model size) and what it costs [P267].



## C0126 · Level 0 · 3 entities

### On-Device LLM Throughput Figures and F8 Protocol Verification

The guide lists on-device token-per-second figures for Gemma 4 E2B on iPhone 17 Pro and M5 Max configurations, but states these numbers are quoted from posts and must be reproduced with the F8 protocol before citing. It also points to evolutionary optimisation and RSI resources, noting the sealed test is the whole method.

#### On-device throughput numbers are reported for Gemma 4 E2B and M5 Max.

Gemma 4 E2B on iPhone 17 Pro is listed at about 40 tok/s with MLX; M5 Max runs dense 27B at 23 tok/s and MoE 122B at 65 tok/s [P280].

#### Quoted numbers require F8 protocol reproduction before citation.

The passage states numbers are quoted from posts and must be reproduced with the F8 protocol before citing them [P280].

#### A reality-check framing accompanies the tokens-per-second metric.

The guide quotes 'watch the tokens per second: that number is your reality check' alongside the on-device figures [P280].

#### Evolutionary optimisation and RSI resources are listed, with a reward-hacking addendum noted.

OpenEvolve, ShinkaEvolve, AI CUDA Engineer (with a reward-hacking addendum), RSI-Exam, and auto-nanoGPT are listed; the sealed test is described as the whole method, since without it the loop optimises your evaluator [P280].

#### Course material references are provided.

Lecture 11 on Efficiency in LLMs, the GPU MODE lecture series, and vLLM docs are cited as course material [P280].



## C0127 · Level 0 · 72 entities

### Fall 2026 Agent and Weight-Editing Project Briefs: A4, B4, and A8

The guide assigns A4 (a minimal recovery-mechanism agent adapted from Stanford CS329Z), B4 (weight-space programming), and A8 (program search vs. direct prediction on ARC, plus ARC-AGI-3 memory) as Fall 2026 team projects. Each specifies comparisons, metrics, and deliverables drawn from the listed starting materials.

#### A4 builds a framework-free company assistant and compares recovery strategies under controlled failures.

A4 follows CS329Z HW1: a chat-completion call and self-written code, one or two tools, evaluated on tasks with controlled transient failures (timeouts, rate limits) and invalid arguments. It compares plain retry, typed error feedback, and a bounded repair policy at the same tool-call and model budget, measuring recovery rate, cost per successful task, and side effects such as unwanted writes or duplicate actions; deliverables are the harness, replay logs, and a table of failure classes [P043]. Starting points include CS329Z lecture 6, Building effective agents, MCP for tool definitions, and DSPy once the plain version works [P044]. CS329Z's HW1 is described as a company assistant with no framework, 'just a chat-completion call and code you write yourself' [P336].

#### B4 tests checkpoint editing against baselines with held-out success, retention, and edit size.

B4 compares the proposed patch against the original checkpoint and a random edit matched for parameter count and norm, adding a simple task-specific repair baseline when one exists. It measures held-out task success, retention on unaffected cases, edit size, and results across seeds, logging every forward pass used during editing. The deliverable is one reproducible patch experiment on one model family (a tiny MLP or policy first; a small LM checkpoint is a stretch goal) with the exact tensor diff, scheduled Week 1 tiny model with a reproducible failure, Week 2 editing protocol with budget and dev set, Week 3 baselines, seeds, retention, Week 4 stretch small LM and write-up [P076]. The cited work reports editing 0.016% of Qwen3.5-0.8B weights with 50 forward passes lifting MATH-500 from 7.9% to 48.1%, but gave no gain on Gemma 3 270M [P075].

#### A8 compares ARC-AGI-2 prediction approaches or ARC-AGI-3 memory designs.

A8 notes the 2026 ARC Prize prediction tracks closed on Nov. 2 but public tasks remain. It offers either comparing direct grid prediction with executable program search on ARC-AGI-2, or testing how memory design affects progress in public ARC-AGI-3 interactive environments. The search budget must be allocated across tasks and reported; comparisons are direct prediction, program search, and search with a verifier at a matched call budget, or flat vs. summarised vs. retrieval memory in ARC-AGI-3. Metrics are tasks solved, calls per solved task, and failure categories; deliverables are the harness and per-task logs [P049].

#### The Fall 2026 Tsinghua edition frames related assignments and team logistics.

The Fall 2026 edition (as reported) spans 16 weeks from base models through scaling, synthetic data, preference and RL, agents, and continual learning, with assignments from a hand-written tokenizer and Transformer to a 0.1B model, a Triton attention kernel, scaling-law fitting, a LoRA/QLoRA/adapter comparison, and a long-horizon self-evaluating agent; teams are 2–3 with a NeurIPS-format English report and a live demo in week 16 [P338]. A separate listing repeats the tokenizer, 0.1B model, Triton kernel, scaling-law, LoRA/QLoRA/adapter, and long-horizon agent items and names B1, B2, B9, F1, and A5 as briefs [P100].



## C0128 · Level 0 · 5 entities

### Real Needs as a Basis for Honest Evaluation in the NLP Course Project

The guide presents real needs near students as examples that make evaluations honest. It lists a relative with diabetes needing out-of-hospital management, a friend with a visual impairment, and a family shop needing a seller agent.

#### Real needs are framed as the source of honest evaluations.

The passage states that real needs make honest evaluations, tying the listed needs to evaluation honesty [P018].

#### Three concrete example needs are given.

The examples are a relative with diabetes needing out-of-hospital management, a friend with a visual impairment, and a family shop needing a seller agent [P018].



## C0129 · Level 0 · 4 entities

### B5 Mechanistic Interpretability Project: Causal Testing of SAE Features

The B5 project asks whether SAE features have consistent causal effects, using released Gemma Scope sparse autoencoders to study one behaviour such as copying a repeated sequence. It requires selecting features from activation examples on development prompts and intervening on held-out prompts.

#### Causal test across templates

The project's central question is whether an explanation that looks right on examples survives a causal test across templates [P077].

#### Intervention comparisons

The design compares feature intervention against no-op, random features at matched magnitude, and a simple neuron baseline [P077].

#### Measurements and deliverables

It measures change in target-token log odds, effects on unrelated prompts, and results by template, and delivers the intervention pipeline, feature lists, and per-template results [P077].

#### Two SAE widths only after pipeline works

Two SAE widths at comparable sparsity are compared only after the pipeline works [P077].



## C0130 · Level 0 · 2 entities

### NLP Course Project Research Questions on Text Provenance and LLM Verification

The guide lists research questions covering prompt-injection defenses, separability of human-written versus LLM-generated and LLM-refined texts, relay API model identification, and faithfulness of AI-written scientific statements. It also asks how often an LLM verifier accepts unsupported success claims and whether that bias depends on the claim's author.

#### Text-origin separability and feature robustness are posed as open research questions.

The guide asks how separable human-written, LLM-generated and LLM-refined texts are, and which features survive a change of generator [P179].

#### Model identification behind a relay API is framed as a question about query budget.

It asks whether, with a few hundred queries, one can tell which model or mixture of models a relay API is really serving behind its advertised name [P179].

#### Verifier bias toward unsupported success claims is queried by claim authorship.

The guide asks how often an LLM verifier accepts an unsupported success claim and whether the bias depends on who wrote the claim [P179].

#### Prompt-injection defense effectiveness is framed around both attack reduction and legitimate-task preservation.

It asks whether combined defenses (input sanitization + sandbox + policy model) reduce prompt-injection success in a web agent without blocking legitimate tasks [P179].

#### Faithfulness of AI-written scientific statements to cited evidence is an explicit question.

The guide asks whether a system can tell whether an AI-written scientific statement faithfully reflects the evidence it cites [P179].



## C0131 · Level 0 · 2 entities

### Community Report: Few Hundred Queries and Relay API Model Identification in NLP Project Guide

The guide lists a research question about using a few hundred queries to identify which model or mixture of models a relay API actually serves behind its advertised name. It also lists other research questions on defenses, text separability, scientific faithfulness, and verifier bias.

#### Model identification behind a relay API is framed as a research question using a few hundred queries.

The guide asks whether, with a few hundred queries, one can tell which model or which mixture of models a relay API is really serving behind the name it advertises [P179].

#### The model-identification question is one of several listed research questions, not a stated requirement or result.

It appears in a research-questions list alongside questions on combined defenses, text separability, scientific faithfulness, and verifier bias [P179].



## C0132 · Level 0 · 2 entities

### Inference Efficiency Track: Fix Workload and Measurement Protocol Before Comparing Methods

The inference efficiency, serving, on-device and GPU kernels track studies systems trade-offs such as kernel generation with feedback, mixed short/long request scheduling, quantization, speculative decoding, or edge deployment. Projects must fix the workload and measurement protocol before comparing methods and report latency distributions rather than averages.

#### Fix workload and measurement protocol before comparing methods

The guide instructs projects to fix the workload and the measurement protocol before comparing methods [P254].

#### Report latency distributions, not averages

Reporting should use latency distributions rather than averages [P254].

#### Check correctness on fresh inputs

Correctness must be checked on fresh inputs, since a fast wrong kernel is described as the most common result in this area [P254].

#### KernelBench-Verified paper is required reading

The KernelBench-Verified paper is required reading on why reported speedups often evaporate [P254].

#### Track studies a systems trade-off across listed directions

Projects in this track study a systems trade-off, with examples including kernel generation with feedback, scheduling short and long requests together, quantization, speculative decoding, or edge deployment [P254].



## C0133 · Level 0 · 6 entities

### FlagOS/IEEE LLM Operator Optimization Competition Listing

A ML Contests listing describes a FlagOS / IEEE competition on optimizing LLM operators and inference across AI chips, paired with brief F1. The listing shows a closing date of Nov. 15, 2026, and directs readers to confirm the date and rules on the organizer page.

#### The competition focuses on LLM operator and inference optimization across AI chips.

The listing describes the FlagOS / IEEE competition as covering operator and inference optimization across hardware, and notes it pairs with brief F1 [P293].

#### The listing gives a closing date of Nov. 15, 2026, subject to confirmation.

The ML Contests listing verifies the competition as closing Nov. 15, 2026, while instructing readers to confirm the date and rules on the organizer page [P293].



## C0134 · Level 0 · 3 entities

### ARC-AGI-2 Program Search and ARC-AGI-3 Memory Design Project Options

This guide section describes an A8 project offering two comparison directions: direct grid prediction versus executable program search on ARC-AGI-2, or memory design effects on agent progress in public ARC-AGI-3 interactive environments. It specifies matched call budgets, memory variants, metrics, and deliverables.

#### Two project directions are proposed: program search on ARC-AGI-2 or memory design in ARC-AGI-3.

The section frames the work as comparing direct grid prediction with executable program search on ARC-AGI-2, or testing how an agent's memory design affects progress in the public ARC-AGI-3 interactive environments [P049].

#### Search comparisons must use a matched call budget and report budget allocation.

It asks to compare direct prediction, program search, and search with a verifier at a matched call budget, and to allocate the search budget across tasks and report it [P049].

#### Memory comparison options are flat, summarised, and retrieval memory in ARC-AGI-3.

The memory variant is stated as flat vs. summarised vs. retrieval memory in ARC-AGI-3 [P049].

#### Metrics include tasks solved, calls per solved task, and failure categories.

The guide lists measuring tasks solved, calls per solved task, and failure categories [P049].

#### Deliverables are the harness and per-task logs.

It states to deliver the harness and per-task logs [P049].



## C0135 · Level 0 · 3 entities

### Choosing a Topic for the Four-Week NLP Project

The guide advises that personal interest should drive topic selection, since four weeks is enough time to reveal whether you genuinely care about the question. It suggests picking a question you would read about on a Sunday.

#### Interest is the top priority in topic choice

The guide states that your interest matters most when selecting a topic [P019].

#### Four weeks reveals genuine interest

Four weeks is described as long enough to notice whether you care about the chosen question [P019].

#### Pick a question you would read about on a Sunday

The guide recommends choosing the question you would read about on a Sunday [P019].



## C0136 · Level 0 · 3 entities

### Typed Action Schema with Geometry Checker vs. Free-Form Scene Edits in 3D World Research

The course project guide poses research questions for 3D worlds and digital humans, including whether a typed action schema with a geometry checker reduces invalid placements and unintended edits compared with free-form scene edits. It also asks about state-aware retrieval for NPCs, camera-assistant memory, and question-guided exploration.

#### Comparison of typed action schema with geometry checker against free-form scene edits

The guide asks whether a typed action schema with a geometry checker reduces invalid placements and unintended edits compared with free-form scene edits [P109]. This is framed as a research question, not a stated result.

#### State-aware retrieval for NPCs on held-out routes and dialogues

A separate research question asks whether state-aware retrieval of approved scene facts beats a static briefing for an NPC on held-out routes and dialogues, and at what latency [P109].

#### Camera assistant memory versus long-context frames

The guide asks whether a camera assistant can answer "where did I leave my keys?" better from a timestamped memory than from frames sampled into a long context, and when it should ask which object is meant instead of guessing [P109].

#### Question-guided exploration savings and remaining failure modes

When evidence is out of view, the guide asks how many actions question-guided exploration saves over random or frontier exploration, and which failure remains: not finding, misreading, or stopping too early [P109].



## C0137 · Level 0 · 3 entities

### Research Questions on Model Failure, Rubric Judging, and Long-Context Evaluation

The guide poses research questions about where three frontier models and one open model fail on a fresh suite in a Lecture 8 area, and whether such failures survive paraphrase and translation. It also asks about rubric versus holistic judging and long-context evaluation mixing retrieval with multi-step reasoning.

#### Model failure is probed on a fresh suite in a Lecture 8 area, tested for robustness to paraphrase and translation.

The research question asks where three frontier models and one open model fail on a fresh suite in one of the Lecture 8 areas (culture, humour, logic, EQ, dialect, multi-turn), and whether the failure survives paraphrase and translation [P178].

#### Rubric judges are compared against holistic 1–10 judges and domain experts, with generated rubrics tested against hand-written ones.

The question asks whether a rubric judge agrees with domain experts more than a holistic 1–10 judge, and whether automatically generated rubrics close the gap with hand-written ones [P178].

#### Long-context evaluation combines needle retrieval with multi-step reasoning and extends to image contexts.

The question asks whether a long-context evaluation mixing "needle" retrieval with multi-step reasoning exposes failures that needle tests alone miss, and whether the same failures appear when the context is hundreds of images instead of text [P178].



## C0138 · Level 0 · 8 entities

### Weight-Space Programming: Frontier Model Checkpoint Editing

Takehi, Teoh, Zhang and Khattab (MIT CSAIL, Nov. 2026) report that a frontier model can infer behaviour from raw weights and edit them to change it. The project asks students to replicate the idea at a scale they control.

#### The reported method lets a frontier model read and edit checkpoints to change behaviour.

A frontier model can infer behaviour from raw weights and edit them to change it [P075].

#### Three reported demonstrations span game identification, car policy repair, and math improvement.

The work identifies which game a PPO policy plays from its weights, fixes a Kinetix car policy by changing 3.5% of weights, and lifts Qwen3.5-0.8B from 7.9% to 48.1% on MATH-500 by editing 0.016% of its weights with 50 forward passes [P075].

#### The method gave no gain on Gemma 3 270M.

The same method gave no gain on Gemma 3 270M [P075].

#### The project task is to replicate the idea at a scale the student controls.

The guide instructs: replicate the idea at a scale you control [P075].



## C0139 · Level 0 · 2 entities

### Frozen Manipulation Policy Robustness and Small Adaptation/Recovery Rules

The NLP course project guide lists a research question asking whether a frozen manipulation policy can be made robust to perturbations using a small adaptation or recovery rule without hurting the unperturbed case.

#### The guide poses a robustness question for a frozen manipulation policy.

It asks whether a frozen manipulation policy can be made robust to perturbations with a small adaptation or a recovery rule, without hurting the unperturbed case [P110].



## C0140 · Level 0 · 3 entities

### GameCraft-Bench Demos Website: Playable Trials and Leaderboard

The GameCraft-Bench demos website offers playable trials alongside a leaderboard of harness/model configurations. It also lets users watch how the verifier replays input traces before designing their own replay-based scoring.

#### Demos website combines playable trials with a configuration leaderboard

The GameCraft-Bench demos website is described as having playable trials and the leaderboard of harness/model configurations [P060].

#### Verifier replay is observable before designing replay-based scoring

Users can watch how the verifier replays input traces before designing their own replay-based scoring [P060].



## C0141 · Level 0 · 6 entities

### Lecture 4 Architecture and Optimizer Options for a nanoGPT Speedrun Experiment

The B10 nanoGPT speedrun experiment asks participants to implement one architecture or optimizer change at a fixed budget in a single-GPU scaled-down run and measure it properly. Lecture 4 ideas listed as options include MLA, gated linear attention, a hybrid Mamba block, nGPT normalisation, and μP scaling.

#### The experiment fixes the budget and uses a scaled-down single-GPU run.

The B10 experiment is described as one architecture or optimizer change at a fixed budget, implemented in a single-GPU scaled-down version of the run [P090].

#### Lecture 4 supplies candidate ideas, including a new one.

Participants may pick one idea or a new one from Lecture 4, with MLA, gated linear attention, a hybrid Mamba block, nGPT normalisation, and μP scaling named as options [P090].

#### Measurement is required.

The task states that the chosen change should be measured properly [P090].



## C0142 · Level 0 · 3 entities

### Community Report: Weight-Space Programming and Model-Size Results in the NLP Project Guide

The guide's record-keeping section points readers to a weight-space programming blog post with a live demo, logs and code. It also directs readers to weigh a negative result on Gemma 3 270M as carefully as a positive result on Qwen3.5-0.8B.

#### Weight-space programming is documented with a blog post, live demo, logs and code.

The guide lists a weight-space programming blog post alongside a live demo and logs and code as part of its documented-change records [P101].

#### A negative result on Gemma 3 270M should be read as carefully as a positive result on Qwen3.5-0.8B.

The guide instructs reading the negative result on Gemma 3 270M as carefully as the positive one on Qwen3.5-0.8B [P101].

#### Each record is one documented change at a fixed target, matching the discipline brief B10.

The guide states each record is one documented change at a fixed target, which is what the discipline brief B10 asks for [P101].

#### Evaluation should use held-out subjects because window-level splits leak.

The guide advises evaluating on held-out subjects and notes that window-level splits leak [P101].



## C0143 · Level 0 · 2 entities

### D3 Bonus Question: Detecting the Real Model Behind Shadow APIs

The D3 track on detecting and attributing LLM-generated text includes a bonus question about identifying which model actually serves an API endpoint. A 2026 audit found 11 of 24 relay-service endpoints failed fingerprint verification, with one sold as GPT-5 matching GLM-4-9B.

#### Bonus question asks whether a claimed model can be verified or its mixture estimated.

The D3 track poses a bonus question: given an endpoint claiming to serve model X, can you tell whether it does, or estimate the mixture behind it, such as 70% X and 30% a cheaper model [P184].

#### Relay services resell frontier-model access, and a 2026 audit found many endpoints failing verification.

Relay services (中转站, "shadow APIs") resell access to frontier models; a 2026 audit found 11 of 24 such endpoints failed fingerprint verification [P184].

#### One endpoint sold as GPT-5 matched GLM-4-9B.

Among the audited endpoints, one sold as GPT-5 matched GLM-4-9B [P184].



## C0144 · Level 0 · 3 entities

### Global South Sources Track: Research Questions on Model Answers and Retrieval Intervention

This track asks which of a model's answers would change if it were trained or retrieved on Global South sources, and whether this can be shown with a small retrieval intervention. It also asks, for literature-based position papers, which claims rest on replicated evidence versus a single study.

#### Core question on Global South sources and model answers

The track asks which of a model's answers would change if it were trained or retrieved on sources from the Global South, and whether this can be shown with a small retrieval intervention [P235].

#### Secondary question on claims in position papers

When a position paper argues from the literature, the track asks which claims are supported by replicated evidence and which rest on a single study [P235].



## C0145 · Level 0 · 7 entities

### Common Evaluation Pitfalls in NLP Course Projects

The guide lists recurring evaluation pitfalls seen every year in NLP course projects, including self-judging models, missing human baselines, and untested abstention. It also recommends a hand audit of a sample with its size reported.

#### Same model generates and judges

A recurring pitfall is that the same model generates and judges, which undermines the evaluation [P203].

#### No human baseline makes 'hard' meaningless

Without a human baseline, calling items 'hard' means nothing [P203].

#### Abstention never tested

Because there are no unanswerable questions, abstention is never tested [P203].

#### Contamination from copied benchmark items

Items copied from an existing benchmark mean contamination can explain the result [P203].

#### Rubric without inter-rater agreement; hand audit

A rubric with twenty criteria and no inter-rater agreement is flagged, and the guide advises auditing a sample by hand and stating how big it was [P203].



## C0146 · Level 0 · 2 entities

### Interruption Logging and Resumption Designs in Long-Running Assistants

The guide lists a research question about how users interrupt a task, proposing to log interruption points in a long-running assistant and test two resumption designs [P172]. It appears among other open research questions rather than as a stated requirement.

#### Interruption behavior is framed as an open research question

The guide poses 'How users interrupt a task' as a research question, with the proposed approach of logging interruption points in a long-running assistant and testing two resumption designs [P172].

#### The interruption question is one of several listed research directions

The interruption item sits alongside other research questions such as grounded report writing, 3D editor ambiguity, and persona simulation, indicating it is an option among open questions rather than a mandated task [P172].



## C0147 · Level 0 · 3 entities

### Human Studies Optional for Strong Reports in Generative AI Education Briefs

For the Part 2 generative AI education briefs (C11–C20), human studies are welcome but optional, and a scripted evaluation with a transfer quiz suffices for a strong report. Lecture 8 extends audiences beyond the classroom, and new this term is a lecture series generated from one source with narration and a recurring host.

#### Human studies are optional, not required, for a strong report

The guide states human studies are welcome but optional, and that a scripted evaluation with a transfer quiz is enough for a strong report [P145].

#### Lecture 8 covers audiences beyond the classroom

Lecture 8 adds audiences beyond the classroom—young children, special groups, and specific professions and majors—served by a content pipeline reusable by design and curated by hand (brief C19) [P145].

#### New this term: a generated lecture series

New this term is a whole lecture series generated from one source, with narration and a recurring host (C20) [P145].



## C0148 · Level 0 · 6 entities

### Common Pitfalls in NLP Education and Interaction Projects

The guide lists recurring pitfalls in education and interaction research, including measuring engagement instead of learning and lacking fidelity checks. It also advises keeping artifacts small and comparisons sharp.

#### Engagement metrics are not learning measures

The guide identifies measuring "engagement" or "likes" instead of learning as a pitfall seen every year [P173].

#### Missing fidelity checks undermine video artifacts

Reporting a beautiful video with no fidelity check against the source is listed as a recurring pitfall [P173].

#### No transfer task means no evidence of learning

The guide states that without a transfer task, there is no evidence of learning [P173].

#### Human studies face a size dilemma

Human studies are described as too small to say anything and too large to finish [P173].

#### Keep artifacts small and comparisons sharp

The guide advises keeping the artifact small and the comparison sharp [P173].



## C0149 · Level 0 · 5 entities

### NeurIPS 2026 Smart Buildings Challenge: HVAC Controller Comparison Details

The NeurIPS 2026 Smart Buildings Challenge opens entry on January 3 and has a final deadline of January 15, 2027. Participants compare a fixed HVAC controller with a learned or model-assisted policy in simulation, measuring comfort, energy cost and emissions on held-out scenarios.

#### Task is an HVAC controller comparison in simulation

The challenge asks participants to compare a fixed HVAC controller with a learned or model-assisted policy in simulation [P293].

#### Evaluation metrics are comfort, energy cost and emissions

Performance is measured on comfort, energy cost and emissions on held-out scenarios [P293].

#### Submission format and runtime constraint

The competition uses offline notebooks with a nine-hour limit [P293].

#### Key dates for entry and final submission

Entry opens January 3, and the final deadline is January 15, 2027 [P293].



## C0150 · Level 0 · 5 entities

### Tang Jie 2024 Advanced Machine Learning Archive: Homework Overview

The Tsinghua 高级机器学习 (Advanced Machine Learning) Tang Jie 2024 archive lists three homework assignments: HW1 reproduce GLM-4-9B basics, HW2 fine-tuning + RAG, and HW3 visual LLMs. The same passage also points to external watch/read/play resources, including Stanford CS336 Lecture 1 and CS25 V6.

#### Tang Jie 2024 archive homework sequence

The Tsinghua 高级机器学习 (Advanced Machine Learning) Tang Jie 2024 archive specifies HW1 reproduce GLM-4-9B basics, HW2 fine-tuning + RAG, and HW3 visual LLMs [P099].

#### External viewing resources listed

The passage lists Stanford CS336 (Spring 2026) Lecture 1: Overview and Tokenization with Chinese subtitles on Bilibili and cs336-blog notes, plus Stanford CS25 V6: The Ultra-Scale Talk on scaling training to thousands of GPUs [P099].

#### Caution before claiming multi-GPU runs

The guide states to watch the CS25 V6 ultra-scale talk before claiming a multi-GPU run [P099].



## C0151 · Level 0 · 4 entities

### Multimodal Accessibility Feature Benefit Research Question in NLP Course Track

This track's research questions include whether an accessibility feature built on a multimodal model helps its intended users on tasks they chose. The listed example features are image description, speech for dysarthric users, and sign-language glossing.

#### The track asks whether a multimodal accessibility feature benefits its intended users on user-chosen tasks.

The research question concerns whether an accessibility feature built on a multimodal model helps the intended users on tasks they chose [P234]. The parenthetical examples given are image description, speech for dysarthric users, and sign-language glossing [P234].

#### The benefit question is framed around intended users and tasks they selected, not general performance.

The question specifies helping the intended users on tasks they chose, rather than measuring benefit on arbitrary tasks [P234].



## C0152 · Level 0 · 3 entities

### RSI-Exam: Iterative Revision vs. Independent Attempts Under a Resource Cap

RSI-Exam is a project track that gives an agent a task, a visible development split, and an "autoresearch protocol" for looping through experiments and recording every version, with the artifact scored once on hidden data in a sealed verifier container [P045]. The track asks for a comparison of independent attempts against iterative revision that retains successful changes, under a resource cap [P045].

#### Comparison focus: independent attempts versus iterative revision retaining successful changes

The track calls for comparing independent attempts with iterative revision that retains successful changes, all under a resource cap [P045].

#### Sealed single scoring on hidden data

The artifact, whether a method or a harness driving a frozen model, is scored once on hidden data in a sealed verifier container [P045].

#### Required measurements and deliverables

The track asks to measure development versus held-out gain (the overfitting gap), cost, and at least one failure trace, and to deliver the task bundle, a repeatable comparison, and the revision history [P045].

#### Clean-environment execution and task options

Each frozen artifact should run in a clean environment, and the task may be one public task with a grader or a small task of the student's own definition [P045].



## C0153 · Level 0 · 13 entities

### NLPCC 2026 Shared Task 10: Tracks, Systems, and Metrics

NLPCC 2026 Shared Task 10 evaluates whether AI-generated statements faithfully reflect the scientific evidence they summarize or cite. It has two tracks: claim-level faithfulness to experimental results (Track 1) and citation-level faithfulness (Track 2).

#### Two tracks define the faithfulness focus

Track 1 concerns claim-level faithfulness to experimental results, while Track 2 concerns citation-level faithfulness [P187].

#### Three comparison systems are proposed

The guide suggests comparing a zero-shot judge, a judge with retrieved evidence spans, and a fine-tuned classifier [P187].

#### Metrics differ by track

Track 1 uses sentence macro-F1 and paragraph exact match; Track 2 uses label macro-F1 and Joint@3 [P187].

#### Deliverables include system and error analysis

Participants deliver the system and an error analysis by claim type [P187].

#### Data and metrics are public with local comparison

The data and metrics are public, and the task can be run locally with your own comparison [P187].



## C0154 · Level 0 · 2 entities

### Language + Pointer for Ambiguity Resolution in a 3D Editor

The guide lists a research question comparing language-only input against language plus pointer for the same ambiguous commands in a 3D editor. It appears among additional research questions on education and interaction.

#### Compare language-only with language + pointer on identical ambiguous 3D editor commands.

The guide proposes this comparison as a research question for pointing to resolve ambiguity in a 3D editor [P172].

#### The pointer comparison is framed as a research question, not a stated result.

It is listed under 'More research questions: education & interaction' rather than reported as a finding [P172].



## C0155 · Level 0 · 4 entities

### Robustness Under Controlled Input Perturbations in NLP Course Project Guide

The guide lists robustness under controlled input perturbations—typos, paraphrase, and language mixing—as a research question applicable to any system on the page. It also poses further evaluation questions, including speech/vision versions of text failures, emotional-state detection in multi-turn settings, memory compression, and risk/benefit/disclosure design.

#### Robustness testing covers typos, paraphrase, and language mixing for any system on the page.

The guide specifies robustness under controlled input perturbations (typos, paraphrase, language mixing) for any system on this page [P202].

#### A proposed evaluation question asks whether the same model fails the same item when presented as speech or as a photo.

The guide asks whether the same model fails the same item when it is spoken or shown in a photo, framed as speech and vision versions of a text failure [P202].

#### A proposed multi-turn question involves a scripted user with a hidden emotional state and whether the model notices and whether noticing changes answers.

The guide describes a scripted user with a hidden emotional state and asks whether the model notices and whether noticing changes its answers [P202].

#### A proposed memory-compression question asks what is lost first in long conversations: facts or commitments.

The guide asks, for memory compression in long conversations, what is lost first, facts or commitments [P202].

#### A proposed regulated-application question concerns what the interface must say and whether saying it changes user behaviour.

The guide frames risk, benefit and disclosure design in a regulated application as what the interface must say and whether saying it changes user behaviour [P202].



## C0156 · Level 0 · 5 entities

### B12 Project Guide: Teaching an LLM a New Modality via a Small Adapter

Project B12 asks students to teach an LLM a new modality (speech, bio-signals, or time series) using a small adapter, following the recipe described in Lecture 8 (Topic 8) and Lecture 10. Students pick one signal type and one task family and ask how time should enter the model.

#### The project recipe combines a modality encoder, a small projector or cross-attention adapter, and a mostly frozen LLM.

Lecture 8 (Topic 8) and Lecture 10 describe this recipe as a modality encoder, a small projector or cross-attention adapter, and an LLM that stays mostly frozen [P096].

#### Students must choose one signal type and one task family for the project.

The project asks students to pick one signal type and one task family, with examples spanning speech commands, ECG rhythm QA, EEG sleep staging, accelerometer activity, sensor logs, and stock or weather series [P096].

#### The project's guiding question concerns how time should enter the model.

After selecting a signal type and task family, the project asks how time should enter the model [P096].

#### Cited prior work includes Soundwave and OpenTSLM.

The lab's Soundwave reached Qwen2-Audio quality on speech tasks with one-fiftieth of the data by adding a CTC alignment loss and better data engineering, and OpenTSLM (Stanford, 2025) made 1B models reason over ECG, sleep and activity time series, beating GPT-4o on those tasks [P096].



## C0157 · Level 0 · 4 entities

### Literature Survey Pipeline Research Questions in NLP Course Track

This track poses four research questions, including one comparing which literature survey pipeline stage removes the most fabricated citations per unit of cost. The comparison covers retrieval, outlining, and a post-hoc checker.

#### The track asks which literature survey pipeline stage removes the most fabricated citations per unit of cost.

The question explicitly frames retrieval, outlining, and a post-hoc checker as the stages to compare on fabricated-citation removal per unit of cost [P033].

#### The comparison is posed as a research question, not a stated result.

The passage lists this under 'Research questions this track asks,' so no outcome or ranking is reported [P033].

#### The track also asks about test-time scaling, tool-call recovery, and packaged skills.

These are separate research questions in the same track: reachable quality–latency–cost frontier with test-time scaling alone, best recovery policy per unit cost, and whether a packaged skill's gain survives a change of agent or model [P033].



## C0158 · Level 0 · 9 entities

### Poster and Presentation Assessment Requirements

The poster and presentation component is worth 10 points and is rated by other groups and TAs. Students must state the question, baseline, main result and one limitation, and may use a live demo or recorded replay to illustrate the result.

#### Required poster content

The poster must state the question, baseline, main result and one limitation [P024].

#### Optional result illustration

A live demo or a recorded replay can illustrate the result [P024].

#### Template and samples

Students should use the sample poster template and look at the poster samples [P024].

#### Scoring breakdown

Poster quality is scored 1, oral presentation 4, and overall assessment 5, totaling 10 points [P024].

#### Raters

The component is rated by other groups and TAs [P024].



## C0159 · Level 0 · 11 entities

### Part 1 Track: Interactive 3D Worlds, AR/VR, Embodied AI & Digital Humans (Briefs C1–C10)

This track places an LLM inside a 3D scene, game, robot simulator, or animated character and asks what the language model actually contributes. Projects end in a browser-playable demo or replay, but grading rests on the controlled comparison behind the demo [P106].

#### Track focus and the LLM contribution question

The track puts an LLM inside a 3D scene, game, robot simulator, or animated character and asks what it contributes: spatial language, memory, grounded action, or interaction [P106].

#### Deliverable and grading basis

Every project ends in something playable in a browser or watchable as a replay, but the report is graded on the controlled comparison behind the demo [P106].

#### 2026 toolchain lowers demo cost

Image-to-3D models export glTF assets that three.js loads directly, open world models produce editable scenes, and a frontier coding agent can scaffold a three.js project in an afternoon; saved time should go to evaluation [P106].

#### Three 2026 additions and named directions

The three 2026 additions are a visual personal assistant that sees what you see (brief C4), AR/VR as the interface (C9), and world models that decide in real time (C10), the direction DeepMind's Genie 4 and Meta's V-JEPA 2 point to [P107].



## C0160 · Level 0 · 3 entities

### Evaluation, Datasets, and Evidence Track Requirements

This track pairs benchmark construction with dataset and artifact creation, requiring domain-expert rubrics and auditable provenance. Every brief runs on an API model or CPU and concludes with a released artifact and a matched comparison.

#### Track combines evaluation design with dataset/artifact construction

Part 1 builds evaluations exposing specific failures of strong models (culture, humour, logic, long context, injection, machine-written text) scored with domain-expert rubrics; Part 2 builds datasets, provenance-bearing corpora, auditable evidence chains, and AI-constructed corpora checked by a verifier [P174].

#### All briefs share compute and deliverable constraints

Every brief in this track runs on an API model or a CPU, and every one ends with a released artifact and a matched comparison [P174].



## C0161 · Level 0 · 5 entities

### Math Explanation Video Storyboard Comparison (C12)

C12 asks students to produce a math explanation video teaching one concept, such as why a secant slope approaches the tangent slope, using a single curve, two movable points and a line. The variable is the storyboard: unconstrained versus structured so each narrated step links to an equation and a visual event.

#### The comparison holds graphics and running time constant while varying only the storyboard.

The guide specifies comparing unconstrained storyboard against structured storyboard, rendered with the same graphics and comparable running time [P152].

#### Three measures are named for the comparison.

It lists measuring mathematical errors, narration–diagram mismatches (timestamped), and a transfer question on a new graph [P152].

#### Deliverables are two short videos, an editable storyboard, and a scoring rubric.

The passage states the deliverables as two short videos, an editable storyboard, and the scoring rubric [P152].

#### Suggested starting tools are Manim Community, Motion Canvas, and CosyVoice 3 for narration.

The guide offers these as a starting point: Manim Community · Motion Canvas · CosyVoice 3 for narration [P152].



## C0162 · Level 0 · 3 entities

### Pitfalls and Required Deliverables for the NLP Course Project

The guide lists recurring annual pitfalls, including pitch decks instead of measurements, non-returning 'users' who are friends of the team, chatbot wrappers lacking a moat or cost table, uncaught agent promises to customers, and collecting personal data without consent. It directs teams to ship to twenty real users, measure retention and cost, and write the memo a sceptical investor would want.

#### Avoid substituting a pitch deck for actual measurement.

The pitfalls section names 'A pitch deck instead of a measurement' as a recurring problem [P331].

#### Avoid counting the team's friends as users.

It flags '"Users" who are the team's friends and never return' as a pitfall [P331].

#### Avoid a chatbot wrapper with no moat and no cost table.

The guide lists 'A chatbot wrapper with no moat and no cost table' among the pitfalls [P331].

#### Avoid uncaught agent promises and collecting personal data without consent.

It cites 'Promises to customers that an agent made and nobody caught' and 'Collecting personal data without consent' as pitfalls [P331].

#### Ship to twenty real users, measure retention and cost, and write a sceptical investor memo.

The guide instructs teams to 'Ship to twenty real users, measure retention and cost, and write the memo a sceptical investor would want' [P331].



## C0163 · Level 0 · 3 entities

### H4 AI for Expertise Training: Build a Skill Trainer and Measure Human Transfer

The H4 track on AI for expertise training covers simulated patients, interview coaches, and exam examiners, with medical students, job seekers, and law students as example practice groups. The proposed task is to build a trainer for one skill with a teaching partner and measure transfer to a human assessor, not just simulator scores.

#### H4 examples span simulated patients, interview coaches, and exam examiners

The H4 track is described as covering simulated patients, interview coaches, and exam examiners, with medical students practising on simulated patients, job seekers practising interviews, and law students practising moots [P319].

#### Task proposal: build a one-skill trainer with a teaching partner

The guide proposes building the trainer for one skill with a partner who teaches it, giving a clinical teacher, a career centre, or a debate coach as examples [P319].

#### Evaluation must measure transfer to a human assessor, not only simulator scores

The task specifies measuring transfer to a human assessor, not just scores inside the simulator [P319].



## C0164 · Level 0 · 2 entities

### Multi-GPU Run Prerequisite: Stanford CS25 V6 Ultra-Scale Talk

The guide lists the Stanford CS25 V6: The Ultra-Scale Talk, covering scaling training to thousands of GPUs, among watch/read/play resources. It states this talk should be watched before claiming a multi-GPU run.

#### Ultra-Scale Talk covers scaling training to thousands of GPUs

The Stanford CS25 V6: The Ultra-Scale Talk is described as addressing scaling training to thousands of GPUs [P099].

#### Watch the talk before claiming a multi-GPU run

The guide instructs to watch the Ultra-Scale Talk before claiming a multi-GPU run [P099].



## C0165 · Level 0 · 3 entities

### SAE Feature Causal Consistency Research Question in NLP Course Track

The track asks whether SAE features that appear interpretable on examples have a consistent causal effect across prompt templates, compared with random features and a neuron baseline [P068]. It also asks how a checkpoint patch compares with a random edit of the same size and norm [P068].

#### SAE feature causal consistency is posed as a research question, not a stated result.

The track asks whether SAE features that look interpretable on examples have a consistent causal effect across prompt templates, compared with random features and a neuron baseline [P068].

#### The comparison set for SAE features includes random features and a neuron baseline.

The question explicitly names random features and a neuron baseline as comparators for SAE features' causal consistency across prompt templates [P068].

#### A related question concerns checkpoint editing with a bounded budget and no gradients.

The track asks whether a frontier model can repair a specified failure by editing a checkpoint directly, with a bounded edit budget and no gradients [P068].

#### Patch-versus-random-edit comparison is specified by size and norm.

The track asks how the patch compares with a random edit of the same size and norm [P068].



## C0166 · Level 0 · 6 entities

### NLPCC 2026 Shared Tasks: Public Data and Metrics for Tasks 1, 6, 9, and 10

The NLPCC 2026 shared tasks official list notes that public data and metrics are provided for Task 6 (three-way LLM-text detection), Task 10 (reliability of AI-assisted scientific reporting), Task 1 (medical instructional video QA), and Task 9 (AI Scientist Benchmark). The conference is scheduled for November 2026 in Macau, with archived evaluation closed June–September 2026.

#### Public data and metrics are listed for four specific tasks

The official list states public data and metrics for Task 6 three-way LLM-text detection (brief D3), Task 10 reliability of AI-assisted scientific reporting (D4), Task 1 medical instructional video QA, and Task 9 AI Scientist Benchmark [P287].

#### Conference timing and location are specified

The conference is dated November 2026 in Macau, and archived evaluation is noted as closed June–September 2026 [P287].



## C0167 · Level 0 · 3 entities

### State-Aware Retrieval vs. Static Briefing for NPCs: Research Questions from an NLP Course Project Guide

The guide poses a research question comparing state-aware retrieval of approved scene facts against a static briefing for an NPC on held-out routes and dialogues, including a latency consideration. It also lists separate questions on camera-assistant memory, typed action schemas, and question-guided exploration.

#### The guide asks whether state-aware retrieval of approved scene facts outperforms a static briefing for an NPC on held-out routes and dialogues, and at what latency.

This comparison is framed as a research question, not a reported result, and it specifically concerns held-out routes and dialogues plus latency [P109].

#### The guide poses additional, distinct research questions beyond the NPC briefing comparison.

These cover a camera assistant answering from timestamped memory versus sampled frames and when to ask which object is meant, a typed action schema with a geometry checker versus free-form edits, and actions saved by question-guided exploration with the remaining failure among not finding, misreading, or stopping too early [P109].



## C0168 · Level 0 · 9 entities

### Product-Market Fit Signals Versus Vanity Metrics

The guide distinguishes genuine product-market fit signals from vanity metrics. It lists retention curves that flatten rather than decay to zero, organic referrals, users complaining when it breaks, and the Sean Ellis test as fit signals, while naming sign-ups, demo views, and likes as vanity metrics.

#### Retention curves that flatten rather than decay to zero indicate product-market fit.

The guide lists retention curves that flatten rather than decay to zero among product-market fit signals [P306].

#### Organic referrals and users complaining when it breaks are fit signals.

Both organic referrals and users complaining when it breaks appear in the product-market fit signals list [P306].

#### The Sean Ellis test uses a 40% threshold of 'very disappointed' responses.

The Sean Ellis test is described as 'very disappointed' if it disappeared ≥ 40% [P306].

#### Sign-ups, demo views, and likes are classified as vanity metrics.

The guide explicitly labels sign-ups, demo views, and likes as vanity metrics [P306].



## C0169 · Level 0 · 6 entities

### B8 Process Rewards for Stepwise Reasoning: Comparison Requirements

Project B8 asks teams to train or prompt a step-level verifier and use it to re-rank or guide a small reasoning model, comparing outcome-only reward with process reward at the same number of labelled or generated examples. The comparison covers outcome reward, process reward, and both under the same budget, measuring accuracy, verifier precision on held-out steps, and cost per correct answer.

#### B8 requires a step-level verifier used to re-rank or guide a small reasoning model.

The track directs teams to train or prompt a step-level verifier and use it to re-rank or guide a small reasoning model [P087].

#### The reward comparison must hold labelled or generated examples constant.

Teams are asked to compare outcome-only reward with process reward at the same number of labelled or generated examples [P087].

#### The three-way comparison must use the same budget.

The guide specifies comparing outcome reward, process reward, and both under the same budget [P087].

#### Three metrics are specified for the comparison.

Measurement covers accuracy, verifier precision on held-out steps, and cost per correct answer [P087].

#### Deliverables include the verifier, labelled steps, and the comparison.

The track requires delivering the verifier, labelled steps, and the comparison, starting from Let's Verify Step by Step and DeepSeekMath (GRPO) [P087].



## C0170 · Level 0 · 4 entities

### H5 AI Game Designer: User-Centered Text-to-Game Product Guidance

The guide frames the H5 AI game designer product around user needs rather than model capability, citing a teacher, parent, and small brand as example users. It proposes building the generator with a repair loop and testing it with ten such users.

#### Product question centers on the user, not the model

The passage states the product question is the user, not the model, and names a teacher wanting a quiz game, a parent wanting a story game for a child, and a small brand wanting a promotional mini-game in WeChat as examples [P321].

#### Build proposal: repair loop plus ten-user test

The guide proposes building the generator with a repair loop and testing it with ten such users [P321].

#### Benchmark context for agent game generation

GameCraft-Bench measures whether agents can turn a spec into a playable Godot game, and vibe-coding jams show solo builders shipping multiplayer games in a weekend [P321].



## C0171 · Level 0 · 6 entities

### Safety-Side Evaluation Topics in Part 1 Track

Part 1 of the course track covers evaluation where frontier models still fail, including rubrics and safety briefs D1–D8. It also addresses the safety side of evaluation, such as prompt injection in agents, detecting machine-written text, and verifiers that accept unearned success.

#### The track includes a safety side of evaluation.

The guide states the track also covers the safety side of evaluation [P176].

#### Safety-side topics include prompt injection in agents, detecting machine-written text, and verifiers that accept unearned success.

These three topics are listed as part of the safety side of evaluation [P176].

#### The project asks for one failure and one domain, with the smallest evaluation measuring it.

The guide instructs picking one failure and one domain and building the smallest evaluation that measures it [P176].

#### Rubrics and safety briefs D1–D8 are part of the Part 1 evaluation coverage.

The Part 1 heading names evaluation where frontier models still fail, rubrics, and safety briefs D1–D8 [P176].



## C0172 · Level 0 · 3 entities

### Persona Simulation for Pilot Studies in an NLP Course Project Guide

The guide lists persona simulation for pilot studies as a research question, asking whether simulated learners can predict which of two explanations real learners prefer, measured by agreement on a small held-out set [P172].

#### Persona simulation is framed as a pilot-study question about simulated learners predicting real learner preferences.

The passage poses whether simulated learners can predict which of two explanations real learners prefer, with agreement measured on a small held-out set [P172].

#### The proposed evaluation uses a small held-out set.

Agreement between simulated and real learner preferences is to be measured on a small held-out set [P172].



## C0173 · Level 0 · 3 entities

### C18 Class Forum Moderation Simulation: Replayable Protocol and Policy Document

Project C18 proposes simulating a class forum with LLM personas to test moderation designs (none, rule-based, or an LLM moderator with a stated policy). The contribution is a replayable protocol with metrics for civility and opinion diversity, delivering a replayable simulation and policy document.

#### C18's test bed is a simulated class forum with LLM personas, comparing three moderation designs.

The project simulates a class forum with LLM personas and tests moderation designs: none, rule-based, or an LLM moderator with a stated policy [P159].

#### The stated contribution is a replayable protocol plus clear metrics for civility and diversity of opinion.

The simulation is the test bed; the contribution is a replayable protocol and clear metrics for civility and diversity of opinion [P159].

#### Comparisons are run on the same seeded discussions, measuring toxicity, participation balance, opinion diversity, moderator interventions, and cost.

Moderation designs are compared on the same seeded discussions, measuring toxicity, participation balance, opinion diversity, moderator interventions, and cost [P159].

#### Deliverables are a replayable simulation and the policy document.

The project is to deliver a replayable simulation and the policy document [P159].

#### Suggested starting points are AI Town and generative agent simulations of 1,000 people.

The guide lists starting points: AI Town and generative agent simulations of 1,000 people [P159].



## C0174 · Level 0 · 3 entities

### Community Report: Research Questions on Global South Retrieval and Literature Claims

This track poses two research questions: one on how a model's answers would change if trained or retrieved on Global South sources, demonstrated via a small retrieval intervention, and one on distinguishing literature-supported claims backed by replicated evidence from those resting on a single study [P235].

#### Global South sourcing question

The track asks which of a model's answers would change if it were trained or retrieved on sources from the Global South, and whether this can be shown with a small retrieval intervention [P235].

#### Literature claims question

When a position paper argues from the literature, the track asks which claims are supported by replicated evidence and which rest on a single study [P235].



## C0175 · Level 0 · 11 entities

### Position-Paper Venues and Pre-Writing Guidance

The guide lists venues for position papers and advises reading two accepted position papers before writing one. It also notes that each accepted paper's title should be examined for how it states its claim.

#### Venues span ML conferences, ACL theme tracks, HCI/accessibility/audit venues, and high-profile science journals.

ICML position papers are noted since 2024 and NeurIPS position papers since 2025; ACL theme tracks are listed, as are FAccT, CHI and ASSETS for audits with people, and Science, Nature and PNAS for economics and large experiments [P250].

#### Before writing a position paper, read two accepted ones and note title claim phrasing.

The guide instructs reading two accepted position papers before writing one and noting how each states its claim in the title [P250].



## C0176 · Level 0 · 8 entities

### Pricing Models and Price Testing for AI Products

The guide's pricing section covers per seat, per usage, per outcome, and freemium models, noting AI products are shifting toward outcome and usage pricing because costs scale with use. It recommends testing a price with a real "buy" button, even with refunds, since stated willingness to pay is not a measurement.

#### AI products are trending toward outcome and usage pricing.

Per seat, per usage, per outcome, and freemium are listed as pricing options, with AI products moving toward outcome and usage pricing because costs scale with use [P307].

#### A real "buy" button price test is advised over stated willingness to pay.

The guide says to test one price with a real "buy" button even if you refund everyone, because stated willingness to pay is not a measurement [P307].



## C0177 · Level 0 · 2 entities

### RSI-Exam Sealed Evaluation Task Guidance

The RSI-Exam track asks participants to improve a working method under sealed evaluation, using either one public task with a grader or a small task of their own. Artifacts are scored once on hidden data in a sealed verifier container.

#### Task selection for RSI-Exam

Participants may use one public task with a grader or define a small task of their own [P045].

#### Autoresearch protocol and artifact scoring

The protocol loops through experiments, records every version, and aims for what transfers; the artifact (a method or a harness driving a frozen model) is scored once on hidden data in a sealed verifier container [P045].

#### Comparison and revision requirements

Work should compare independent attempts and use iterative revision that retains successful changes under a resource cap, running each frozen artifact in a clean environment [P045].

#### Required measurements and deliverables

Measure development vs. held-out gain (the overfitting gap), cost, and at least one failure trace; deliver the task bundle, a repeatable comparison, and the revision history [P045].



## C0178 · Level 0 · 2 entities

### Research Questions for the Quality–Latency–Cost Frontier and Test-Time Scaling Track

This track poses research questions about how far test-time scaling alone can reach the quality–latency–cost frontier, and about recovery policies, packaged skills, and citation-checking stages. The questions are framed as open inquiries, not as reported results.

#### Test-time scaling alone is questioned against the quality–latency–cost frontier.

The track asks how much of the quality–latency–cost frontier is reachable with test-time scaling alone (self-consistency, verifiers, search) before training anything [P033].

#### Recovery policy after a failed tool call is framed as a cost-efficiency question.

It asks which recovery policy—plain retry, typed error feedback, or bounded repair—gives the best recovery rate per unit cost when a tool call fails [P033].

#### Packaged skills are questioned for held-out task effects and robustness.

The track asks whether a packaged skill changes what an agent produces on held-out tasks and whether the gain survives a change of agent or model [P033].

#### Fabricated-citation removal is compared across pipeline stages per unit cost.

For an agent writing a literature survey, it asks which stage removes the most fabricated citations per unit of cost: retrieval, outlining, or a post-hoc checker [P033].



## C0179 · Level 0 · 3 entities

### RSI-Exam Task Bundle, Repeatable Comparison, and Revision History

RSI-Exam is a sealed-evaluation task in which an agent receives a task, a visible development split, and an autoresearch protocol that loops through experiments, records every version, and aims for transfer. The artifact is scored once on hidden data in a sealed verifier container.

#### RSI-Exam requires a task, visible development split, and autoresearch protocol

The task supplies a task, a visible development split, and an autoresearch protocol that loops through experiments, records every version, and aims for what transfers [P045].

#### Artifact scored once on hidden data in sealed verifier container

The artifact, a method or a harness driving a frozen model, is scored once on hidden data in a sealed verifier container [P045].

#### Task may be public with a grader or a small self-defined task

The guide allows using one public task with a grader or defining a small task of your own [P045].

#### Comparison and revision must respect resource cap and clean environment

Independent attempts are compared, with iterative revision that retains successful changes under a resource cap, and each frozen artifact is run in a clean environment [P045].

#### Deliverables include task bundle, repeatable comparison, revision history, and measured gaps

Deliver the task bundle, a repeatable comparison, and the revision history; measure development vs. held-out gain (the overfitting gap), cost, and at least one failure trace [P045].



## C0180 · Level 0 · 2 entities

### Replay-Based Scoring and Verifier Replay in GameCraft-Bench

The GameCraft-Bench demos website offers playable trials and a leaderboard of harness/model configurations. It also shows how the verifier replays input traces, which is presented as something to watch before designing your own replay-based scoring.

#### Demos website includes playable trials and a leaderboard

The GameCraft-Bench demos website provides playable trials and a leaderboard of harness/model configurations [P060].

#### Verifier replay of input traces is demonstrated

The site shows how the verifier replays input traces [P060].

#### Watch verifier replay before designing replay-based scoring

Readers are advised to watch how the verifier replays input traces before designing their own replay-based scoring [P060].



## C0181 · Level 0 · 2 entities

### Student Tutor Track: Retrieval Over Course Materials vs General Model

This track asks whether retrieval over a course's own materials outperforms a general model for a student tutor, measured on correctness and on the student's willingness to return next week [P310].

#### The track's research question compares retrieval over course materials against a general model for a student tutor.

The question is framed on two outcomes: correctness and the student's willingness to return next week [P310].



## C0182 · Level 0 · 2 entities

### A8 ARC Track: Program Search vs. Direct Prediction and Interactive Memory

The A8 project option compares direct grid prediction with executable program search on ARC-AGI-2, or tests agent memory designs in public ARC-AGI-3 interactive environments. It requires allocating and reporting search budget across tasks and measuring tasks solved, calls per solved task, and failure categories.

#### Two comparison directions are proposed for A8

The track offers either comparing direct grid prediction with executable program search on ARC-AGI-2, or testing how an agent's memory design affects progress in public ARC-AGI-3 interactive environments [P049].

#### Search budget must be allocated and reported

The guide states that the search budget should be allocated across tasks and reported [P049].

#### Comparison conditions and memory variants are specified

The proposal compares direct prediction, program search, and search with a verifier at a matched call budget, or flat versus summarised versus retrieval memory in ARC-AGI-3 [P049].

#### Required measures and deliverables

The track calls for measuring tasks solved, calls per solved task, and failure categories, and delivering the harness and per-task logs [P049].

#### Public tasks remain available despite track closure

The 2026 ARC Prize prediction tracks closed on Nov. 2, but the public tasks remain available for this work [P049].



## C0183 · Level 0 · 2 entities

### Serving Engine Comparison: Throughput, Latency, and Energy per Token

This track asks how serving engines differ under identical prompts in throughput, p50/p95 latency, and energy per token. It also poses related questions on batched-token budgets, quantization/distillation accuracy costs, and speculative decoding speedup.

#### Serving engines are compared on throughput, p50/p95 latency, and energy per token under identical prompts.

The track's research questions include: under identical prompts, how do serving engines differ in throughput, p50/p95 latency and energy per token [P257].

#### A batched-token budget question targets meeting a stated time-to-first-token target at each request rate for a mixed short/long workload.

The guide asks which batched-token budget meets a stated time-to-first-token target at each request rate for a mixed short/long workload [P257].

#### Quantization or distillation accuracy cost is framed as a question about the tasks of interest and where it breaks first.

The track asks what accuracy quantization or distillation costs on the tasks you care about, and where it breaks first [P257].

#### Speculative decoding speedup is tied to acceptance rate variation across domains and draft models.

The guide asks how speculative decoding's acceptance rate, and therefore its speedup, varies across domains and draft models [P257].



## C0184 · Level 0 · 2 entities

### Simulated Patients or Interviewers for Trainee Performance

This track asks whether simulated patients or interviewers improve a trainee's performance with real humans, or only their comfort with the simulator. The question is one of several research questions posed for the track.

#### The track's research question concerns simulated patients or interviewers and trainee outcomes.

The guide asks whether simulated patients or interviewers improve a trainee's performance with real humans, or only their comfort with the simulator [P310].

#### The question distinguishes real-human performance from simulator comfort.

The research question contrasts improvement in a trainee's performance with real humans against only their comfort with the simulator [P310].



## C0185 · Level 0 · 2 entities

### Research Questions on Hard Negatives for Small Embedding Models in a Single Domain

The guide lists open research questions, including whether synthesised hard negatives improve a small embedding model for one domain more than additional positives do. It also raises several other questions on hallucination detection, 3D editor evaluation, SFT example selection, and dataset overlap auditing.

#### Synthesised hard negatives versus more positives for a small embedding model in one domain

A listed research question asks whether, for better retrievers in one domain such as an AI-for-math or legal code setting, synthesised hard negatives improve a small embedding model more than more positives do [P223].

#### Earliest hallucination warning signal at a fixed false-alarm rate

Another research question concerns sentence-level hallucination detection and warning, asking which signal (retrieval disagreement, self-consistency, or entropy) warns earliest at a fixed false-alarm rate [P223].

#### Scene constraints and collisions as a 3D editor evaluation corpus

The guide lists scene constraints and collisions as an evaluation corpus for 3D editors, noting this pairs with C5 [P223].

#### Training on hardest SFT examples versus all examples at matched steps

A further question asks whether selecting the hardest SFT examples, training on the 20% the model gets wrong, beats training on all of them at matched steps [P223].

#### Auditing train–test overlap and publishing a cleaned split

The list also includes auditing train–test overlap in a popular public dataset and publishing the cleaned split [P223].



## C0186 · Level 0 · 2 entities

### B8 Process Rewards for Stepwise Reasoning: Verifier-Guided Small Reasoning Models

Project B8 asks teams to train or prompt a step-level verifier and use it to re-rank or guide a small reasoning model. It requires comparing outcome-only reward with process reward at the same number of labelled or generated examples.

#### Core task: build a step-level verifier and apply it to a small reasoning model

The track directs teams to train or prompt a step-level verifier and use it to re-rank or guide a small reasoning model [P087].

#### Reward comparison must hold example counts constant

Teams must compare outcome-only reward with process reward at the same number of labelled or generated examples [P087].

#### Three-way reward comparison under one budget

The guide specifies comparing outcome reward, process reward, and both, at the same budget [P087].

#### Required metrics: accuracy, verifier precision, cost per correct answer

Measurement covers accuracy, verifier precision on held-out steps, and cost per correct answer [P087].

#### Deliverables and suggested starting references

Deliverables are the verifier, labelled steps, and the comparison; suggested starting points are Let's Verify Step by Step and DeepSeekMath (GRPO) [P087].



## C0187 · Level 0 · 2 entities

### Solo Work and Team Size in the NLP Course Project FAQ

The FAQ permits working alone, with a suggested team size of two or three, and states that a solo project should be scoped like one brief rather than two. It also addresses off-page proposals and GPU needs for specific tracks.

#### Solo projects are allowed but must be scoped to one brief.

The FAQ answers 'Can I work alone?' affirmatively and states the suggested team size is two or three, adding that a solo project should be scoped like one brief, not two [P360].

#### Off-page proposals are permitted via the proposal template.

Proposers may suggest something not on the page by using the proposal template, naming the closest track, and ensuring a baseline, a held-out split and one change to test; the optional proposal exists for this case [P360].

#### GPU requirements vary by track.

Most briefs in Tracks A, C, D, E, G and H do not need a GPU and run on an API model plus a laptop (or a phone, for F8), while Tracks B and F assume at least one GPU, with Kaggle and Colab sufficient for the small-scale version of every brief there [P360].



## C0188 · Level 0 · 2 entities

### Reporting Pitfalls and Trace Replay for Agentic Hospital Projects

The guide lists recurring pitfalls for agentic hospital projects, including reporting success rate without cost per success and failing to store replayable traces. It also notes that a bounded clinical or operational task with a rubric can form a Track A or D project.

#### Report cost per success alongside success rate

The guide flags reporting success rate without cost per success as a recurring pitfall [P064].

#### Store traces so reviewers can replay reported numbers

It advises storing traces so a reviewer can replay any number in the table [P064].

#### Avoid repair-loop and judge-model leakage

Pitfalls include the repair loop seeing held-out tests and the judge model having written the code it judges [P064].

#### Control budgets and run isolation

The guide warns that budgets differ between conditions and that no isolation lets flaky runs count as failures [P064].

#### Bounded hospital tasks can fit Track A or D

A bounded clinical or operational task with its rubric makes a Track A or D project [P064].



## C0189 · Level 0 · 5 entities

### Team and Individual Assessment Rules for the NLP Course Project

Students may work alone or in a team, with a suggested team size of two or three, and each student is assessed individually. Reports must include a contribution statement, and outside collaborations require identifying one's own work [P027].

#### Team size is flexible but larger teams face an explanation requirement.

The guide permits working alone or in a team and suggests a size of two or three; a larger team must explain how workload and individual responsibilities justify it [P027].

#### Assessment is individual and reports carry a contribution statement.

Each student is assessed individually, and the report includes a contribution statement [P027].

#### Outside collaboration must be disclosed by identifying one's own work.

If students collaborate with people outside the course, they must identify their own work [P027].

#### An optional one-page proposal is recommended for early feedback.

The optional one-page proposal is worth writing whenever the research question, evaluation method, or compute budget needs early feedback [P027].



## C0190 · Level 0 · 9 entities

### Community Report: Under-Represented Languages and Local Heritage in NLP Course Project

The guide invites participants to combine their background by training or auditing a model for an under-represented native language or dialect. It also states that local culture and heritage count, listing 黄梅戏, 甲骨文, 京剧, 中医, and 相声 as examples.

#### Under-represented native languages or dialects are an eligible focus for training or auditing a model.

The guide states that if your native language or dialect is under-represented, you should train or audit a model for it [P017].

#### Local culture and heritage are explicitly counted as valid subject matter.

The passage says local culture and heritage count, then names 黄梅戏, 甲骨文, 京剧, 中医, and 相声 [P017].

#### Participants are encouraged to combine their background with the project.

The section heading directs readers to combine your background, framing personal background as relevant to the work [P017].



## C0191 · Level 1 · 3 entities

### Week 1 Domain, 100 Responses, and Expert Recruitment in Rubric-Based Evaluation

The D8 rubric-based evaluation track begins with a Week 1 domain, 100 responses, and expert recruitment. Week 2 covers hand-written and generated rubrics plus judges, followed by Week 3 expert ratings and agreement analysis and a Week 4 optional GRPO run and write-up [P198].

#### Week 1 scope is a domain, 100 responses, and expert recruitment

The D8 track lists 'Week 1 domain, 100 responses, expert recruitment' as its starting scope [P198].

#### Rubrics are written and judged in Week 2

Week 2 covers 'hand-written and generated rubrics; judges' [P198].

#### Expert ratings and agreement analysis occur in Week 3

Week 3 is described as 'expert ratings, agreement analysis' [P198].

#### Week 4 GRPO run is optional, followed by write-up

Week 4 is an 'optional GRPO run; write-up' [P198].

#### Evaluation procedure: rubrics, judge agreement, then rewards

The track describes writing rubrics, measuring judge agreement, then using them as rewards [P198].



## C0192 · Level 1 · 27 entities

### D8 Rubric-Based Evaluation Project Guide

The D8 track asks students to write rubrics, measure judge agreement, and then use rubrics as rewards, delivered as a rubric set, a 100-response gold set, agreement tables, and a list of inconsistently applied criteria [P198][P197]. The comparison covers holistic, hand-written-rubric, and automatically generated-rubric judges on the same 100 responses from four models against two expert raters [P196].

#### Deliverables and timeline

The project runs across four weeks: Week 1 domain and 100 responses with expert recruitment, Week 2 hand-written and generated rubrics plus judges, Week 3 expert ratings and agreement analysis, and Week 4 an optional GRPO run plus write-up [P198]. Required deliverables are the rubric set with authorship, the 100-response gold set, the agreement tables, and a list of criteria judges apply inconsistently [P197].

#### Judge comparison design

Students compare a holistic 1–10 judge, a judge with hand-written rubrics, and a judge with automatically generated rubrics (contrastive generation), all on the same 100 responses from four models, against two expert raters [P196]. Agreement is measured with Cohen's κ per criterion and Spearman overall, alongside expert–expert agreement as the ceiling, discrimination between models, and judge cost [P196].

#### Optional RL step

The best rubric may optionally serve as a reward for a short GRPO run (Tutorial 2), checking the policy on a held-out set [P196]. For this RL step, evaluation covers held-out rubric score, a generic quality check, and any criterion the policy learned to game [P196].

#### Domain selection

Students pick one open-ended domain for which two experts are available, with examples including a medical sub-specialty, legal drafting, Chinese essay grading, code review comments, and teaching feedback, and run the full chain [P195].

#### Background and risks

A rubric decomposes "is this answer good?" into criteria with points; HealthBench pairs 5,000 health conversations with 48,562 physician-written criteria and finds model–physician agreement close to physician–physician agreement [P194]. Rubrics then became rewards via Rubrics as Rewards, Reinforcement Learning with Rubric Anchors, OpenRubrics, and Checklists are better than reward models, while 2026 follow-ups (ImpossibleRubrics, reward hacking in rubric RL) show what goes wrong [P194].



## C0193 · Level 1 · 6 entities

### Rubric-Based Evaluation Track: Judge Agreement and Research Questions

The D8 rubric-based evaluation track compares a holistic 1–10 judge, a hand-written rubric judge, and an automatically generated rubric judge on the same 100 responses from four models, against two expert raters. Related research questions ask whether a rubric judge agrees with domain experts more than a holistic judge and whether automatically generated rubrics close the gap with hand-written ones.

#### The D8 track specifies three judge variants evaluated on a shared response set.

The track compares a holistic 1–10 judge, a judge with hand-written rubrics, and a judge with automatically generated rubrics (contrastive generation), all on the same 100 responses from four models, against two expert raters [P196].

#### Agreement measurement uses per-criterion Cohen's κ and overall Spearman, with expert–expert agreement as the ceiling.

The guide says to measure agreement with experts (Cohen's κ per criterion, Spearman overall), expert–expert agreement as the ceiling, discrimination between models, and judge cost [P196].

#### Using the best rubric as an RL reward is optional, not required.

The track says to optionally use the best rubric as a reward for a short GRPO run (Tutorial 2) and check the policy on a held-out set [P196].

#### A research question asks whether rubric judges beat holistic judges on expert agreement and whether generated rubrics close the gap with hand-written ones.

The research questions ask whether a rubric judge agrees with domain experts more than a holistic 1–10 judge, and whether automatically generated rubrics close the gap with hand-written ones [P178].

#### The fresh-suite research question spans three frontier models and one open model across Lecture 8 areas.

On a fresh suite in one of the Lecture 8 areas (culture, humour, logic, EQ, dialect, multi-turn), the question asks where three frontier models and one open model fail and whether the failure survives paraphrase and translation [P178].



## C0194 · Level 1 · 2 entities

### Week 3 Expert Ratings and Agreement Analysis in Rubric-Based Evaluation

In the D8 rubric-based evaluation project, Week 3 covers expert ratings and agreement analysis. This follows Week 2 hand-written and generated rubrics with judges and precedes a Week 4 optional GRPO run and write-up.

#### Week 3 of D8 focuses on expert ratings and agreement analysis.

The D8 schedule lists 'Week 3 expert ratings, agreement analysis' as its own stage [P198].

#### Week 3 follows rubric creation and judging in Week 2.

Week 2 covers 'hand-written and generated rubrics; judges,' and Week 3 then addresses expert ratings and agreement analysis [P198].

#### A GRPO run in Week 4 is optional, not required.

The schedule labels Week 4 as an 'optional GRPO run; write-up,' so the GRPO run is explicitly optional [P198].

#### The project uses a 100-response domain in Week 1.

Week 1 is described as 'domain, 100 responses, expert recruitment' [P198].

#### Rubrics are to be written, judge agreement measured, then used as rewards.

The D8 description states: 'write rubrics, measure judge agreement, then use them as rewards' [P198].



## C0195 · Level 1 · 7 entities

### D8 Rubric-Based Evaluation Track: Open-Ended Domain with Two Experts

The D8 track asks students to write rubrics, measure judge agreement, and then use the rubrics as rewards. It requires picking one open-ended domain for which two experts are available.

#### D8 requires a full rubric-based evaluation chain.

The track involves writing rubrics, measuring judge agreement, and then using them as rewards [P195].

#### D8 requires selecting one open-ended domain with two available experts.

Students must pick one open-ended domain for which they can get two experts [P195].

#### Example domains listed for D8 include medical sub-specialty, legal drafting, Chinese essay grading, code review comments, and teaching feedback.

These are presented as options for the open-ended domain, not as requirements [P195].



## C0196 · Level 1 · 14 entities

### Rubric-Based Evaluation and Judge Data in the NLP Course Project Guide

The guide maps rubric-based evaluation resources and a dataset-building deliverable (D13) around rubric/judge data, with D8 covering rubric writing, judge agreement, and rubrics as rewards. HealthBench's physician-written criteria serve as the template for trustworthy scoring.

#### Rubric reading list and survey grouping

The rubric reading list covers HealthBench, Rubrics as Rewards, OpenRubrics, Checklists over reward models, Prometheus, MT-Bench, and ImpossibleRubrics; the instructor's rubric survey groups these into evaluation, reward modelling, multi-aspect alignment, LLM-as-a-judge and constitutional methods, available in office hours [P201].

#### D13 rubric/judge dataset deliverable

D13 asks for a training dataset for one stage in the expected format `{prompt, response, rubric: [{criterion, points, met}]}`, with rubric/judge data concerns including who wrote the criteria, agreement between judges, and criteria that never fire, referencing HealthBench and OpenRubrics [P216].

#### D13 comparison and ablation requirements

D13 requires comparing the dataset against an existing dataset of the same stage and size, same base model and training recipe, plus an ablation removing the main quality check; measures include downstream task score, contamination rate, validator rejection rate, cost per item, and a data-card checklist score, delivered on Hugging Face with card, scripts, and matched-size comparison [P216].

#### D8 rubric evaluation workflow

D8 involves writing rubrics, measuring judge agreement, then using them as rewards, with a four-week schedule including 100 responses, expert recruitment, hand-written and generated rubrics, judges, expert ratings, agreement analysis, and an optional GRPO run [P198].

#### HealthBench as physician-written template

HealthBench pairs 5,000 health conversations with 48,562 physician-written criteria and finds model–physician agreement close to physician–physician agreement; its 262 physicians are cited as the template for rubrics written by domain experts [P194][P175].



## C0197 · Level 1 · 6 entities

### D8 Rubric-Based Evaluation and Optional GRPO Reward Check

D8 asks students to write rubrics, measure judge agreement, and then use them as rewards. It compares a holistic 1–10 judge, a hand-written-rubric judge, and an automatically generated-rubric judge on the same 100 responses from four models against two expert raters.

#### Three judge variants are compared on a shared response set against expert raters.

The comparison covers a holistic 1–10 judge, a judge with hand-written rubrics, and a judge with automatically generated rubrics via contrastive generation, all on the same 100 responses from four models, against two expert raters [P196].

#### Using the best rubric as a reward for a short GRPO run is optional.

The guide says to optionally use the best rubric as a reward for a short GRPO run (Tutorial 2) and check the policy on a held-out set [P196].

#### Agreement, ceiling, discrimination, and cost are the evaluation measures.

Students measure agreement with experts (Cohen's κ per criterion, Spearman overall), expert–expert agreement as the ceiling, discrimination between models, and judge cost [P196].

#### The RL step has three specified checks.

For the RL step, the measures are held-out rubric score, a generic quality check, and any criterion the policy learned to game [P196].



## C0198 · Level 1 · 2 entities

### Week 2 Focus: Hand-Written and Generated Rubrics with Judges

In the D8 rubric-based evaluation project, Week 2 covers hand-written and generated rubrics along with judges. This follows Week 1's domain, 100 responses, and expert recruitment, and precedes Week 3 expert ratings and agreement analysis.

#### Week 2 of D8 centers on hand-written and generated rubrics and judges.

The D8 schedule places hand-written and generated rubrics and judges in Week 2, after Week 1's domain, 100 responses, and expert recruitment [P198].

#### The rubric workflow sequences rubric writing and judge agreement before using rubrics as rewards.

D8 rubric-based evaluation is described as writing rubrics, measuring judge agreement, then using them as rewards [P198].

#### Week 3 continues with expert ratings and agreement analysis.

Following Week 2's rubrics and judges, Week 3 covers expert ratings and agreement analysis [P198].

#### A GRPO run in Week 4 is optional.

The schedule lists Week 4 as an optional GRPO run plus write-up [P198].



## C0199 · Level 1 · 9 entities

### Question-Guided Exploration in Active Embodied QA (C6)

The C6 project compares answering from the start view, random or frontier exploration then answering, question-guided exploration, and question-guided exploration plus a semantic map, all with the same model and a 20-action budget. It measures accuracy against simulator state, actions used, an efficiency-weighted score, and a failure split.

#### Four conditions are compared under a fixed 20-action budget.

The conditions are answering from the start view (a lower bound), random or frontier exploration then answer, question-guided exploration where the model names where evidence should be and stops when confident, and the same plus a semantic map of what it has seen; the same model and same 20-action budget apply across them [P127].

#### Evaluation covers accuracy, actions, efficiency, and failure types.

Accuracy is measured against simulator state, along with OpenEQA's LLM-Match score checked by hand on a sample, actions used, an efficiency-weighted score, and a split of failures: never saw the evidence, saw it but misread it, or stopped too early [P127].

#### Deliverables include question set, agent, replays, and failure table.

The project should deliver the question set with ground truth, the agent, replays for each condition (top-down path plus first-person frames), and the failure table [P127].

#### A related research question asks about actions saved and the remaining failure.

When evidence is out of view, the question asks how many actions question-guided exploration saves over random or frontier exploration, and which failure remains: not finding, misreading, or stopping too early [P109].



## C0200 · Level 1 · 21 entities

### C6 Active Embodied QA: Question-Guided Search in a Simulated Home

C6 compares answering from the start view, random or frontier exploration, question-guided exploration, and question-guided exploration with a semantic map under a shared 20-action budget. It measures accuracy against simulator state, actions used, an efficiency-weighted score, and a failure split, delivering the question set, agent, replays, and failure table.

#### Task setup and research question

The task uses the active split of OpenEQA (HM3D homes in Habitat) or 60 questions written in AI2-THOR with answers read from simulator state; the agent is a vision-language model with a short action list and a 20-action budget, ending by answering. The research question is how much a question-guided search strategy saves and which failure remains [P126].

#### Four conditions under a matched budget

C6 compares answering from the start view (lower bound), random or frontier exploration then answering, question-guided exploration where the model names where evidence should be and stops when confident, and the same plus a semantic map, all with the same model and 20-action budget [P127].

#### Measures and deliverables

It measures accuracy against simulator state, OpenEQA's LLM-Match score checked by hand on a sample, actions used, an efficiency-weighted score, and a failure split of never saw the evidence, saw it but misread it, or stopped too early. Deliverables are the question set with ground truth, the agent, replays for each condition, and the failure table [P127].

#### Four-week schedule and starting points

Week 1 covers the simulator, 60 questions, and start-view baseline; Week 2 random and frontier exploration and the checker; Week 3 the question-guided agent and map with matched budget; Week 4 replays, failure analysis, and write-up. Starting points are OpenEQA, Explore until Confident, AI2-THOR, Habitat 3.0, and Qwen3-VL as the vision model [P128].



## C0201 · Level 1 · 3 entities

### Week 1 Simulator, 60 Questions, and Start-View Baseline for Active Embodied QA

The C6 project on active embodied question answering in a simulated home begins in Week 1 with a simulator, 60 questions, and a start-view baseline. Later weeks cover random and frontier exploration with the checker, a question-guided agent and map under a matched budget, and replays, failure analysis, and write-up.

#### Week 1 setup uses a simulator, 60 questions, and a start-view baseline.

The Week 1 plan specifies the simulator, 60 questions, and a start-view baseline [P128].

#### Week 2 adds random and frontier exploration plus the checker.

Week 2 covers random and frontier exploration and the checker [P128].

#### Week 3 introduces a question-guided agent and map under a matched budget.

Week 3 is a question-guided agent and map with a matched budget [P128].

#### Week 4 covers replays, failure analysis, and write-up.

Week 4 consists of replays, failure analysis, and write-up [P128].

#### Suggested starting resources include OpenEQA, Explore until Confident, AI2-THOR, Habitat 3.0, and Qwen3-VL.

The start-from list names OpenEQA (CVPR 2024; episodic-memory and active splits, LLM-Match metric; code), Explore until Confident (RSS 2024; a stopping rule for active EQA), AI2-THOR, Habitat 3.0, and Qwen3-VL as the vision model [P128].



## C0202 · Level 1 · 16 entities

### C7 Frozen Manipulation Policy Robustness Project Guide

The C7 project asks students to take an existing vision-language-action policy on a single simulated pick-and-place task and test one small adaptation or one recovery rule against the frozen policy. It compares frozen, frozen plus recovery rule, and small adaptation conditions on seen and perturbed object placements.

#### C7 scope and starting resources

C7 is 'Make a frozen manipulation policy robust (OpenLET / LIBERO)'; suggested starting points include the OpenLET Embodied Intelligence Challenge simulation round to Dec. 31, LeRobot and SmolVLA-LIBERO, LIBERO, ManiSkill, and LLaVA-VLA as a plain VLA baseline for students [P130].

#### No new policy training; one adaptation or recovery rule

Students should not train a new policy; instead they test one small adaptation (a few LoRA steps on perturbed episodes) or one recovery rule (re-grasp on detected failure) against the frozen policy [P129].

#### Three conditions compared on seen and perturbed placements

The comparison covers frozen policy, frozen plus recovery rule, and small adaptation, on seen and perturbed object placements [P129].

#### Required measures and deliverables

Success is measured by placement and perturbation, extra steps used, and regressions on the unperturbed case; deliverables are evaluation scripts, per-episode logs, and video replays of failures [P129].

#### Simulator and benchmark context

Simulators and embodied benchmarks listed include AI2-THOR, Habitat 3.0, ManiSkill, LIBERO, Genesis, MuJoCo, and LeRobot [P349][P141]; LIBERO and ManiSkill are manipulation benchmarks with released VLA checkpoints, including SmolVLA-LIBERO on LeRobot [P297].



## C0203 · Level 1 · 9 entities

### C7 Robustness Evaluation of a Frozen Manipulation Policy

C7 asks students to take an existing vision-language-action policy on a single simulated pick-and-place task and compare the frozen policy against a small adaptation or a recovery rule. Evaluation covers seen and perturbed object placements, with success measured by placement and perturbation, extra steps used, and regressions on the unperturbed case.

#### No new policy training; test one small adaptation or one recovery rule

The task specifies taking an existing vision-language-action policy and not training a new one, instead testing either one small adaptation (a few LoRA steps on perturbed episodes) or one recovery rule (re-grasp on detected failure) against the frozen policy [P129].

#### Three configurations compared on seen and perturbed placements

The comparison is between the frozen policy, frozen + recovery rule, and small adaptation, evaluated on seen and perturbed object placements [P129].

#### Success measured by placement, perturbation, extra steps, and unperturbed regressions

Measurement includes success by placement and perturbation, extra steps used, and regressions on the unperturbed case [P129].

#### Deliverables: evaluation scripts, per-episode logs, failure video replays

Students must deliver evaluation scripts, per-episode logs, and video replays of failures [P129].



## C0204 · Level 1 · 11 entities

### Chinese NLP Competition Tracks: Table Recognition and Qoder Rules

The guide lists two open Chinese competition tracks: a Tianchi complex-table recognition task open through Dec. 31, 2026, and the Qoder 高校创意大赛 with registration and posting by Nov. 30, 2026, 18:00 Beijing. Each pairs a task with a proposed research comparison.

#### Tianchi table track runs through Dec. 31, 2026

The 知乎知学堂 复杂表格识别与理解 Tianchi listing is open through Dec. 31, 2026, requiring recovery of complex tables from images and PDFs with automatically scored Excel answers [P285].

#### Table track proposes a VLM vs OCR-plus-structure comparison

The suggested change compares a vision-language model with an OCR-plus-structure pipeline, reporting merged cells, value extraction and arithmetic separately [P285].

#### Qoder rules: teams of 1–3, deadline Nov. 30, 2026, 18:00 Beijing

The Qoder 高校创意大赛 rules require university teams of 1–3 to build an application with Qoder, deploy it on Qoder Sites, and post a write-up, with registration and posting by Nov. 30, 2026, 18:00 Beijing [P285].

#### Qoder proposes a citations comparison for StudyHack-style entries

For a StudyHack-style entry, the proposed change compares a document assistant with and without evidence citations on a fixed set of research tasks [P285].



## C0205 · Level 1 · 9 entities

### OpenLET Winter Simulation Round: Frozen Policy Robustness Track (C7)

The OpenLET Embodied Intelligence Challenge winter simulation round runs Sep. 29 – Dec. 31, 2026, with hardware rounds coming later. Brief C7 asks students to compare a frozen manipulation policy against a small adaptation or recovery rule, reporting success by placement and perturbation.

#### Winter simulation round schedule and scope

The OpenLET winter simulation round runs Sep. 29 – Dec. 31, 2026 and involves simulation-based manipulation with a provided policy; hardware rounds come later [P286].

#### C7 comparison task

Brief C7 asks to compare the frozen policy with a small adaptation or a recovery rule, reporting success by placement and perturbation [P286].

#### C7 starting resources

C7 starts from the OpenLET Embodied Intelligence Challenge simulation round to Dec. 31, plus LeRobot, SmolVLA-LIBERO, LIBERO, ManiSkill, and LLaVA-VLA as a plain VLA baseline meant for students [P130].



## C0206 · Level 1 · 10 entities

### Community Report: 3D Worlds, Digital Humans, and Vibe-Coding Resources in the NLP Course Guide

The guide's 'Watch, read, play' section points readers to inspiration posts, open models, simulators, and three.js resources for 3D worlds and digital humans, plus agent and vibe-coding items. Several items are explicitly labeled design prompts only and not independently verified.

#### Inspiration posts for 3D worlds and digital humans are design prompts only and unverified.

The guide lists a three.js scene with AI-generated assets and a digital human dancing to sound as inspiration posts (X), but states design prompts only and that the posts were not independently verified [P139].

#### World-model items mix closed and open models, with open ones flagged as buildable.

The guide names Genie 4, Runway GWM Worlds 2, PixVerse R2, DreamDojo, Overworld, HY-World, and V-JEPA 2, says closed models set the bar, and identifies DreamDojo, HY-World, and V-JEPA 2 as open ones you can build on; it also says not independently verified [P139].

#### Vibe-coding and agent inspiration posts are design prompts only and unverified.

The guide lists giving a coding agent a strong reference with live URL and source repo, 25 open-source repos for vibe-coding games with 10+ agents in parallel, the 2026 Vibe Coding Game Jam rules (90% AI-written code), /simplify and /batch skills in Claude Code, and a nanoGPT speedrun automation question, noting design prompts only and not independently verified [P061].

#### Simulators and embodied benchmarks are listed, with Lecture 10 covering the vision-language side.

The guide lists AI2-THOR, Habitat 3.0, ManiSkill, LIBERO, Genesis, MuJoCo, and LeRobot, and states that Lecture 10 (Multimodal LLMs) covers the vision-language side [P141].

#### Three.js and open 3D generation resources are listed, with a caveat on generated assets.

The guide lists DecartXR, Meta XR Operator, ThreeUI, three.js Blocks, a three.js r183 tutorial, and three.js download figures, plus TRELLIS.2, Hunyuan3D 2.1, HunyuanWorld 1.0, HY-World 2.0, and World Labs World API; it notes generated assets garble text, logos, and faces and advises keeping landmarks recognizable with hand-made signage [P140].



## C0207 · Level 1 · 16 entities

### H5 AI Game Designer: Comparing Generation and Repair Pipelines on 30 Prompts

The H5 AI game designer track compares three generation approaches on the same 30 user prompts and requires a generator, 30 games, a user-edit log, and a pricing experiment with at least one real payment [P322]. A related agents-and-harness track frames the core question as whether a loop seeing executable feedback beats one-shot generation or independent sampling at a matched budget [P029].

#### Three generation pipelines are compared on identical prompts

The H5 track compares one-shot generation, generation plus automatic replay-and-repair, and generation plus repair plus one round of plain-language user edits, all on the same 30 user prompts [P322].

#### Five measures and four deliverables are specified

It measures launchable rate, user-judged playable rate, time to an accepted game, cost per accepted game, and what users asked to change; deliverables are the generator, 30 games, the user-edit log, and a pricing experiment with at least one real payment [P322].

#### Matched-budget feedback loops are the shared research question

The agents-and-harness track asks whether, at a matched budget, a loop that observes executable feedback beats one-shot generation or independent sampling, and what each success costs [P029].

#### A separate track uses a similar comparison but different measures

A1 compares one-shot generation with a repair loop receiving browser errors and rendered evidence at a matched call budget, measuring launch success, visual recognizability, coordination, and working controls [P037]; H7 compares one-shot generation, a printability repair loop, and the loop plus one clarifying question on 30 spoken requests [P326].



## C0208 · Level 1 · 20 entities

### AI Tutor Design and Evaluation: Guardrails, Retention, and Novice Gains

The guide proposes an H1 project on a one-course AI tutor measured by retention, drawing on DeepTutor, C17, StudentBench, Bastani et al., and X posts about Koji, Aristotle, and a $6M seed tutor. A related E4 track compares novice and expert gains from unrestricted versus guardrailed assistants and what remains after removal.

#### H1 centers on a single-course AI tutor with retention as the metric.

The H1 track is defined as an AI tutor for one course with retention as the metric, starting from DeepTutor, C17 for memory design, StudentBench, Bastani et al., and posts on X including Brilliant's Koji, Aristotle refusing to give answers, and a $6M seed round for a tutor that makes kids figure it out [P314].

#### Bastani et al. (PNAS 2025) is cited for a guardrail contrast.

The guide reports that AI help without guardrails raised practice scores and lowered exam scores, and separately that students who practised with unrestricted GPT-4 scored lower when it was taken away while a tutor-style version with guardrails did not hurt [P170][P244].

#### E4 proposes a small within-cohort comparison of assistant designs.

E4 suggests one task, two assistant designs, and a follow-up without the assistant, comparing no assistant, unrestricted assistant, and a guardrailed assistant that explains but does not solve, between participants matched on a pre-test, with a delayed post-test and small n of 20–40 [P244][P245].

#### StudentBench and a Harvard physics crossover study are listed as education references.

The education and interaction reading list includes StudentBench, described as AI and human tutoring yielding equivalent GRE gains (n=2,383), and a Harvard physics crossover study comparing an AI tutor with an active-learning class [P170].



## C0209 · Level 1 · 4 entities

### Community Report: Repair Loops and User Testing in Text-to-Game/App Generation

The H5 AI game designer track frames text-to-game and text-to-app generation as a product question centered on the user, proposing a generator built with a repair loop and tested with ten such users [P321]. A separate A1 track compares one-shot generation against a repair loop receiving browser errors and rendered evidence at a matched call budget [P037].

#### H5 positions the user, not the model, as the product question for text-to-game and text-to-app generation.

The passage names example users (a teacher wanting a quiz game, a parent wanting a story game, a small brand wanting a WeChat mini-game) and proposes building the generator with a repair loop and testing it with ten such users [P321].

#### A1 proposes comparing one-shot generation with a repair loop at a matched call budget.

The repair loop receives browser errors and rendered evidence, and the comparison uses a few held-out prompt variants (another animal, another vehicle) [P037].

#### A1 specifies measurable outcomes and deliverables for the comparison.

Measures include launch success, visual recognizability, pedal–leg–wheel coordination, and working controls, using automated checks where possible and a short blinded rubric for visual criteria; deliverables include the harness, generated HTML files, screenshots per phase, rubric sheets, and a results table across models [P037].

#### H7 makes the repair loop and pre-print questions the product variable for speech-based 3D printing.

The pipeline is speech recognition, a CAD-code generator, a printability check, and a slicer, with the repair loop and the questions the system asks before it prints as the product variable [P325].



## C0210 · Level 1 · 8 entities

### Agents & Harness Track: Matched-Budget Feedback Loops

This track studies the harness around a model—the loop that observes executable feedback and feeds it back—asking whether, at a matched budget, such a loop beats one-shot generation or independent sampling and what each success costs. Because the model is usually an API call, engineering effort focuses on isolation, replay and scoring.

#### Core comparison question at matched budget

The track asks whether a loop seeing executable feedback beats one-shot generation or independent sampling at a matched budget, and what each success costs [P029]. The agent is framed as model + harness, with the track focused on the harness loop [P029].

#### Executable feedback sources

The harness observes outcomes such as compiler errors, failing tests, a rendered frame, a simulator measurement, or a sealed grader, and feeds that evidence back [P029].

#### Engineering emphasis

Since the model is usually an API call, the track is described as the most accessible, with engineering effort going into isolation, replay and scoring [P029].

#### KernelBench feedback variant comparison

A proposed project compares independent sampling, repair with error feedback, and repair with profiler feedback at the same budget, measuring correctness on fresh inputs, compilation time separately, speedup against eager and compiled PyTorch, and the fraction of tasks both correct and faster than each baseline [P260]. It proposes delivering the harness, generation traces, and a per-task table [P260].



## C0211 · Level 1 · 9 entities

### C18 Class Forum Simulation: Comparing Moderation Designs

C18 proposes simulating a class forum with LLM personas to test three moderation designs—none, rule-based, or an LLM moderator with a stated policy—on the same seeded discussions. The contribution is framed as a replayable protocol and clear metrics for civility and diversity of opinion.

#### C18's moderation designs are none, rule-based, or an LLM moderator with a stated policy.

The guide lists these three moderation designs to test in a simulated class forum [P159].

#### The simulation is the test bed, while the contribution is a replayable protocol and metrics.

C18 states the simulation serves as the test bed and the contribution is a replayable protocol plus clear metrics for civility and diversity of opinion [P159].

#### Moderation designs are compared on the same seeded discussions.

The guide specifies comparing moderation designs on the same seeded discussions [P159].

#### Metrics include toxicity, participation balance, opinion diversity, moderator interventions, and cost.

C18 lists these measures for comparison [P159].

#### Deliverables are a replayable simulation and the policy document, starting from AI Town and generative agent simulations of 1,000 people.

The guide names these deliverables and starting points [P159]; the interview-grounded persona work is noted as relevant to C18 [P169].



## C0212 · Level 1 · 22 entities

### E4 Small-Cohort Replication: Novice–Expert Gains and Post-Removal Performance with AI Assistants

E4 asks students to compare no assistant, an unrestricted assistant, and a guardrailed assistant that explains but does not solve, using pre-test matching and a delayed post-test without any assistant. It builds on prior findings that novices gained most from an assistant and that unrestricted GPT-4 practice was associated with lower scores once removed, while a guardrailed tutor-style version did not hurt.

#### E4's design compares three conditions between participants matched on a pre-test, with a delayed post-test without any assistant.

The track specifies comparing no assistant, an unrestricted assistant, and a guardrailed assistant that explains but does not solve, between participants matched on a pre-test, plus a delayed post-test without any assistant [P245].

#### E4 measures task score and time with the assistant, post-test score without it, the novice–expert gap in both, and self-reported reliance.

These are the listed measures for the track, alongside keeping n small (20–40) and reporting confidence intervals honestly [P245].

#### E4 deliverables include a pre-registered protocol, anonymised data, the analysis, and a note on what would be needed to make the result reliable.

The protocol is to be pre-registered in the proposal, and the deliverables are the protocol, anonymised data, the analysis, and a note on what you would need to make the result reliable [P245].

#### Prior work cited for E4 reports that customer-support novices gained most from an assistant, and that unrestricted GPT-4 practice was followed by lower scores when removed while a guardrailed tutor-style version did not hurt.

Brynjolfsson, Li and Raymond (QJE 2025) found novices gained most; Bastani et al. (PNAS 2025) found high-school students who practised with unrestricted GPT-4 scored lower when it was taken away, while a tutor-style version with guardrails did not hurt [P244].

#### E4 suggests running a small version in one's own cohort with one task, two assistant designs, and a follow-up without the assistant.

The suggested small replication uses one task (debugging, data analysis, a translation, a proof), two assistant designs, and a follow-up without the assistant [P244].



## C0213 · Level 1 · 25 entities

### H7 Speech-Based 3D Printing: Pipeline, Comparisons, and Deliverables

H7 turns a spoken request into a printed object via speech recognition, a CAD-code generator, a printability check, and a slicer. It compares one-shot generation, a generation plus printability repair loop, and that loop plus one clarifying question on 30 spoken requests from 10 users.

#### H7 pipeline components and product variable

The pipeline is speech recognition, a CAD-code generator (parametric CadQuery or build123d, or Blender Python as in the lab's BlenderLLM), a printability check (manifold, overhangs, dimensions), and a slicer; the product variable is the repair loop and the questions asked before printing [P325].

#### Three conditions compared on 30 spoken requests from 10 users

The comparison covers one-shot generation, generation plus printability repair loop, and the loop plus one clarifying question about dimensions or use, on 30 spoken requests from 10 users [P326].

#### Measures include printable rate, dimension error, acceptance, filament and time

Measures are printable rate (manifold, fits the bed), dimension error against the user's stated numbers, user acceptance of the printed object, and filament and time per accepted object [P326].

#### Deliverables: pipeline, 30 STL files with provenance, photos, acceptance table

Deliver the pipeline, 30 STL files with provenance, photos of printed objects, and the acceptance table [P326].

#### Starting resources and pairing with A3

Start from BlenderLLM (lab model), Text2CAD (NeurIPS 2024), CadQuery/build123d, PrusaSlicer CLI, and listed posts including Adam CAD speech-to-3D; H7 pairs with A3 [P327]. A3 compares one-shot design, independent designs at the same generation budget, a parameter sweep, and a revise-from-measurements loop, matching simulator evaluations and reporting runtime separately [P042].



## C0214 · Level 1 · 23 entities

### C2 Three.js Adaptive World: Project Guide Summary

The C2 project builds a browser-based three.js scene with a small AI-generated asset library imported as glTF, and asks how the scene should adapt to user requests. It compares a fixed layout, free-text preference adaptation, and structured preference adaptation over the same asset library and controls.

#### Core research question and build approach

C2 requires one browser scene and a small asset library generated with an image-to-3D model, imported as glTF meshes. The research question is how the scene should adapt to what a user asks for: free-text preferences interpreted by the model, or structured preferences the model fills in [P116].

#### Three variants compared under shared conditions

The comparison covers a fixed layout, adaptation from free-text preferences, and adaptation from structured preferences, all over the same asset library and with the same preview and undo controls [P117].

#### Evaluation metrics and deliverables

Metrics are fraction of requests satisfied, unintended scene changes, user corrections, asset load failures, and frame time. Deliverables are the playable scene, the asset library with generation prompts, and evaluation traces for a fixed request set [P117].

#### Four-week schedule and asset count

Week 1 covers asset and preference schema with 10–20 assets; Week 2 builds two adaptation variants; Week 3 runs the same requests through all variants; Week 4 produces the playable scene, traces, and figure [P117].

#### Suggested starting resources

Starting points listed are an inspiration post, TRELLIS.2 (MIT, GLB with PBR), Hunyuan3D 2.1, three.js glTF loading, and HY-World 2.0 for whole scenes (meshes / 3DGS) [P118].



## C0215 · Level 1 · 16 entities

### Open 3D and World Generation Resources in the NLP Course Guide

The guide lists open 3D and world-generation tools including TRELLIS.2, Hunyuan3D 2.1, HunyuanWorld 1.0, HY-World 2.0 and the hosted World Labs World API, and notes that generated assets garble text, logos and faces. Several course tracks reference these tools as starting points or asset generators.

#### Open 3D and world generation tools are catalogued together

The guide groups TRELLIS.2 (MIT, image→GLB), Hunyuan3D 2.1, HunyuanWorld 1.0, HY-World 2.0 (editable meshes / 3DGS) and the hosted World Labs World API under open 3D and world generation [P140]. A separate list places TRELLIS.2, Hunyuan3D 2.1, HY-World 2.0 and an interactive world models list under 3D and worlds [P343].

#### Generated assets have known fidelity limits

Generated assets garble text, logos and faces, and the guide advises keeping landmarks recognizable with hand-made signage [P140].

#### Track C2 uses these tools for a three.js world

C2 is a three.js world with AI-generated assets that adapts to its user, starting from an inspiration post, TRELLIS.2 (MIT, GLB with PBR), Hunyuan3D 2.1, three.js glTF loading, and HY-World 2.0 for whole scenes (meshes / 3DGS) [P118].

#### Track C15 generates assets with TRELLIS.2

C15 builds an AIGC-for-education workflow for one textbook unit, combining C11–C14, generating assets with TRELLIS.2, and presenting with Streamlit or Gradio [P156].

#### Genie 3 is closed; open alternatives are named

Genie 3 (Google DeepMind) is a real-time interactive world model that is closed but sets the bar for a world from a sentence; open alternatives listed are HY-World 2.0 and an awesome list [P138]. Track H6 also starts from HY-World 2.0 for scenes [P324].



## C0216 · Level 1 · 18 entities

### AIGC-for-Education Workflow Project (C15): Source Mapping, Artifacts, and Evaluation

C15 asks students to build an AIGC-for-education pipeline for one textbook unit, producing a glossary, short skit, diagram animation, and one reusable interactive 3D object. The research question concerns where a source-mapping step pays for itself, evaluated per artifact type.

#### C15 scope and deliverables

The project covers one textbook unit (e.g., a middle-school science chapter or English coursebook lesson), building a source-to-artifact pipeline and delivering the workflow, a lesson pack, and a reusable asset library with provenance [P156].

#### Research question targets source-mapping value

The research question is about the workflow: where a source-mapping step pays for itself and where it does not, comparing pipeline with and without the source-mapping step per artifact type [P156].

#### Artifacts and reuse

Artifacts are a glossary, a short skit, a diagram animation, and one interactive 3D object generated once and reused across lessons [P156].

#### Measurement and tooling

Evaluation measures fidelity errors per artifact, generation cost, and a short transfer quiz per lesson; assets are generated with TRELLIS.2 and presented with Streamlit or Gradio, combining C11–C14 [P156]. Prototyping UIs may use Gradio or Streamlit [P344].



## C0217 · Level 1 · 5 entities

### Vision-Language Models and Project Tracks in the NLP Course Guide

The guide lists Qwen3-VL, GLM-4.6V, InternVL3.5 and DeepSeek-OCR among vision-language models, and names Qwen3-VL as a starting resource for two project tracks. It also advises using strong models while logging versions and verifying generated code or judgments.

#### Vision-language models named in the guide

The guide lists VLMs as Qwen3-VL (2B–235B, Apache-2.0), GLM-4.6V, InternVL3.5, and DeepSeek-OCR for documents [P343].

#### Qwen3-VL as a suggested starting resource

Qwen3-VL appears among the starting resources for the visual personal assistant track [P124] and as the vision model for the active embodied question answering track [P128].

#### Model use and verification guidance

The guide encourages using the strongest accessible model as planner, coder, judge or research assistant, including a strong open-weight model such as Qwen3-VL served locally, while requiring model version and role logging and verification via executable tests, ground truth, or human audit [P014].

#### Hosted competition restriction

For hosted competitions, only models and tools allowed by the organizer may be used [P014].



## C0218 · Level 1 · 4 entities

### Dance and Motion Resources in an NLP Course Project Guide

The guide lists EDGE, AtomicDance, and AIST++ as dance-and-motion resources [P343]. A digital-human dance project (C3) proposes a four-week plan and names starting resources including AIST++, EDGE, and AtomicDance [P120].

#### Dance and motion resources are grouped with vision, speech, video, and 3D resources.

The vision/speech/video/3D listing includes a 'Dance and motion' entry naming EDGE, AtomicDance, and AIST++ [P343].

#### A digital human that dances to audio is proposed as project C3.

C3 is described as 'A digital human that dances to audio' [P120].

#### C3's proposed schedule spans four weeks.

Week 1 covers rig, clip library, and fixed playback; Week 2 audio and language conditioning; Week 3 scoring 8–12 clips; Week 4 a demo with matched comparisons [P120].

#### C3 names starting resources, including EDGE and AtomicDance.

Starting points include an inspiration post, AIST++ and AI Choreographer, EDGE (described as a diffusion dance generation standard open baseline), AtomicDance (ECCV 2026, built on EDGE), three-vrm and Mixamo for rigs and clips, and librosa beat tracking [P120].



## C0219 · Level 1 · 17 entities

### C3 Digital Human Dance Project: Scope and Evaluation Plan

The C3 project retargets a small motion-clip library to a single rigged avatar so it dances to any input track, with a short style instruction influencing clip choice and transitions. It compares fixed playback, beat-matched retrieval, and audio-plus-style conditioning on held-out tracks, scoring 8–12 clips per condition.

#### Three conditions are compared on held-out tracks

The guide specifies comparing fixed playback, beat-matched retrieval, and retrieval conditioned on both audio and a style instruction, evaluated on held-out tracks [P119].

#### Style instructions affect clip selection and transitions

A short style instruction such as "sharper on the beat" or "lazy hip-hop" should change which clips are chosen and how transitions are made [P119].

#### Evaluation metrics and deliverables are defined

Measures include beat alignment between movement accents and audio beats, transition jerk or foot sliding, and blinded style preference; deliverables are a browser or recorded demo, 8–12 scored clips per condition, and scoring scripts [P119].

#### Four-week schedule and starting resources

Week 1 covers rig, clip library, and fixed playback; Week 2 audio plus language conditioning; Week 3 scoring 8–12 clips; Week 4 a demo with matched comparisons. Starting points include AIST++ and AI Choreographer, EDGE, AtomicDance, three-vrm and Mixamo, and librosa beat tracking [P120].

#### A related research question targets this conditioning

The research question asks whether conditioning on audio plus a short style instruction improves beat alignment and blinded style preference over beat-matched retrieval [P110].



## C0220 · Level 1 · 6 entities

### C3 Digital Human Dance: Audio Plus Style Instruction Conditioning

The C3 project asks teams to retarget a small motion-clip library to one rigged avatar that dances to any input track, using a short style instruction to influence clip choice and transitions. It compares fixed playback, beat-matched retrieval, and retrieval conditioned on both audio and a style instruction on held-out tracks.

#### Three playback/retrieval conditions are compared on held-out tracks.

The guide specifies comparing fixed playback, beat-matched retrieval, and retrieval conditioned on both audio and a style instruction, evaluated on held-out tracks [P119].

#### A short style instruction should affect clip selection and transitions.

The language angle is that a short style instruction such as "sharper on the beat" or "lazy hip-hop" should change which clips are chosen and how transitions are made [P119].

#### Evaluation covers beat alignment, transition artifacts, and blinded style preference.

Teams measure beat alignment between movement accents and audio beats, transition jerk or foot sliding, and blinded style preference [P119].

#### Deliverables include a demo, scored clips, and scoring scripts.

The project requires a browser or recorded demo, 8–12 scored clips per condition, and the scoring scripts [P119].

#### A research question asks whether audio plus style conditioning improves over beat-matched retrieval.

The research question asks whether conditioning on audio plus a short style instruction improves beat alignment and blinded style preference over beat-matched retrieval [P110].



## C0221 · Level 1 · 13 entities

### Dialect and Minority-Language Audit of 2026 Models: Replication Task

This project track asks students to replicate two prior designs—Ahia et al. (EMNLP 2023) on token cost and result quality across languages, and Hofmann et al. (Nature 2024) on harsher judgments for African American English writers—for languages close to them. It uses matched-guise probing with identical content in two language varieties and decisions that should not change.

#### Replicate both prior designs for a chosen nearby language.

The track instructs replicating both designs for languages close to the student, listing 粤语, 闽南语, 客家话, 藏语, 维吾尔语, 壮语, or a Southeast Asian language [P239].

#### Compare chosen varieties against Mandarin and English.

The replication is framed against Mandarin and English as the comparison languages [P239].

#### Use matched-guise probing with invariant decisions.

The method is matched-guise probing: same content, two language varieties, and decisions (job, credit, medical urgency) that should not change [P239].

#### Prior findings motivate the audit.

Ahia et al. (EMNLP 2023) showed speakers of many languages pay more tokens for worse results, and Hofmann et al. (Nature 2024) showed models judge people more harshly when they write in African American English [P239].



## C0222 · Level 1 · 19 entities

### B6 Twist on SFT/RL: Matched-Compute Variant Study

The B6 track asks students to pick one SFT or RL ingredient, propose their own variant, and show at matched compute whether it helps and why, explicitly not as a reproduction [P079]. Deliverables compare the unmodified baseline recipe, the published variant, and the student's twist under shared conditions plus an ablation [P084].

#### The twist must be the research question, not a reproduction.

Students pick one ingredient of SFT or RL, propose a variant of their own, and show at matched compute whether it helps and why; the guide states this is not a reproduction and that the student's own twist should be the research question [P079].

#### Comparison requires matched base model, data, GPU hours, and seeds.

The unmodified baseline recipe, the published variant, and the twist are compared with the same base model (for example Qwen3-0.6B or 1.7B), same data, GPU hours, and seeds, plus one ablation removing the part of the twist believed to matter [P084].

#### Evaluation spans accuracy, Pass@k, OOD, entropy, and cost.

Measurements include accuracy and Pass@k on MATH-500, GSM8K or a code set (checking whether the gain survives at large k), an out-of-distribution set, entropy and response length during training, and GPU hours and peak memory per point gained [P084].

#### Deliverables include diff, configs, seeds, curves, and an explanation.

Required outputs are the diff against the baseline trainer (ideally a few dozen lines), configs, seeds, learning and entropy curves, and one paragraph explaining why the change works or fails [P084].

#### Scope fits four weeks and one GPU.

The guide notes several highly cited post-training results of 2024–2026 are changes of a few lines (which tokens receive gradient, which problems are sampled, how the loss is normalised), so the format fits four weeks and one GPU; students choose one family, read its starting points, and make their twist the research question [P079].



## C0223 · Level 1 · 6 entities

### AceGPT and Arabic Localisation in the NLP Course Project Guide

The guide identifies AceGPT as lab work on Arabic localisation, tied to NAACL 2024 and NeurIPS 2024, and to vocabulary expansion and native alignment for Arabic. It appears as a possible starting point for a dialect and minority-language audit and is paired with brief B7.

#### AceGPT is described as Arabic localisation work with NAACL 2024 and NeurIPS 2024 venues.

The guide lists AceGPT as Arabic localisation associated with NAACL 2024 and NeurIPS 2024 [P252].

#### AceGPT is characterised as lab work involving vocabulary expansion and native alignment for Arabic.

It is labelled as the lab's own work on vocabulary expansion and native alignment for Arabic [P241].

#### AceGPT is offered as a starting point for a dialect and minority-language audit of 2026 models.

The E2 topic lists AceGPT among its starting points and notes that it pairs with B7 [P241].

#### AceGPT is referenced as Arabic localisation under brief B7/E2 among other lab work.

The lab overview cites AceGPT as Arabic localisation for B7/E2 [P340].

#### Teams may request a scoped sub-task from TAs during office hours if they want to extend lab work.

The guide states that teams wanting to extend a lab benchmark or environment can ask TAs for a scoped sub-task during office hours [P340].



## C0224 · Level 1 · 18 entities

### E2 Dialect and Minority-Language Cost Audit of 2026 Models

Project E2 compares four models (two API, two open) on matched content across language varieties, measuring tokens per sentence, latency, price per task, task accuracy, and the decision gap between varieties with confidence intervals. It delivers a parallel probe set with native-speaker validation, audit scripts, and a cost-and-quality table per variety [P240].

#### Core measurement and deliverables

The audit measures tokens per sentence, latency and price per task, task accuracy, and the decision gap between varieties with confidence intervals, plus agreement of two native-speaker raters on answer quality; deliverables are the parallel probe set with native-speaker validation, audit scripts, and a cost-and-quality table per variety [P240].

#### Intervention conditions

A tokenizer-level intervention (byte-fallback, vocabulary extension) or a prompt-level one (translate-then-answer) serves as the fix condition [P240].

#### Starting points and pairing

The project starts from Ahia et al., matched-guise probing code, Petrov et al. (NeurIPS 2023, tokenizers introduce unfairness), AceGPT, and IrokoBench as a format reference, and pairs with B7 [P241].

#### Replication scope and matched-guise design

Ahia et al. (EMNLP 2023) showed speakers of many languages pay more tokens for worse results; the design is to replicate both that and Hofmann et al. (Nature 2024) for languages close to the student (e.g., 粤语, 闽南语, 客家话, 藏语, 维吾尔语, 壮语, or a Southeast Asian language) against Mandarin and English, using matched-guise probing with the same content, two varieties, and decisions (job, credit, medical urgency) that should not change [P239].



## C0225 · Level 1 · 13 entities

### B9 Fixed LoRA Budget Allocation Study Guide

The B9 track asks students to compare uniform LoRA ranks against attention-, MLP-, or late-layer-favouring allocations at a fixed trainable-parameter budget, and to include LoRA vs. QLoRA vs. adapters under one evaluation protocol [P088]. Deliverables are configs and a results table, starting from PEFT, Prefix-Tuning, and Tutorial 2 (LoRA/QLoRA) [P088].

#### Allocation schemes must be compared at equal parameter count.

The guide states that allocation schemes should be compared at equal parameter count, given a fixed number of trainable parameters [P088].

#### Evaluation should measure accuracy, memory, training time, and seed variance.

The B9 description lists task accuracy, memory, training time, and variance across seeds as measures [P088].

#### LoRA, QLoRA, and adapters belong under one evaluation protocol.

The track asks to include LoRA vs. QLoRA vs. adapters under one evaluation protocol, as in the Tsinghua AML week-14 assignment [P088].

#### Deliverables are configs and a results table.

The guide specifies delivering configs and a results table for B9 [P088].

#### Starting resources are PEFT, Prefix-Tuning, and Tutorial 2.

The B9 passage says to start from PEFT, Prefix-Tuning, and Tutorial 2 (LoRA/QLoRA) [P088].



## C0226 · Level 1 · 7 entities

### Kimi K3 CPU Inference with NVMe Expert Streaming

A bonus project option, kimi-k3-in-c, runs the 2.78-trillion-parameter Kimi K3 on one CPU in portable C99 without GPU or BLAS. Only 16 of 896 experts fire per layer, keeping the dense trunk in RAM while 1.45 TB of routed 4-bit experts stream from NVMe through an LRU cache with prefetching.

#### The project targets single-CPU inference in portable C99 with no GPU and no BLAS.

The bonus track kimi-k3-in-c runs the 2.78-trillion-parameter Kimi K3 on one CPU in portable C99, with no GPU and no BLAS [P268].

#### Sparse expert activation enables a memory split between dense trunk and streamed experts.

Only 16 of 896 experts fire per layer (about 104B active parameters), so the dense trunk stays in RAM while the 1.45 TB of routed 4-bit experts stream from an NVMe drive through an LRU cache with prefetching [P268].

#### Output is byte-identical across RAM budgets, with only speed changing.

The output is byte-identical from 8 GB of RAM (about 26 s per token) to 128 GB (about 6 s), and only the clock changes [P268].

#### Allocation strategy mattered more than capacity in the project's own measurements.

Its own measurements show allocation beats capacity: at 128 GB, giving the trunk memory before the expert cache was worth 1.69× [P268].



## C0227 · Level 1 · 15 entities

### F6 Edge Real-Time Pipeline: Memory-Budget Findings from kimi-k3-in-c

The F6 bonus track centers on kimi-k3-in-c, which runs the 2.78-trillion-parameter Kimi K3 on one CPU in portable C99 with no GPU or BLAS. Its documented measurements show byte-identical output from 8 GB to 128 GB of RAM, with only speed changing.

#### kimi-k3-in-c runs Kimi K3 on a single CPU in portable C99 without GPU or BLAS.

Only 16 of 896 experts fire per layer (about 104B active parameters); the dense trunk stays in RAM while 1.45 TB of routed 4-bit experts stream from NVMe through an LRU cache with prefetching [P268].

#### Output is byte-identical across memory budgets, but speed varies.

Output is byte-identical from 8 GB of RAM (about 26 s per token) to 128 GB (about 6 s per token); only the clock changes [P268].

#### Allocation policy mattered more than total capacity in the project's own measurements.

At 128 GB, giving the trunk memory before the expert cache was worth 1.69×, supporting the claim that allocation beats capacity [P268].

#### The bonus asks students to reproduce the idea on smaller mixture-of-experts models and test one policy.

Suggested models are OLMoE-1B-7B and Qwen3-30B-A3B; proposed policies include frequency-based caching, prefetching the next layer's experts from the router, a different trunk/cache split, or lower-precision experts, plotting tokens per second against gigabytes of RAM [P269].

#### Starting resources include kimi-k3-in-c, Kimi K3 weights, and smaller mixture-of-experts models.

kimi-k3-in-c is described as Kimi K3 inference in C99 on one CPU with 8.24 GB peak RAM, Apache-2.0, and a README documenting every measurement; Kimi K3 weights are 1.56 TB, so students should check their disk first; smaller mixture-of-experts options are OLMoE and Qwen3-30B-A3B [P271].



## C0228 · Level 1 · 20 entities

### F6 Edge Real-Time MoE Pipeline: Measurement and Trade-off Reporting

The F6 track asks students to reproduce a mixture-of-experts idea on a model that fits their disk and test one self-designed policy, then compare configurations under the same budget. Deliverables include a runnable app and a trade-off table.

#### Model and policy scope for F6

F6 targets a mixture-of-experts model that fits your disk, naming OLMoE-1B-7B and Qwen3-30B-A3B, and asks for one policy of your own chosen from frequency-based caching, prefetching the next layer's experts from the router, a different trunk/cache split, or lower-precision experts [P269]. The plot requested is tokens per second against gigabytes of RAM [P269].

#### Core measurements and deliverables

Configurations are compared under the same budget, measuring end-to-end latency, memory, accuracy on a fixed task set, and battery or power if possible; the deliverable is a runnable app and the trade-off table [P270].

#### Bonus comparison and extra metrics

For the bonus, LRU caching is compared against the student's cache or prefetch policy at three or four memory budgets on the same prompts, checking that output stays identical [P270]. Bonus metrics are resident cache hit rate, share of wall-clock spent on disk reads, and tokens per second per GB of RAM [P270].

#### Related F8 schedule and recommendation format

The F8 on-device benchmark track, not F6, specifies a recommended configuration per latency target and a Week 4 table, recommendation, and write-up [P274]. F8 also lists time to first token, decode tokens per second, peak memory, energy per 100 tokens, accuracy, and thermal throttling over a 10-minute run [P274].



## C0229 · Level 1 · 4 entities

### F6 Edge Real-Time Pipeline: Memory-Budget Comparison and Bonus Cache Policy Evaluation

The F6 track concerns an edge real-time pipeline with limited memory, comparing configurations under the same budget. A bonus option compares LRU caching against your own cache or prefetch policy at three or four memory budgets on the same prompts, checking that output stays identical.

#### Compare configurations under an identical memory budget.

The guide specifies comparing configurations under the same budget for the F6 edge real-time pipeline with limited memory [P270].

#### Bonus comparison: LRU caching versus your cache or prefetch policy across three or four memory budgets.

For the bonus, the guide proposes LRU caching vs. your cache or prefetch policy at three or four memory budgets, on the same prompts [P270].

#### Output must stay identical across the compared configurations.

The comparison checks that the output stays identical when running the same prompts [P270].

#### Required measurements include end-to-end latency, memory, accuracy on a fixed task set, and battery or power if possible.

The guide lists measuring end-to-end latency, memory, accuracy on a fixed task set, and battery or power if possible [P270].

#### Bonus metrics cover cache hit rate, disk-read wall-clock share, and tokens per second per GB of RAM; deliverables are a runnable app and trade-off table.

For the bonus, the guide adds resident cache hit rate, the share of wall-clock spent on disk reads, and tokens per second per GB of RAM, with deliverables of a runnable app and the trade-off table [P270].



## C0230 · Level 1 · 21 entities

### C10 JEPA-Style World Model: Latent Planning vs. LLM Planner

Project C10 proposes training or fine-tuning a compact predictive model in one small environment and comparing a latent planner against an LLM that chooses the next action from a text description. It is motivated by the slow planning of language models versus millisecond-scale decisions needed by game NPCs, drones, or robot grippers.

#### C10's comparison is scoped to one small environment

The project is set in a single small environment—PushT, a MetaWorld task, or a 2D game you write—where a compact predictive model is trained or fine-tuned and a latent planner is compared against an LLM choosing the next action from a text description [P135].

#### V-JEPA 2 is cited as a latent-space video world model with an action-conditioned head

V-JEPA 2 (June 2025) learns a video world model by predicting in latent space and plans by rolling out candidate actions with a 300M-parameter action-conditioned head; DreamerV3 and TD-MPC2 are named as model-based RL references [P135].

#### Starting resources include jepa-wms, jepa.cpp, DreamerV3, TD-MPC2 and DreamDojo

Suggested starting points are V-JEPA 2 (paper 2506.09985), jepa-wms (covering PushT, MetaWorld and DROID checkpoints), jepa.cpp (V-JEPA 2-AC on a CPU), DreamerV3, TD-MPC2, DreamDojo (NVIDIA, open-source robot world model at 10 FPS, Feb. 2026), and the CS25 world-modeling talk [P137].

#### A related research question asks where latent MPC beats an LLM planner and whether combining them helps

For a real-time decision task, the question is where a small latent world model with model-predictive control beats an LLM planner, and whether combining them (LLM sub-goals, latent execution) keeps the best of both [P111].

#### On-device and XR materials list overlapping world-model resources

The on-device and XR section lists MLC-LLM, ExecuTorch, MNN-LLM, Android AICore (Gemma 4), Gemma 4 E2B/E4B, WebXR, A-Frame, Immersive Web Emulator and LLMR, and lists V-JEPA 2, jepa-wms, DreamDojo and DreamerV3 as world models [P350].



## C0231 · Level 1 · 11 entities

### Model Selection and Logging Guidance in NLP Course Project Guide

The guide encourages using the strongest accessible model as planner, coder, judge, or research assistant, including API models like Claude Opus 5.5 or strong open-weight models, and requires logging model version and role in every experiment. It also lists frontier, open-weight, and small one-GPU model options.

#### Strong models are encouraged for multiple roles, with logging required

The guide encourages using the strongest accessible model as planner, coder, judge, or research assistant, such as an API model like Claude Opus 5.5 or a strong open-weight model like GLM-5.x or Qwen3-VL served locally, and requires logging the model version and role in every experiment [P014]. A separate passage similarly lists Claude Opus 5.5 and other frontier models as planner, coder, judge, and says to log model and role [P342].

#### Verification is required where models write code or judge outputs

Where a model writes code or judges outputs, the guide says to verify with executable tests, ground truth, or a human audit of a sample [P014].

#### Hosted competitions restrict models and tools to organizer allowances

For hosted competitions, only the models and tools the organizer allows should be used [P014].

#### Reports must describe material generative AI uses

The report must describe material uses of generative AI in coding, data, evaluation, and writing [P014].

#### Model options span frontier APIs, open weights, and small one-GPU models

The listed options include API frontier models such as Claude Opus 5.5, open weights such as GLM-5.x (MIT for most releases), Qwen3.x, DeepSeek, and Gemma 4, and small models for one GPU: Qwen3-0.6B/1.7B/4B, Gemma 4 E2B/E4B, SmolLM, and the Tutorial 2 bases [P342].



## C0232 · Level 1 · 8 entities

### World Models in 2026: Closed and Open Options for Track C

A background passage lists 2026 world models, distinguishing closed models that set the bar from open ones that can be built on. A separate project option proposes a small JEPA-style world model for fast latent planning.

#### Closed models set the performance bar while open models are buildable

The passage states closed models set the bar, and names DreamDojo, HY-World and V-JEPA 2 as open models you can build on [P139].

#### Genie 4 is a research preview with real-time text steering and native audio

Genie 4 (DeepMind, Oct. 27, 2026) is described as a research preview offering real-time steering by text and native audio [P139].

#### Other listed models carry specific specs

Runway GWM Worlds 2 is listed at 720p, 24 fps with arbitrary actions; PixVerse R2 is publicly playable; Overworld is local-first at 60 fps [P139].

#### DreamDojo is an open-source robot world model at 10 FPS

DreamDojo is identified as an NVIDIA open-source robot world model at 10 FPS, dated Feb. 2026 [P137], and is also listed among world models for on-device and XR [P350].

#### A project option proposes a small JEPA-style world model for fast decisions

Option C10 proposes a small JEPA-style world model that decides fast, comparing latent planning against an LLM planner, starting from V-JEPA 2, jepa-wms, jepa.cpp, DreamerV3, TD-MPC2 and DreamDojo [P137].



## C0233 · Level 1 · 25 entities

### F8 On-Device Benchmark: Runtimes, Quantization, and Speculative Decoding

The F8 project asks teams to measure and then improve a small model on a phone or laptop, comparing runtimes and quantization levels on the same model and prompts. A fixed task set and measurement script make numbers comparable across teams.

#### F8 compares six runtimes and three quantization levels, with and without speculative or n-gram drafting.

The benchmark spans llama.cpp, MLC-LLM, ExecuTorch, MNN-LLM, MLX and Android AICore, plus Q8, Q4 and 2-bit quantization, on the same model and prompts [P274]. Gemma 4 in Android AICore and Gemma 4 E2B/E4B are listed starting points [P275].

#### F8 measures six metrics, including energy per 100 tokens and thermal throttling over a 10-minute run.

Metrics are time to first token, decode tokens per second, peak memory, energy per 100 tokens (battery API or USB power meter), accuracy on the task set, and thermal throttling over a 10-minute run [P274].

#### The research question is a protocol, not a demo, and asks what each setting costs in accuracy and battery.

The question is which runtime, quantization, context length and speculative-decoding setting meets a stated latency target on your device, and what each setting costs in accuracy and battery [P273]. A fixed task set of 50 prompts (QA, summarisation, a tool call, one image) and a fixed measurement script make numbers comparable across teams [P273].

#### The four-week schedule runs from one runtime to other runtimes and quantizations, then speculative decoding, energy and throttling.

Week 1 covers the task set, measurement script and one runtime; Week 2 other runtimes and quantizations; Week 3 speculative decoding, energy and throttling; Week 4 the table, recommendation and write-up [P274]. Deliverables are a measurement script anyone can run on their phone, the trade-off table, and a recommended configuration per latency target [P274].

#### Quoted on-device numbers are starting points to reproduce, not results to cite.

Gemma 4 E2B (2.3B effective, audio and vision input, Apache-2.0) runs on an iPhone 17 Pro at roughly 40 tokens per second with MLX [P273]. Numbers quoted from posts, such as M5 Max community benchmarks vs. the "4×" claim, should be reproduced with the F8 protocol before citing them [P280].



## C0234 · Level 1 · 31 entities

### C4 Visual Personal Assistant: Memory and Ambiguity Design Choices

Track C4 asks teams to build a small first-person visual assistant and study a single design choice, using a first-person video stream and a memory of timestamped observations [P121]. The brief compares memory and ambiguity strategies and specifies accuracy, latency, memory size, and token measurements [P122].

#### C4's input and state are a first-person video stream and a memory of timestamped observations.

The brief specifies a first-person video stream (own consented recordings or EgoLife/Ego4D clips) as input and a memory of timestamped observations as state [P121].

#### C4 distinguishes three request types, including ambiguous ones where asking may be the right move.

Requests are about now, about the past, and ambiguous ones such as 'is that one cheaper?', where the right move may be to ask which object the user means [P121].

#### C4 compares memory strategies and ambiguity strategies as design options.

Memory options are current frame only, uniformly sampled frames in a long-context model, and retrieval over a timestamped memory of captions and objects; ambiguity options are best guess, always ask, and ask only when more than one candidate remains plausible after grounding [P122].

#### C4's evaluation measures accuracy, latency, memory size, tokens, and ambiguity outcomes.

It measures accuracy on 100–200 held-out questions with gold answers from annotated timestamps, latency per answer, memory size, and tokens per hour of video; for ambiguous requests, correct selections and questions asked [P122].

#### C4's four-week schedule and starting resources are specified, and it pairs with C16 and D1.

Week 1 covers the video source, 150 questions, and a frame-only baseline; Week 2 long-context and memory variants; Week 3 the ambiguous set and ask-when-ambiguous trigger; Week 4 demo, replays, and write-up, starting from EgoLife, Ego4D, VideoLLM-online, Project Astra, Qwen3-VL, and LongLLaVA, pairing with C16 and D1 [P124].



## C0235 · Level 1 · 22 entities

### A2 GameCraft-Bench AI Workflow Project Guide

The A2 project compares a direct build agent, plan-then-build, and plan-build-replay-repair on a fixed subset spanning two or three families at a matched token or time budget. It measures project launch rate, implemented mechanics, held-out replay completion, and cost per playable project.

#### Three agent variants are compared on a fixed subset

The project compares a direct build agent, plan-then-build, and plan-build-replay-repair on a fixed subset spanning two or three families at a matched token or time budget [P040].

#### Four measures and four deliverables are specified

It measures project launch rate, implemented mechanics, held-out replay completion, and cost per playable project, and delivers launchable projects, replays, a failure taxonomy, and the harness configuration [P040].

#### Four-week schedule with a repository starting point

Week 1 is install and reproduce one task, Week 2 implement the three agent variants, Week 3 run the fixed subset, and Week 4 replays and failure analysis, starting from the GameCraft-Bench repository, website with demos and leaderboard, paper, and Godot 4 [P040].

#### Research questions on feedback, planning, and revision

The track asks which feedback kind matters and gives the largest gain per extra call, whether staged planning beats a direct build agent on executable realization rather than code volume, and whether an agent revises a mechanism better seeing measured constraint violations than only "failed" [P032].

#### Sealed-evaluation transfer question

Under a sealed evaluation, the track asks whether iterative revision that keeps successful changes transfers to hidden data or overfits the visible split [P032].



## C0236 · Level 1 · 5 entities

### Community Report: API Spend, Compute Options, and Project Scope in the NLP Course Guide

The guide addresses reasonable API spend, AI coding agents, continuing prior research, and compute resources. It also describes a lab project comparing build-agent variants on GameCraft-Bench under a matched budget.

#### API spend should be planned in the proposal and reported in the paper, with a matched-budget design keeping spend predictable.

The FAQ says to plan API spend in the proposal and report it in the paper, and that a matched-budget design keeps spend predictable; most projects fit a modest budget because the held-out set is small and fixed [P361][P362].

#### AI coding agents are expected, with human responsibility for design and claims and verification via tests.

The guide answers yes to using AI coding agents and expects it, while requiring material uses be described in the report, humans remain responsible for experimental design and claims, and generated code be verified with tests [P361][P362].

#### Continuing one's own thesis or lab research is allowed only if the four-week study is a clearly delimited piece with its own baseline and comparison and the team's own contribution is identified versus prior work.

The FAQ permits continuing thesis or lab research under those conditions, including identifying the team's own contribution versus prior work by the team or collaborators outside the course [P361][P362].

#### Compute options include Kaggle, Colab, AutoDL, Hugging Face Spaces, and Modal, with early teaching-team contact if a brief needs more than one GPU for days and a small-scale version planned first.

The compute passage lists Kaggle free T4/P100 sessions (about 30 GPU hours per week), Colab, AutoDL, Hugging Face Spaces, and Modal, and advises asking the teaching team early if a brief needs more than one GPU for days while planning the small-scale version first [P351].

#### The GameCraft-Bench lab project compares three agent variants at a matched token or time budget and measures launch rate, implemented mechanics, held-out replay completion, and cost per playable project.

The A2 project compares a direct build agent, plan-then-build, and plan-build-replay-repair on a fixed subset spanning two or three families at a matched token or time budget, measuring those four outcomes and delivering launchable projects, replays, a failure taxonomy, and the harness configuration [P040].



## C0237 · Level 1 · 10 entities

### Part 2 Tracks: Evaluation Artifacts, HCI Demos, and Dataset/Evidence Briefs

Part 2 of the course builds artifacts that training and retrieval depend on, including stage-formatted datasets, provenance-bearing corpora, auditable evidence chains, and AI-constructed verified corpora [P174]. The C HCI track's Part 2 builds interactive teaching material and asks when an assistant should ask, remember or stay quiet [P104].

#### Part 2 of the evaluation/datasets track produces training and retrieval artifacts.

Part 2 builds datasets in the format each stage expects, corpora with provenance, auditable evidence chains, and corpora AI helped construct and a verifier checked [P174]. Every brief runs on an API model or CPU and ends with a released artifact and matched comparison [P174].

#### The C HCI Part 2 focuses on interactive teaching material and assistant behavior.

Part 2 takes a concrete piece of teaching material and builds something a learner can watch, rotate or experiment with, asking when an assistant should ask, remember or stay quiet [P104].

#### Both C HCI parts end in a demo graded on controlled comparison.

Both parts end in a demo and are graded on the controlled comparison behind it: fix the scene or lesson, hold out tasks, score with an independent checker, and measure interaction as task success, fidelity and transfer rather than engagement [P105].

#### Dataset track outputs include a data card, loader, validation script and one experiment.

The output is a released dataset or corpus with a data card, a loader, a validation script, and one experiment that shows what it changes [P204]. Each training stage wants a different artifact, such as documents for pre-training or rubrics for judges [P204].

#### A visual personal assistant brief pairs with ask-when-ambiguous and long-context work.

The C4 brief includes an ambiguous set and ask-when-ambiguous trigger in Week 3, and pairs with C16 (when should an assistant ask?) and D1 (long-context failures) [P124].



## C0238 · Level 1 · 4 entities

### Visual Personal Assistant Project: Smart Glasses and Phone Cameras

The C4 project asks students to build a small visual personal assistant that processes a first-person video stream and maintains a memory of timestamped observations. Students study a single design choice within this project.

#### Project scope and example devices

The C4 visual personal assistant project is framed around smart glasses and phone cameras, naming Meta's Ray-Ban glasses, Gemini Live with camera sharing, and DeepMind's Project Astra as examples of devices that turn the assistant into something that watches your day with you [P121].

#### Input data options

The project input is a first-person video stream, which may come from the student's own recordings with consent or from clips from EgoLife or Ego4D [P121].

#### State representation

The assistant's state is specified as a memory of timestamped observations [P121].

#### Three request types

The project defines three kinds of request: about now (e.g., "what does this label say?"), about the past (e.g., "where did I leave my keys?", "how many coffees today?"), and ambiguous ones (e.g., "is that one cheaper?") where the right move may be to ask which object the user means [P121].

#### Single design choice focus

Students build a small assistant and study a single design choice, rather than the full system [P121].



## C0239 · Level 1 · 12 entities

### Part 1 Evaluation Track: Fresh Tests for Frontier-Model Failures

Part 1 of the evaluation track builds evaluations that expose specific failures of today's strongest models, scored with domain-expert rubrics. The guide notes classic benchmarks are saturated and contaminated, making small fresh tests the valuable contribution.

#### Part 1 evaluation targets specific failures of strong models

Part 1 builds evaluations that can show a specific failure of today's strongest models across areas including culture, humour, logic, long context, injection, and machine-written text [P174]. Lecture 8's list maps where the strongest models stumble, covering Chinese culture and idioms, regional stereotypes, sense-making, formal logic, humour, vision and speech, long context, emotional intelligence, multi-turn dialogue, and ethics [P175].

#### Classic benchmarks are saturated and contaminated

The guide states that in 2026 classic benchmarks are saturated and contaminated, so the valuable contribution is a small, fresh test demonstrating a specific failure [P175].

#### Scoring must be trustworthy via executable checks, ground truth, or expert rubrics

Tests should be scored in a way a reader can trust: executable checks, ground truth, or rubrics written by people who know the domain, with HealthBench's 262 physicians cited as the template [P175]. Part 1 scores evaluations with rubrics written by domain experts [P174].

#### Every brief ends with a released artifact and matched comparison

Every brief in this track runs on an API model or a CPU and ends with a released artifact and a matched comparison [P174].



## C0240 · Level 1 · 17 entities

### B1: From-Scratch Data-Intervention Experiment Up to 0.5B

B1 compares random sampling against a single data intervention under a fixed token budget, holding architecture, tokenizer and optimizer fixed, starting small and scaling to 0.5B only if throughput and compute permit [P071]. A related compute check notes 0.5B on a Chinchilla-style budget needs several GPU-days [P067].

#### B1's core comparison is baseline data versus one intervention at the same token count.

The intervention options are deduplication, an educational-quality filter, or a different code fraction, with architecture, tokenizer and optimizer fixed [P071]. Two seeds are used at the small scale [P071].

#### The 0.5B run is conditional, not required.

Both conditions run at 0.5B only if measured throughput and available compute permit [P071]; a complete small-scale result beats an unfinished large one [P067].

#### B1 specifies measurements and deliverables.

Measure held-out loss curves, one downstream task, measured tokens per second and peak memory; deliver configurations, matched checkpoints or logs, and a scaling note on what 0.5B would cost [P071].

#### B1's schedule and starting resources are given.

Week 1 covers tokenizer, model, data loader and throughput; Week 2 baseline plus small intervention run; Week 3 seeds, downstream eval, optional larger run; Week 4 curves, cost table, write-up [P072]. Starting points include Chinchilla, nanochat, CS336 assignment repos, FineWeb-Edu, and datatrove for dedup and filtering [P072].

#### Compute reality check for the 0.5B scale.

A 0.1B model on 1–2B tokens trains in hours on one 24 GB GPU, while 0.5B on a Chinchilla-style token budget needs several GPU-days; establish throughput on the small model first [P067].



## C0241 · Level 1 · 18 entities

### D12 Reproducible Data Pipeline: Cleaning, Deduplication, and Downstream Evaluation

The D12 project asks students to build a reproducible web or text cleaning pipeline covering extraction, language ID, deduplication, quality scoring, and PII/toxicity checks, then evaluate the choices downstream on a small training run or an existing model's fine-tune [P212]. Deliverables include scripts, data cards, and ablations, with suggested starting points of datatrove, the Dolma toolkit, and synthetic data for instruction tuning [P212].

#### Pipeline scope and downstream evaluation

The pipeline should include extraction, language ID, deduplication, quality scoring, and PII and toxicity checks, with choices evaluated downstream on a small training run or an existing model's fine-tune [P212]. Measurements include coverage and quality scores, downstream gain, and PII and toxicity leakage [P212].

#### Policy comparison at matched output size

Students compare two deduplication or filtering policies at the same output size [P212]. This is a proposed comparison, not a stated result.

#### Hardest SFT example selection question

A research question asks whether training on the 20% of examples the model gets wrong beats training on all of them at matched steps [P223]. This is posed as a question, not a finding.

#### Train–test overlap audit option

Auditing train–test overlap is listed as an alternative, and a related research question proposes auditing overlap in a popular public dataset and publishing the cleaned split [P212][P223].

#### Required deliverables

The project requires scripts, data cards covering sources, licenses, and risks, and ablations [P212]. Suggested starting resources are datatrove, the Dolma toolkit, and synthetic data for instruction tuning [P212].



## C0242 · Level 1 · 16 entities

### D13 Dataset Build and Release: Stage-First Workflow and Deliverables

D13 requires building and releasing a training dataset for one stage in that stage's expected format, choosing the stage first because format and quality checks follow from it. The four-week plan runs from stage/domain selection and a 500-item pilot through scaling, a matched-size training comparison, and a card, release and write-up.

#### Stage selection precedes domain choice and dataset construction of 2k–50k items with provenance.

The guide says to choose the stage first because format and quality checks follow from it, then pick a domain or audience nobody has covered well, and build 2k–50k items with provenance [P213].

#### Row formats and quality checks are stage-specific, with public examples per stage.

Pre-training rows are one document per row with text, source, url, date and license, checked via language ID, deduplication, quality classifier, PII removal, contamination and mixing ratios; SFT uses messages with a chat template or prompt/response pairs; preference uses prompt/chosen/rejected or ranked lists; RL uses prompt/answer/verifier; agent trajectories use prompt, tool schemas, action/observation turns and an outcome label [P214][P215].

#### Validation is by training a small model on the new data against the same model on an existing dataset of the same size.

The dataset is validated by training a small model on your data versus the same model on an existing dataset of the same size [P213]; the comparison uses the same stage and size, same base model and training recipe, plus an ablation removing the main quality check, measuring downstream task score, contamination rate, validator rejection rate, cost per item and a data-card checklist score [P216].

#### The four-week schedule sequences pilot, scale, comparison and release.

Week 1 covers stage, domain, format validator and a 500-item pilot; Week 2 scales to the full set with checks; Week 3 is the matched-size training comparison; Week 4 is card, release and write-up [P217].

#### Delivery is on Hugging Face with a card, scripts and the comparison.

The dataset is delivered on Hugging Face with a card, the generation and validation scripts, and the matched-size comparison [P216]; starting resources include datatrove, the Dolma toolkit, dataset cards, synthetic data for instruction tuning, K2 Horizon's open pre- and post-training data pipelines (Oct. 2026) and Tutorial 2 for the training check [P217].



## C0243 · Level 1 · 7 entities

### D13 Training Dataset Release: Matched-Size Comparison and Ablation Requirements

The D13 project requires building and releasing a training dataset for one stage in that stage's expected format, with rubric/judge data structured as prompt, response, and rubric criteria. Evaluation must compare the dataset against an existing same-stage, same-size dataset using the same base model and training recipe, plus an ablation removing the main quality check.

#### D13 specifies a matched-size comparison against an existing dataset of the same stage and size, same base model, and same training recipe.

The comparison is explicitly constrained to an existing dataset of the same stage and size, with the same base model and training recipe [P216].

#### D13 requires an ablation that removes the main quality check.

Alongside the matched-size comparison, the project calls for an ablation removing the main quality check [P216].

#### D13 lists five measures: downstream task score, contamination rate, validator rejection rate, cost per item, and a data-card checklist score.

These five measures are named for the D13 evaluation, with the data-card checklist covering sources, licenses, risks, and intended use [P216].

#### D13 deliverables include the dataset on Hugging Face with a card, generation and validation scripts, and the matched-size comparison.

The release package is specified as the dataset on Hugging Face with a card, the generation and validation scripts, and the matched-size comparison [P216].

#### D7 separately measures cost per item and contamination signal, but its comparison setup differs from D13's.

D7 compares three frontier API models and one strong open model with and without chain-of-thought, and measures cost per item and a contamination signal via truncated-item continuation; this is a distinct track from D13's matched-size comparison [P191].



## C0244 · Level 1 · 5 entities

### Pre-training Data Format and Processing in the NLP Course Project Guide

The guide's D13 stage asks students to build and release a training dataset for one stage in that stage's expected format, with pre-training/continued pre-training using one document per row. It lists processing tasks and example datasets for that track.

#### Pre-training/continued pre-training documents use a fixed per-row schema.

D13 specifies one document per row with fields `{text, source, url, date, license}` for the pre-training/continued pre-training stage [P214].

#### Pre-training processing tasks are enumerated.

The listed tasks are language ID, exact + near deduplication, quality classifier, PII removal, contamination against eval sets, and mixing ratios [P214].

#### Example datasets are named for the pre-training track.

FineWeb-Edu, Dolma, and Nemotron-CC are given as examples for the pre-training/continued pre-training row [P214].

#### FineWeb-Edu and datatrove appear as starting resources.

The B1 from-scratch experiment suggests starting from Chinchilla, nanochat, CS336 assignment repos, FineWeb-Edu, and datatrove for dedup and filtering [P072]; FineWeb-Edu and datatrove are also listed among data tools [P346].

#### Nemotron-CC is tied to rephrasing into textbook style in the RAG corpus part.

Part two of D14 asks whether AI can construct corpus text by rephrasing documents into textbook style, citing Nemotron-CC and Cosmopedia, with a verifier checking every generated claim against the source corpus [P219].



## C0245 · Level 1 · 11 entities

### B2 Track: Train and Profile a Small Language Model from Scratch

The B2 track adapts the Stanford CS336 sequence to build a tokenizer, decoder, optimizer, and training loop from scratch, then run a clean experiment comparing two model sizes at matched approximate compute or varying one throughput setting with the model held fixed. Deliverables are configurations, logs, and a profiling summary.

#### B2 requires building the full CS336 pipeline yourself before experimenting.

The track says to follow the CS336 sequence—tokenizer, decoder, optimizer, training loop—all written by you, then run a clean experiment [P073].

#### The clean experiment offers two alternative designs.

Either two model sizes at a matched approximate compute budget, or one throughput setting (sequence length, batch size, attention kernel, mixed precision) varied with the model held fixed [P073].

#### Measurements include held-out loss, throughput, memory, and optional 0.5B budget.

Measure held-out loss, actual tokens per second, peak memory, and the measured budget for any optional 0.5B run [P073].

#### Deliverables and starting resources are specified.

Deliver configurations, logs, and a profiling summary, starting from CS336 Spring 2026 lectures (YouTube; Chinese subtitles on Bilibili) and torch.profiler [P073].

#### The track's research questions concern data interventions and model-size comparisons.

At a fixed token budget, what one data intervention (deduplication, quality filtering, a code-to-text mixture change) does to held-out loss and a downstream task; and for two model sizes at matched approximate compute, which wins and whether the answer changes with the data mixture [P068].



## C0246 · Level 1 · 5 entities

### CS336 From-Scratch Language Model Training and Profiling Report

The guide describes two related from-scratch language model tracks: B2 requires building the CS336 sequence (tokenizer, decoder, optimizer, training loop) and profiling a small model, while B1 schedules a from-scratch path toward an optional 0.5B training experiment.

#### B2 requires implementing the full CS336 sequence yourself.

B2 says to follow the CS336 sequence: tokenizer, decoder, optimizer, training loop, all written by you [P073].

#### B2's clean experiment is either two model sizes at matched approximate compute or one throughput setting varied with the model fixed.

The experiment compares two sizes at matched compute, or varies one throughput knob (sequence length, batch size, attention kernel, mixed precision) with the model held fixed [P073].

#### B2 measures held-out loss, actual tokens per second, peak memory, and the measured budget for any optional 0.5B run.

These are the listed measurements, including the measured budget for any optional 0.5B run [P073].

#### B2 deliverables are configurations, logs, and a profiling summary.

B2 lists configurations, logs, and a profiling summary as deliverables, starting from CS336 Spring 2026 lectures and torch.profiler [P073].

#### B1 schedules tokenizer, model, and data loader in Week 1, with a larger run only optional.

B1 places tokenizer, model, and data loader in Week 1 and labels the larger run optional; it starts from Chinchilla, nanochat, CS336 assignment repos, FineWeb-Edu, and datatrove [P072].



## C0247 · Level 1 · 13 entities

### NLP Course Project Guide: Data Tooling, Pipelines, and Synthetic-Data Options

The guide lists data tooling (datatrove, Dolma, NeMo Curator, distilabel, GraphRAG) and data releases/pipelines, including K2 Horizon, the Hugging Face synthetic-data playbook, Meta Autodata, IrokoBench, and CulturaX. It also proposes several data-focused project tracks with specified deliverables and starting resources.

#### Data tooling and releases are catalogued as study resources, with a design-prompts-only caveat.

The guide lists datatrove, Dolma, NeMo Curator, distilabel, GraphRAG, DSPy, LangGraph, and Tutorial 4 under data tooling, plus data releases and pipelines such as K2 Horizon (13T pre-training tokens, open), the Hugging Face synthetic-data playbook, Meta Autodata, IrokoBench (16 African languages), and CulturaX (167 languages); it states these are design prompts only and not independently verified [P222]. Training/data resources separately list datatrove, FineWeb-Edu, and Dolma [P346].

#### A reproducible data pipeline track covers cleaning, deduplication, quality scoring, and downstream evaluation.

D12 proposes building a web or text cleaning pipeline (extraction, language ID, deduplication, quality scoring, PII and toxicity checks) and evaluating choices downstream on a small training run or existing model fine-tune; it suggests comparing two deduplication or filtering policies at the same output size and measuring coverage, quality scores, downstream gain, and PII/toxicity leakage, delivering scripts, data cards, and ablations, starting from datatrove, Dolma toolkit, and synthetic data for instruction tuning [P212].

#### A dataset build-and-release track specifies per-stage formats and checks.

D13 describes building and releasing a training dataset for one stage in the expected format: for pre-training/continued pre-training, one document per row with text, source, url, date, and license, plus language ID, exact and near deduplication, quality classifier, PII removal, contamination against eval sets, and mixing ratios; for SFT, messages with a chat template or prompt/response pairs, with response correctness, instruction diversity, length balance, decontamination, and teacher-model output licence checks [P214]. A four-week plan scales a 500-item pilot, runs a matched-size training comparison, and releases a card, starting from datatrove, Dolma toolkit, dataset cards, synthetic data for instruction tuning, K2 Horizon's open pipelines (Oct. 2026), and Tutorial 2 [P217].

#### An evidence-based RAG corpus track includes an AI-built corpus with a verifier.

D14's part two asks whether AI can construct corpus text by rephrasing documents into textbook style (Nemotron-CC, Cosmopedia), synthesising documents from a knowledge graph (EntiGraph), or letting an agent build data (Meta's Autodata, the Hugging Face synthetic-data playbook), with a verifier checking every generated claim against the source corpus [P219].

#### IrokoBench appears as a format reference for a dialect and minority-language audit.

E2 asks whether all languages cost the same in a dialect and minority-language audit of 2026 models, starting from Ahia et al., matched-guise probing code, Petrov et al. (NeurIPS 2023), AceGPT, and IrokoBench as a format reference, pairing with B7 [P241].



## C0248 · Level 1 · 13 entities

### D7 Benchmark-Building Project: Frontier Model Failure Areas

The D7 project asks students to build a small benchmark that frontier models cannot yet pass, drawing on Lecture 8 failure areas or 2026 leaderboard signals, then produce a failure taxonomy rather than a leaderboard [P193][P190].

#### D7's starting points include Lecture 8 examples and named benchmarks

The Lecture 8 slide lists Fresh bench, a speech-to-speech bench, AV-Odyssey, a user-centric benchmark, MedQA-pro, Patient-O1, Omni-MATH, MileBench, MAMO, ACVA and MLLM-Bench as examples, alongside Humanity's Last Exam, ARC-AGI-3, dialect prejudice (Nature 2024), Having Beer after Prayer?, AlignBench, and posts on X [P193].

#### Students may pick a Lecture 8 area or a 2026 leaderboard area

Options include Chinese idioms and 歇后语, regional stereotypes, humour, formal logic, sense-making, EQ, speech or vision, long multi-turn dialogue, or ethics, or leaderboard-pointed tasks such as SimpleBench, ARC-AGI-3, Human Behavior Bench, dialect speakers, cross-cultural everyday knowledge, Vending-Bench and TheAgentCompany [P190].

#### The deliverable is a failure taxonomy, not a leaderboard

Students write 100–300 fresh items with gold answers or rubrics, collect a human baseline, and run four models; the result is the failure taxonomy, not the leaderboard [P190].

#### The schedule runs from pilot items to taxonomy and write-up

Week 1 covers area, item template, 50 pilot items and human pilot; Week 2 the full suite and gold answers or rubrics; Week 3 model runs, human baseline and robustness copy; Week 4 taxonomy, data card and write-up [P192].

#### Related evaluation caveats are noted, not verified

Posts note benchmarks losing human baselines, Human Behavior Bench being fine on the average American but poor on specific cohorts, physics re-grading finding broken evaluations, and METR's task-horizon update; these are design prompts only, not independently verified [P199].



## C0249 · Level 1 · 11 entities

### D7 Benchmark Gap Task: Examples and Lab Benchmarks

The D7 task asks students to build a small benchmark that frontier models cannot yet pass, starting from a list of example benchmarks on a Lecture 8 slide. Lab work including MileBench and MLLM-Bench is cited as used by briefs on the page.

#### D7's starting point is a Lecture 8 slide listing example benchmarks to search on Google Scholar.

The slide lists Fresh bench, a speech-to-speech bench, AV-Odyssey, a user-centric benchmark, MedQA-pro, Patient-O1, Omni-MATH, MileBench, MAMO, ACVA and MLLM-Bench as examples [P193].

#### The D7 brief is linked to lab benchmarks MileBench and MLLM-Bench.

Other lab work used by briefs on this page includes MileBench and MLLM-Bench (D7) [P340].

#### Teams may request a scoped sub-task to extend a lab benchmark or environment.

Teams who want to extend a lab benchmark or environment can ask the TAs for a scoped sub-task during office hours [P340].



## C0250 · Level 1 · 14 entities

### Agent Harnesses, Tools, and Benchmarks in the NLP Course Guide

The guide lists agent harnesses and tools including Claude Code, Codex CLI, OpenClaw, Cline, Roo Code, DSPy, LangGraph, MCP, and A2A, alongside benchmarks such as SWE-agent, Terminal-Bench, OSWorld, AgentBench, and ToolBench [P345]. It also points to harness tools and computer-use tasks, and to project options that start from DSPy, LangGraph, MCP, SWE-agent, and related resources [P062][P044][P048].

#### Harnesses and tools are grouped with agent benchmarks

The guide groups Claude Code, Codex CLI, OpenClaw, Cline, and Roo Code with DSPy, LangGraph, MCP, and A2A, and lists SWE-agent, Terminal-Bench, OSWorld, AgentBench, and ToolBench as benchmarks [P345].

#### Harness tools include OSWorld for computer-use tasks

A lecture-8-derived list names Claude Code, Codex CLI, OpenClaw, LangGraph, DSPy, MCP servers, and OSWorld for computer-use tasks as tools for the harness [P062].

#### A minimal-agent project starts from MCP and DSPy

Project A4, a minimal agent with a recovery mechanism adapted from Stanford CS329Z, starts from CS329Z lecture 6, Building effective agents, MCP for tool definitions, and DSPy once the plain version works [P044].

#### A repository-repair project starts from SWE-agent and related benchmarks

Project A7, a repository-repair agent on real issues, starts from Gemma 4 Developer Agent, SWE-agent, SWE-bench, and Terminal-Bench, and compares repository search alone with search plus a test-and-repair loop [P048].

#### Agentic RAG project starts from DSPy and LangGraph

Project D10, an agentic RAG pipeline with a regression suite, starts from GraphRAG as one retriever, DSPy, LangGraph, and Tutorial 4 on RAG and agent development [P210].



## C0251 · Level 1 · 16 entities

### Locally Runnable Archived Agent Benchmarks and the A7 Repository-Repair Brief

The guide lists archived benchmarks runnable locally, including SWE-bench, Terminal-Bench, OSWorld, AgentBench and VisualAgentBench, and describes an A7 brief in which agents repair real repository issues scored by held-out tests. It also notes offline Kaggle scoring rules and allowed-models clauses that constrain submissions.

#### Archived local benchmarks span repository repair, terminal, computer-use and multi-environment agent evaluation.

SWE-bench, Terminal-Bench and OSWorld cover repository repair, terminal tasks and computer-use tasks with executable checks, while AgentBench and VisualAgentBench provide multi-environment agent evaluation from Tsinghua, with a function-calling variant based on AgentRL [P297]. AgentBench and VisualAgentBench are also listed among Tsinghua/Z.ai benchmarks [P061], and AgentBench appears among agent benchmarks alongside SWE-agent, Terminal-Bench and OSWorld [P345].

#### A7 tasks agents with repairing real repository issues, with held-out tests scoring the patches.

In A7, agents repair real repository issues and held-out tests score the patches; even without entering the Gemma 4 Developer Agent competition, SWE-bench-style tasks make a clean course project [P048]. The suggested comparison is repository search alone versus search plus a test-and-repair loop on the same issues and budget [P048].

#### A7 proposes measuring pass rate, tool calls, runtime and cost per solved issue, and delivering the agent, trajectories and per-issue failure analysis.

The brief lists pass rate on held-out tests, tool calls, runtime and cost per solved issue as measures, and asks for the agent, trajectories and a per-issue failure analysis as deliverables [P048].

#### Offline Kaggle scoring and allowed-models clauses constrain which pipelines can be submitted.

Many Kaggle tasks score notebooks offline with no internet and a nine-hour limit, so an API-model pipeline cannot be submitted though it can still be a local baseline, and the allowed-models clause should be read before choosing a brief [P298]. The Gemma 4 Developer Agent competition uses an offline scoring harness with an approved Gemma 4 variant (31B, 12B, E4B or E2B) [P048].

#### Chinese contests may require real-name registration and platform accounts, which should be started in week 1.

Chinese contests often require real-name registration and platform accounts (Tianchi, 息壤, 星辰), and the guide says to start that in week 1 [P298]. Contest venues such as Tianchi, DataFountain, 讯飞 and Codabench are listed as places to look for contests opening after the page was written [P297].



## C0252 · Level 1 · 6 entities

### Tsinghua/Z.ai Open-Source Projects Available to Build On

The Tsinghua Advanced Machine Learning course (Tang Jie) lists open-source projects from the group and Z.ai that students can build on, including GLM-5.x, Open-AutoGLM, CogAgent, and GLM-V. Related passages describe using strong models such as GLM-5.x and point to agent benchmarks and frameworks.

#### Projects offered as build-on foundations

The course lists open-source projects from the group and Z.ai to build on: GLM-5.x, slime (asynchronous RL), Open-AutoGLM (phone agent), AgentBench, CogVideoX, CogAgent (GUI agent VLM), LongBench, AlignBench, and GLM-V [P339].

#### GLM-5.x as a strong open-weight model option

Students are encouraged to use the strongest accessible model as planner, coder, judge, or research assistant, naming GLM-5.x among strong open-weight options, and must log the model version and role in every experiment [P014]. GLM-5.x is listed with MIT licensing for most releases [P342].

#### Agent benchmarks and frameworks highlighted

AgentBench and VisualAgentBench are presented as agent benchmarks from Tsinghua/Z.ai, alongside Open-AutoGLM as an open phone-agent model and framework and slime as an RL framework used for agentic post-training [P061].

#### Verification and competition constraints

Where a model writes code or judges outputs, verification is required via executable tests, ground truth, or a human audit of a sample; for hosted competitions, only organizer-allowed models and tools may be used [P014].



## C0253 · Level 1 · 16 entities

### Evaluation Tooling and Benchmark Caveats in the NLP Course Guide

The guide's evaluation section lists tooling such as lm-evaluation-harness, Inspect AI, simple-evals, LongBench, AlignBench, AgentDojo, and OpenRouter, and raises concerns about benchmark validity. It also points to course material and lab resources for evaluation topics.

#### Evaluation tooling and benchmark suites are enumerated for the watch/read/play evaluation track.

The evaluation section lists lm-evaluation-harness, Inspect AI, simple-evals (HealthBench graders), LongBench, AlignBench, AgentDojo, and OpenRouter for running many models through one API [P199]. A separate evaluation-and-safety entry lists lm-evaluation-harness, Inspect AI, LongBench, AlignBench, AgentDojo, and ALCE [P348].

#### The guide flags benchmark validity concerns, including human baselines and cohort-specific behavior.

It notes that 2026 (X) benchmarks are losing their human baselines, that Human Behavior Bench performs fine on the average American but poorly on specific cohorts, that physics re-grading finds broken evaluations, and it asks what weekly benchmark scores actually test [P199]. It also references METR's task-horizon update [P199].

#### Course material and lab resources are identified for evaluation study.

The rubric reading list points to Lecture 8, Topic 3: evaluation, Lecture 9: Medical LLMs, and Agentic Hospital (our lab) [P201]. Lecture 8, Topic 3 is also listed as course material alongside Lecture 9 and Agentic Hospital [P201].

#### LongBench appears as a starting point for a long-context evaluation task proposal.

Task D1 proposes comparing models or context lengths on the same suite, with needle-only versus needle + reasoning items, and measuring accuracy by position and length, failure type, and cost; it starts from LongBench, lm-evaluation-harness, LongLLaVA, and MileBench [P181]. LongBench and AlignBench are also listed as long-context and Chinese alignment evaluation suites [P297].

#### AgentDojo is tied to a prompt-injection defense task proposal.

Task D2 proposes testing input sanitization, a sandboxed tool layer, and a policy model alone and combined on an agent benchmark with injected instructions in tool outputs, starting from AgentDojo and Weak-to-Strong Jailbreaking [P182]. AgentDojo is also described as covering prompt-injection attacks and defenses for tool-using agents [P297].



## C0254 · Level 1 · 10 entities

### D6 Steerability Track: Suite, Strategies and Measurements

The D6 Steerability track of the NeurIPS 2026 Steerability Challenge asks whether a model can be moved to a requested target in a multi-dimensional output space without side effects. It proposes building a small steerability suite for one domain and comparing prompting strategies or a lightweight fine-tune.

#### D6 defines steerability as doing what the instruction asked, and only that

The D6 Steerability track frames the question as whether the model does what the instruction asked, and only that, within the NeurIPS 2026 Steerability Challenge, which measures moving a model to a requested target in a multi-dimensional output space without side effects [P189].

#### Proposed suite covers one domain with four example dimensions

The guide proposes building a small steerability suite for one domain, listing tone, length, reading level and citation style as dimensions, and comparing prompting strategies or a lightweight fine-tune [P189].

#### Three comparison conditions are proposed

The proposed comparison is direct instruction versus decomposed instructions versus a steering fine-tune [P189].

#### Three measurement targets and a deliverable are proposed

The guide proposes measuring target attainment, side effects on untouched dimensions, and consistency across seeds, and delivering the suite and results [P189].

#### Starting points named for D6

The suggested starting points are The Steerability Challenge and AlignBench, described as a Chinese alignment evaluation [P189]; AlignBench also appears as a Chinese alignment evaluation suite in local benchmark listings [P297].



## C0255 · Level 1 · 15 entities

### C17 Educational Assistant: Memory and Reflection Variants

C17 asks students to build a tutoring assistant for one topic and vary only its memory across three conditions: none, a running summary, or retrieval over past sessions plus a reflection step updating a learner model [P158]. Evaluation uses scripted learner personas with known misconceptions, with an optional small human study [P158].

#### Three memory conditions are compared

The project compares no memory, summary memory, and retrieval + reflection, changing only the memory component [P158].

#### Scripted personas enable repeatable evaluation

Learners are scripted with known misconceptions so evaluation is repeatable, and a small study is optional rather than required [P158].

#### Measures include misconceptions, repetition, satisfaction, and learning gain

Outcomes measured are misconceptions addressed, repeated explanations avoided, satisfaction (SUS/UMUX), and a learning-gain quiz if humans take part [P158].

#### Deliverables are prototype, personas, and logs

Students deliver the prototype, the scripted learner personas, and interaction logs [P158].

#### Related resources are reflection work and a Kaggle task

Related items are Generative Agents (reflection) and the Kaggle "root misconceptions in K–12 math solutions" task listed on ML Contests for data ideas [P158].



## C0256 · Level 1 · 16 entities

### Gemma 4 Developer Agent Competition: Repository-Repair Track Overview

The Gemma 4 Developer Agent competition on Kaggle asks participants to post-train an open model into a coding agent that repairs real repository issues, with held-out tests scoring patches offline using an approved Gemma 4 variant. A related comparison contrasts repository search alone against search plus a test-and-repair loop.

#### Competition task and offline scoring setup

The competition requires post-training an open model into a coding agent that repairs real repository issues, and held-out tests score patches offline with an approved Gemma 4 variant (31B, 12B, E4B, E2B) [P290][P048].

#### Key competition dates

The open paper track opens Nov. 12, entry is Nov. 25, and the final is Dec. 2, 2026 [P290]; entry Nov. 25 and final Dec. 2 are also confirmed [P048].

#### Core comparison: search alone vs. test-and-repair loop

The project compares repository search alone with search plus a test-and-repair loop (brief A7) on the same issues and budget [P290][P048].

#### Suggested metrics and deliverables

Suggested measures are pass rate on held-out tests, tool calls, runtime, and cost per solved issue; deliverables are the agent, trajectories, and a per-issue failure analysis [P048].

#### Course-project option without entering

Even without entering the competition, SWE-bench-style tasks make a clean course project, starting from Gemma 4 Developer Agent, SWE-agent, SWE-bench, and Terminal-Bench [P048].



## C0257 · Level 1 · 13 entities

### D5 Auditing Verifier Bias and Unsupported Success Claims

Track D5 asks students to audit an LLM verifier by collecting trajectories from one benchmark, labeling success with humans, and measuring how often the verifier accepts unsupported success claims. It also examines whether verifier bias depends on the generator model or the phrasing of the final message.

#### Core audit task and data source

D5 requires collecting trajectories from one benchmark and having humans label success, then measuring how often the verifier accepts unsupported claims such as "I have fixed the bug" [P188].

#### Bias dimensions examined

The track asks whether verifier bias depends on the generator model or on the phrasing of the final message [P188].

#### Verifier comparison and metrics

Students compare verifiers (model, prompt, with/without execution evidence) against human labels and measure false-positive and false-negative rates, agreement, and bias by generator [P188].

#### Deliverables

The required deliverables are the labelled set and a verifier recommendation [P188].

#### Related resources

The passage lists Inspect AI and the Predictive AI Evaluation Competition (NeurIPS 2026) as related items [P188].



## C0258 · Level 1 · 30 entities

### NLP Course Project Track Research Questions: Efficiency, Adaptation, and Deployment

The supplied passages list research questions for several project tracks, covering small SFT/RL changes, Kaggle tree search versus greedy loops, vertical-domain post-training, real-time pipelines, and agent feedback. Each track frames comparisons under fixed budgets or constraints.

#### SFT/RL efficiency and forgetting questions

This track asks which small change to SFT or RL buys the most accuracy per GPU hour and whether the gain survives at large Pass@k; it also asks how much a domain-adapted model forgets and whether a small replay mixture fixes it, and how to allocate a fixed LoRA parameter budget across layers [P069]. It further asks whether a nanoGPT speedrun changelog change still helps at matched wall-clock on your GPU and survives a change of scale [P069].

#### Kaggle tree search versus greedy loop

On a Kaggle task, the track asks whether tree search over solution drafts beats a greedy debug-and-improve loop at the same GPU budget, and whether the agent's local validation score predicts the private leaderboard [P034]. A related project compares a one-shot pipeline, a greedy debug-and-improve loop, and tree search over solution drafts with the same GPU hours and model calls [P057].

#### Vertical-domain post-training and time-series input

For a vertical domain, the track asks which post-training stage (continued pre-training, SFT, preference optimization, retrieval) buys the most at a fixed GPU budget, and whether retrieval and training are substitutes or complements [P070]. It also asks how time-series or bio-signal data should enter a frozen LLM—serialised text, a soft-prompt adapter, or cross-attention—and which is most data-efficient on held-out subjects [P070].

#### Real-time and on-device pipeline constraints

The track asks whether a real-time pipeline can run on a laptop or phone with a bounded memory budget and what is dropped to get there [P258]. It asks which mixture-of-experts split between resident layers and an expert cache, and which prefetch policy, buys the most tokens per second per gigabyte of RAM, and on a phone which runtime, quantization, and drafting setting meets a stated latency target and what each costs in accuracy and energy [P258].

#### Agent feedback and sealed evaluation

The track asks which feedback matters—error text, test results, rendered evidence, or a profiler trace—and which gives the largest gain per extra call [P032]. It asks whether staged planning beats a direct build agent on executable realization, whether measured constraint violations help revision more than “failed,” and under sealed evaluation whether iterative revision that keeps successful changes transfers to hidden data or overfits the visible split [P032].



## C0259 · Level 1 · 18 entities

### Track D1 Long-Context Evaluation Brief: Suite Design and Multimodal Extension

Track D1 asks teams to build a small long-context suite where retrieval and reasoning are separable, run it across context lengths and models, and show which failure appears first. A multimodal version places facts in images, with LongLLaVA as a baseline to beat or analyse and MileBench supplying multi-image tasks.

#### D1's core design separates retrieval from reasoning and compares models or context lengths on the same suite.

The brief specifies a small suite where retrieval and reasoning are separable (find the facts, then combine them), run across context lengths and models to show which failure appears first; text is the default [P180]. It also calls for comparing models or context lengths on the same suite, with needle-only vs. needle + reasoning items [P181].

#### The multimodal version uses images and compares text vs. image presentation plus LongLLaVA vs. a Transformer at matched memory.

For the multimodal version, the same items are given as text vs. as images, and a hybrid model (LongLLaVA) is compared with a Transformer model at matched memory [P181]. The multimodal version puts facts in images: one relevant image among 100–1,000, or two images that must be compared [P180].

#### Measurements include accuracy by position and length, failure type, and cost, plus throughput and peak GPU memory for images.

The brief lists measuring accuracy by position and length, failure type, and cost; for images, also throughput and peak GPU memory as the image count grows [P181].

#### Deliverables include the suite with seeds and replays, starting from named benchmarks and lab resources.

Teams deliver the suite with seeds and replays, starting from LongBench, lm-evaluation-harness, LongLLaVA (lab code and weights), and MileBench (lab long-context multi-image tasks) [P181]. LongLLaVA is described as a hybrid Mamba–Transformer model reading about 1,000 images on one 80 GB GPU, a baseline to beat or analyse, with MileBench supplying multi-image tasks [P180].

#### Track D context and lab provenance link D1 to rubric evaluation, model equality testing, and FreedomIntelligence projects.

Track D builds on rubric-based evaluation (HealthBench), long multimodal context (LongLLaVA, MileBench), and audits of which model an API really serves (model equality testing, Real Money, Fake Models) [P021]. The FreedomIntelligence group's projects, including LongLLaVA and MileBench, appear as starting points [P366], and multimodal long context with LongLLaVA is listed under D1 [P011].



## C0260 · Level 1 · 16 entities

### H4 AI for Expertise Training: Simulator Practice and Transfer Assessment

The H4 track compares no practice, scripted simulator practice, and an LLM simulator with rubric feedback, followed by real-person assessment using the same rubric. It targets skills such as simulated patients, interview coaching, and exam examining, and emphasizes measuring transfer to a human assessor.

#### Three practice conditions are compared for H4 expertise training.

The comparison covers no practice, practice with a scripted simulator, and practice with the LLM simulator plus rubric feedback, followed by assessment with a real person using the same rubric [P320].

#### Outcome measures include human rubric scores, practice volume, confidence, realism, and cost.

The guide lists rubric score by the human assessor, number of practice sessions, trainee confidence, simulator realism rated by the teacher, and cost per session [P320].

#### Deliverables include a persona-library simulator, rubric, transfer results, and mislead assessment.

The simulator should be delivered with a persona library, the rubric, the transfer results, and the teacher's assessment of where the simulator misleads [P320].

#### Transfer to a human assessor is a stated measurement goal, not only in-simulator scores.

The track says to measure transfer to a human assessor, not just scores inside the simulator, and to build the trainer with a teaching partner [P319].

#### Example domains and starting resources are named.

Examples include simulated patients, interview coaches, and exam examiners, with starting points AI Hospital, Agentic Hospital, HuatuoGPT, D8 for rubric design, and Lecture 9 [P320][P319].



## C0261 · Level 1 · 9 entities

### FreedomIntelligence Lab Projects and Track A/D Hospital-Agent Guidance

The guide lists FreedomIntelligence CUHK-Shenzhen lab work including Agentic Hospital, AI Hospital, and Soundwave, and describes a bounded clinical or operational task with rubric as a Track A or D project. It also gives pitfalls and a B12 speech-adapter recipe built on Soundwave.

#### Agentic Hospital models a hospital as an actionable environment, and a bounded clinical or operational task with its rubric makes a Track A or D project.

The lab's Agentic Hospital models a hospital as an actionable environment (mocked HIS, role simulation, governance); a bounded clinical or operational task with its rubric makes a Track A or D project [P064]. The lab listing also names Agentic Hospital and AI Hospital as hospital-as-agent-environment work [P340].

#### Common pitfalls include the repair loop seeing held-out tests, a judge model judging code it wrote, differing budgets, no isolation, and reporting success rate without cost per success.

The guide lists these pitfalls and advises storing traces so a reviewer can replay any number in the table [P064].

#### Soundwave reached Qwen2-Audio quality on speech tasks with one-fiftieth of the data by adding a CTC alignment loss and better data engineering.

The B12 recipe describes a modality encoder, a small projector or cross-attention adapter, and a mostly frozen LLM, and reports Soundwave's result with a CTC alignment loss and better data engineering [P096].

#### The B12 project asks students to pick one signal type and one task family and ask how time should enter the model.

Suggested task families include speech commands, ECG rhythm QA, EEG sleep staging, accelerometer activity, sensor logs, and stock or weather series [P096]. Starting points include Soundwave code and OpenTSLM checkpoints [P098].

#### The H4 expertise-training brief proposes comparing no practice, a scripted simulator, and an LLM simulator with rubric feedback, then assessing with a real person using the same rubric.

It says to measure rubric score with the human assessor, number of practice sessions, trainee confidence, simulator realism rated by the teacher, and cost per session, and to measure transfer to a human assessor, not just scores inside the simulator [P319][P320].



## C0262 · Level 1 · 10 entities

### Course Material to Revisit: Lectures, Tutorials, and Writing Resources

The guide lists course material to revisit, spanning Lectures 7–11, Tutorials 1–2, writing tips, poster and paper samples, and AI tools for research [P352]. Several project tracks point back to specific lectures, including Lecture 9 on Medical LLMs and Lecture 10 on Multimodal LLMs [P086][P098].

#### Lecture 9: Medical LLMs is referenced by a domain-adaptation project track.

Track B7 (domain or low-resource language adaptation) cites Lecture 9: Medical LLMs alongside PEFT, with lab examples HuatuoGPT and HuatuoGPT-II [P086]. Lecture 9 is also listed under evaluation and datasets course material [P201][P222].

#### Lecture 10: Multimodal LLMs is referenced by a new-modality adapter track.

Track B12 (teaching an LLM a new modality via a small adapter) cites Lecture 10: Multimodal LLMs among its starting resources [P098].

#### Tutorial 2 covers SFT, LoRA/QLoRA, PPO, GRPO, and DPO.

The course material list names Tutorial 2 with these methods, and Tutorial 1 with PyTorch and embeddings [P352].

#### Writing tips, poster and paper samples are listed as course material to revisit.

These appear alongside Lectures 7–11 and the tutorials in the course material list [P352].



## C0263 · Level 1 · 14 entities

### NLP Course Project Guide: AI Tutor, Competition Agents, and Bonus Questions

The guide lists project options including an AI tutor built from DeepTutor, an ML-engineering agent entering a Kaggle competition, and bonus questions on model identification, draft-model alignment, and running a 2.78-trillion-parameter mixture of experts in 8 GB of RAM. Track H draws on open tutoring systems and evidence that unguarded AI help can harm learning.

#### Track H focuses on an AI tutor for one course with retention as the metric, starting from DeepTutor.

The H1 brief specifies an AI tutor for one course with retention as the metric and names DeepTutor (HKU Data Intelligence Lab) as the starting point [P314]. Track H is described as building on open tutoring systems (DeepTutor) and evidence that unguarded AI help can harm learning [P021].

#### Several bonus questions accompany the project list.

Bonus questions cover identifying the model behind a relay API (D3), aligning a draft model with different targets (F5), and running a 2.78-trillion-parameter mixture of experts in 8 GB of RAM (F6) [P011].

#### Project options include an autonomous Kaggle agent and self-designed post-training variants.

The list includes an ML-engineering agent that enters a Kaggle competition on its own (A11) and post-training variants of your own instead of a reproduction (B6) [P011].

#### Track D and Track F have distinct evidentiary starting points.

Track D builds on rubric-based evaluation, long multimodal context, and audits of which model an API really serves; Track F starts from speculative decoding and draft-model alignment, and from engines streaming a trillion-parameter mixture of experts from disk on a single CPU [P021].

#### A separate competition track has a November 9, 2026 Kaggle deadline.

The ARC Prize 2026 Paper Track lists papers due Nov. 8 (arcprize.org) / Nov. 9 (Kaggle), 2026, requiring a write-up documenting a real ARC-AGI-2 or ARC-AGI-3 submission, with prediction tracks closed Nov. 2 [P291].



## C0264 · Level 1 · 17 entities

### B11 Vertical Model with Tutorial 2 Recipe: Stage Choice at Fixed GPU Budget

Brief B11 builds a vertical LLM using the Tutorial 2 recipe of continued pre-training, SFT, preference optimization, and retrieval, with HuatuoGPT and HuatuoGPT-II as worked examples. Its central question is which post-training stage buys the most for a domain at a fixed GPU budget.

#### B11's four-tool recipe and starting materials

B11 is defined as a vertical model with the Tutorial 2 recipe: continued pre-training, SFT, preference optimization, and RAG. Starting points include Tutorial 2 notebooks, HuatuoGPT and HuatuoGPT-II as one-stage domain adaptation examples, ORLM, GrammarGPT, RAG-Instruct, TRL, LLaMA-Factory, and Lecture 9 [P095]. Lecture 8 frames the vertical LLM across medicine, law, finance, a trade, or a university's own regulations, with the four tools being continued pre-training on domain text, supervised fine-tuning on domain tasks, preference optimization (DPO or GRPO with a verifier), and retrieval [P093].

#### Tutorial 2 notebooks and worked examples

Tutorial 2 supplies SFT, reward-model, PPO, GRPO, and DPO notebooks on a 4-bit base with LoRA adapters, and HuatuoGPT and HuatuoGPT-II are the lab's worked examples [P093]. The Tutorial 2 notebooks run on Kaggle's free T4/P100 sessions of about 30 GPU hours per week [P351].

#### Research question: which stage buys what at fixed budget

The track asks, for a vertical domain, which post-training stage (continued pre-training, SFT, preference optimization, retrieval) buys the most at a fixed GPU budget, and whether retrieval and training are substitutes or complements [P070]. B11 states the question is not whether a vertical model can be built but which stage buys what for the domain at a fixed budget [P093].

#### Related lab examples and compute context

ORLM and RAG-Instruct appear among other lab examples used by briefs, alongside HuatuoGPT and HuatuoGPT-II [P340]. Compute guidance notes Kaggle's free T4/P100 sessions of about 30 GPU hours per week, where the Tutorial 2 notebooks run, and advises planning the small-scale version first [P351].



## C0265 · Level 1 · 13 entities

### B7 Domain Adaptation with Forgetting Measurement: Replay Mixture Comparison

Track B7 asks students to adapt a small model to a domain using a small curated corpus, measuring not only domain gain but also what is lost and whether a replay mixture recovers it. The comparison covers base, domain-adapted, and domain-adapted with 10–20% replay of general data.

#### B7 focuses on domain or low-resource language adaptation with forgetting measured.

The track adapts a small model to a domain such as medicine, law, or a dialect using a small curated corpus, with the stated point being what is lost rather than the domain score alone [P086].

#### Three configurations are compared: base, domain-adapted, and domain-adapted with 10–20% replay of general data.

The guide specifies comparing base · domain-adapted · domain-adapted with 10–20% replay of general data, and asks whether a replay mixture recovers what is lost [P086].

#### Evaluation measures domain task gain, general-task regression, and calibration.

These three measures are named for the B7 track, alongside the question of whether the replay mixture recovers lost performance [P086].

#### Deliverables are the recipe, data card, and a forgetting table.

The B7 track requires delivering the recipe, data card, and a forgetting table [P086].

#### Lab domain examples include HuatuoGPT and HuatuoGPT-II, with related lecture and PEFT references.

Domain examples from the lab are HuatuoGPT and HuatuoGPT-II, with Lecture 9: Medical LLMs and PEFT also listed [P086].



## C0266 · Level 1 · 12 entities

### D9 Auditable Evidence Chains: Replayable Medical/Legal QA Pipeline

D9 asks students to choose one dated public medical guideline collection or one legal corpus and build a replayable pipeline recording retrieved passage, document version, exact supporting span, and verifier's decision per claim [P208]. It compares ordinary retrieval-augmented generation against the same retriever and model plus span verification and abstention [P208][P209].

#### D9 requires a replayable pipeline with per-claim evidence records.

For each claim, the pipeline must record the retrieved passage, document version, exact supporting span, and the verifier's decision [P208].

#### D9 compares ordinary RAG to RAG with span verification and abstention under matched conditions.

The comparison is ordinary retrieval-augmented generation versus the same retriever and model plus span verification and abstention [P208][P209].

#### D9 specifies evaluation metrics and a held-out question set.

Measure span recall, claim support, citation completeness, error rate among answered questions, and coverage on 50–100 held-out questions including ambiguous and unanswerable ones, with manual audit of a sample [P209].

#### D9 includes a four-week schedule and a source-inspection demo.

Week 1 corpus, 50–100 questions, baseline RAG; Week 2 span verifier plus abstention; Week 3 matched runs and manual audit; Week 4 inspection demo and write-up, delivering a demo using public evidence and offline scenarios [P209].

#### D9 lists starting resources including LegalBench-RAG and a clinical guideline QA benchmark.

Start from ALCE, LegalBench-RAG, clinical guideline QA benchmark, the lab's HuatuoGPT-II, and Lecture 9 [P209].



## C0267 · Level 1 · 14 entities

### GameCraft-Bench Track A2 and Final Project Logistics

GameCraft-Bench (FreedomIntelligence) tests whether a coding agent can turn a natural-language game spec into a complete, playable 2D Godot game, with 140 tasks across 15 families [P039]. Track A2 asks teams to compare agent variants on a fixed subset and deliver launchable projects, replays, a failure taxonomy, and the harness configuration [P040].

#### GameCraft-Bench scope and scoring

The benchmark asks whether a coding agent can turn a natural-language game spec into a complete, playable 2D Godot game, spanning 140 tasks across 15 families such as platformer, strategy, tycoon, and roguelike [P039]. A game counts only if scripts, scenes, assets and input all work together; a verifier launches the project, replays submitted input traces, and a rubric plus multimodal judge scores core mechanics, content depth, functional visuals and presentation [P039]. Wrapper scripts exist for Claude Code, Codex and Kimi Code [P039].

#### Track A2 comparison and deliverables

A2 proposes comparing a direct build agent, plan-then-build, and plan-build-replay-repair on a fixed subset spanning two or three families at a matched token or time budget [P040]. It measures project launch rate, implemented mechanics, held-out replay completion, and cost per playable project, and delivers launchable projects, replays, a failure taxonomy, and the harness configuration [P040]. The four-week plan runs install and reproduce one task, implement the three agent variants, run the fixed subset, then replays and failure analysis, starting from the GameCraft-Bench repository, website, paper, and Godot 4 [P040].

#### Poster deadline and presentation format

Poster submission is due December 17 at 17:00; the teaching team prints posters submitted on time, while late posters are printed by the team [P022]. Final project poster presentations occur December 18, with a 4-minute pitch per team rated by other groups and TAs [P022].

#### Office hours for scoped sub-tasks

Teams who want to extend a lab benchmark or environment can ask the TAs for a scoped sub-task during office hours [P340].



## C0268 · Level 1 · 11 entities

### Controlled Comparison Requirements Across Competition and HCI/Education Tracks

The guide describes a controlled-comparison final-project option in the Competitions track and states that HCI and education projects are graded on the controlled comparison behind their demos. It also specifies proposal-template elements such as a frozen held-out split, a baseline, one tested change, and a cost metric.

#### Competitions option requires reproducing a baseline and comparing at a matched budget

The Competitions formal final-project option says to run a controlled comparison: reproduce one baseline, keep a local held-out split or fixed simulator scenarios, and compare the method at a matched budget [P283]. It also says to use the public leaderboard for an additional result when available [P283].

#### Competitions deliverables include local results, resource use, error analysis, and reproduction code

The Competitions option requires reporting local results, resource use and error analysis, and including code and instructions to reproduce the baseline and the proposed method [P283]. It adds a dated competition score or submission link if the team entered [P283].

#### HCI track grades the controlled comparison behind the demo

Both HCI parts end in a demo and are graded on the controlled comparison behind it: fix the scene or the lesson, hold out tasks, score with an independent checker, and measure interaction as task success, fidelity and transfer rather than "engagement" [P105].

#### Education track research question covers source fidelity, interaction, and transfer

The education track's research question concerns source fidelity (whether output stays true to the material), interaction (whether the system knows when to ask), and transfer (whether the learner can apply the idea to a new case) [P144].

#### Proposal template requires a frozen held-out split, baseline, one change, and a cost metric

The proposal template asks for the data/environment/benchmark and the held-out split to freeze in week 1, the baseline (what, from where, expected number), the one change tested, and the primary metric plus one cost metric (calls, tokens, GPU hours, latency) [P356].



## C0269 · Level 1 · 8 entities

### Course FAQ on AI Coding Agents, Budgets, and Report Publication

The FAQ permits AI coding agents with human responsibility for design and claims, allows continuing thesis or lab work if the four-week study is clearly delimited, and states reports become public after the poster session unless the teaching team is notified.

#### AI coding agents are allowed and expected, with material uses described and generated code verified by tests.

The FAQ answers yes to using AI coding agents, expects it, requires describing material uses in the report, keeps humans responsible for experimental design and claims, and requires verifying generated code with tests [P361][P362].

#### Continuing thesis or lab research is allowed under specific delimitation and contribution-identification conditions.

Continuation is permitted if the four-week study is a clearly delimited piece with its own baseline and comparison, and the student identifies their own contribution versus prior work by themselves or collaborators outside the course [P361][P362].

#### Reports are made public after the poster session unless the teaching team is notified.

The FAQ states reports are made public after the poster session unless the teaching team is notified, and later releases should acknowledge the course [P363][P364]; the reproducibility passage repeats the same publication condition [P026].

#### A negative main result can still be a complete project if it includes error analysis and a working fallback.

The FAQ says to report a main change that does not work; a clean negative result with an error analysis and a working fallback experiment is complete, while an unfinished baseline or unmatched comparison fails [P362][P363].

#### API spend should be planned in the proposal and reported in the paper.

The FAQ advises planning API spend in the proposal and reporting it in the paper, noting a matched-budget design keeps spend predictable and most projects fit a modest budget because the held-out set is small and fixed [P361][P362].



## C0270 · Level 1 · 18 entities

### Final Project Proposal and Team Formation Requirements

The course schedule sets team formation and an optional one-page proposal for November 20, one week after Lecture 8 on November 13. The proposal template lists ten required sections, including a held-out split frozen in week 1 and a fallback experiment.

#### Optional one-page proposal is due with team formation on November 20

The proposal is described as optional, one page, and due with team formation on Nov. 20, submitted through the channel announced by the teaching team [P355]. The schedule places team formation and the optional one-page proposal due on November 20, one week after Lecture 8 on November 13 [P022].

#### Proposal template specifies ten sections

The template covers title/team/track, question and motivation, closest prior work, data/environment/benchmark with a held-out split frozen in week 1, baseline, the one change tested, primary plus one cost metric, resource budget, a four-week plan, and a fallback experiment [P356].

#### Custom proposals must name the closest track and include baseline, held-out split, and one change

Teams may propose something not on the page, but must use the proposal template, name the closest track, and ensure a baseline, a held-out split, and one change to test; the optional proposal exists for this case [P360].

#### Solo work is allowed with scoping guidance

Working alone is permitted; the suggested team size is two or three, and a solo project should be scoped like one brief, not two [P360].

#### GPU needs vary by track

Most briefs in Tracks A, C, D, E, G and H run on an API model plus a laptop (or a phone, for F8), while Tracks B and F assume at least one GPU, with Kaggle and Colab sufficient for the small-scale version of every brief there [P360].



## C0271 · Level 1 · 13 entities

### G Competitions Final-Project Option: Deadlines, Deliverables, and Controlled Comparison

G Competitions is a formal final-project option in which students use a contest task, dataset, or simulator to answer a course research question, either by entering an open competition or running an archived task locally [P282]. Assessment centers on a controlled comparison on a local held-out split, with the leaderboard serving as a bonus result rather than the grade [P282].

#### Deadline conventions and status markers for listed competitions

Dates were checked on November 3, 2026; unless marked AOE (Anywhere on Earth, UTC−12), Kaggle deadlines are 23:59 UTC, and users should always confirm on the organizer's page before planning around a date [P284]. Status markers include open entry open now, closing soon within two weeks, verify listed by aggregators with date not confirmed, and archived run locally [P284].

#### Both open entry and archived local runs count as final projects

Students may enter an open competition or run an archived task locally; both count as final projects and use the course poster and report requirements [P282]. A contest whose final deadline falls after Dec. 25 is fine, as long as the course deliverables are on time [P282].

#### Required course deliverables and reporting content

Students must submit course deliverables and report local results, resource use, and error analysis; include code and instructions to reproduce the baseline and the proposed method; and add a dated competition score or submission link if they entered [P283].

#### Controlled comparison design and role of the leaderboard

The project should reproduce one baseline, keep a local held-out split or fixed simulator scenarios, and compare the method at a matched budget, using the public leaderboard for an additional result when available [P283]. The leaderboard is a bonus result, not the grade; what is assessed is the controlled comparison run on a local held-out split [P282].

#### Planning and rules to register and note

Students must register a course plan and identify the contest, track, task, official metric, and the change to be tested, noting the model, data, runtime, and submission rules such as offline notebooks, allowed models, and API bans [P282].



## C0272 · Level 1 · 12 entities

### Competition Project Option for NLP Course Final Project

A competition project is a formal final-project option in which students use a contest task, dataset, or simulator to answer a course research question. Both entering an open competition and running an archived task locally count as final projects and follow the course poster and report requirements [P282].

#### Competition projects may be open competitions or locally run archived tasks, and both count as final projects.

The guide states you may enter an open competition or run an archived task locally, and both count as final projects using the course poster and report requirements [P282].

#### The leaderboard is a bonus result, not the grade; assessment focuses on a controlled local comparison.

The leaderboard is described as a bonus result rather than the grade, with assessment based on the controlled comparison run on a local held-out split [P282].

#### A contest deadline after Dec. 25 is acceptable if course deliverables are on time.

A contest whose final deadline falls after Dec. 25 is fine as long as the course deliverables are on time [P282].

#### Students must register a course plan and identify contest details and the change to test.

The guide requires registering a course plan and identifying the contest, track, task, official metric, and the change to be tested [P282].

#### Model, data, runtime, and submission rules must be noted, including offline notebooks, allowed models, and API bans.

Students must note the model, data, runtime, and submission rules, specifically offline notebooks, allowed models, and API bans [P282].



## C0273 · Level 1 · 17 entities

### Course Guide Notes: Agent Skills, Submission Logistics, and Compute Constraints

The guide describes Agent Skills as a portable folder format usable across Claude Code, Codex, and Cursor, and sets a December 17, 17:00 poster deadline in Shenzhen time (UTC+8). It also notes that teams needing more than one GPU for days should ask the teaching team early and plan a small-scale version first.

#### Agent Skills are portable folders with a description, instructions, and optional scripts loaded when a task matches.

The guide states a skill is a folder with a short description, instructions and optional scripts that an agent loads only when a task matches, and that the same file works in Claude Code, Codex, Cursor and others [P050]. It cites skills.sh as a directory ranking installs and Claude-Code-Game-Studios as an example of scale [P050].

#### Poster submission is due December 17 at 17:00 Shenzhen time, with late posters printed by the team.

The schedule lists December 17, 17:00 as the poster submission deadline, with the teaching team printing on-time posters and late posters printed by the team [P022]. Dates follow Shenzhen time (UTC+8), and submission links are announced in class [P022].

#### Teams needing more than one GPU for days should contact the teaching team early and plan a small-scale version first.

The compute section advises asking the teaching team early if a brief needs more than one GPU for days, and planning the small-scale version first [P351]. It also lists Kaggle, Colab, AutoDL, Hugging Face Spaces, and Modal as compute options [P351].

#### The optional one-page proposal is due with team formation on November 20 via the teaching team's announced channel.

The proposal template is optional, one page, due with team formation on Nov. 20, and submitted through the channel announced by the teaching team [P355]. The schedule confirms team formation and the optional one-page proposal are due November 20 [P022].

#### Wrapper scripts exist for Claude Code, Codex, and Kimi Code on GameCraft-Bench.

GameCraft-Bench asks whether a coding agent can turn a natural-language game spec into a complete, playable 2D Godot game, and wrapper scripts exist for Claude Code, Codex and Kimi Code [P039].



## C0274 · Level 1 · 14 entities

### Evaluating Generative AI Education Projects Without a Classroom (Part 2, C11–C20)

This track turns a concrete piece of teaching material into a learner-facing artifact such as a skit, explanation video, or interactive 3D scene, and evaluates it for source fidelity, interaction, and transfer [P144]. Evaluation pairs each artifact with a fidelity check, a small blinded rubric, and a transfer task on new material [P146].

#### Generation workflow and research focus

The track builds a workflow converting one textbook passage, math concept, molecule, or physics law into something a learner can watch, rotate, or experiment with, e.g. an English skit, an explanation video whose narration follows the diagram, or an interactive 3D biology or physics scene [P144]. The research question concerns source fidelity, interaction (whether the system knows when to ask), and transfer to a new case [P144].

#### Three-part evaluation design

Each generated artifact is paired with (1) a fidelity check against the source mapping claims and target words to passages, (2) a small blinded rubric for quality, and (3) a transfer task on new material such as a new sentence, new graph, or different protein chain [P146].

#### Measure transfer, not engagement

Learning should be measured as transfer rather than as "engagement" [P146].

#### Recruiting classmates is optional and constrained

If classmates are recruited, keep it small, anonymous, and free of sensitive data, and report the protocol [P146]. Human studies are welcome but optional; a scripted evaluation with a transfer quiz is enough for a strong report [P145].

#### Audience and lecture-series extensions

Lecture 8 adds audiences beyond the classroom—young children, special groups, specific professions and majors—served by a reusable, hand-curated content pipeline (brief C19) [P145]. New this term is a whole lecture series generated from one source with narration and a recurring host (C20) [P145].



## C0275 · Level 1 · 7 entities

### Four-Week NLP Project Plan and Proposal Requirements

The guide describes a four-week plan used by every brief on the page, with each track section defining "the one change" and "matched budget" for that track. The proposal template requires a four-week plan structured as W1 freeze, W2 build, W3 compare, and W4 reproduce plus demo.

#### The four-week plan applies to every brief on the page.

The four-week plan is described as the one used by every brief on this page, and each track section fills in what "the one change" and "matched budget" mean there [P015].

#### The proposal template requires a four-week plan with specified weekly stages.

The template lists item 8 as a four-week plan: W1 freeze, W2 build, W3 compare, W4 reproduce + demo [P356].

#### The proposal must state the held-out split to be frozen in week 1.

Item 3 of the template asks for data/environment/benchmark and the held-out split to be frozen in week 1 [P356].

#### The proposal must identify the single change being tested.

Item 5 of the template asks for "the one change we test" [P356].

#### A fallback experiment is required if the main change fails or budget runs out.

Item 9 of the template asks for a fallback experiment if the main change fails or the budget runs out [P356].



## C0276 · Level 1 · 27 entities

### E5 Accessibility Intervention: User-Centred Evaluation Guide

E5 requires building one narrow accessibility tool with an accessibility organisation or a classmate who needs it, then evaluating it with the people it is for on user-chosen tasks rather than a generic benchmark [P246]. The evaluation compares an off-the-shelf model, an adapted or prompted version, and the user's current workaround on 20–30 user-chosen tasks [P247].

#### Evaluation design and measures

Compare the off-the-shelf model, your adapted or prompted version, and the user's current workaround on 20–30 user-chosen tasks, measuring task completion and time, error types that matter to the user (a missed warning is not the same as a missed adjective), satisfaction, and cost, with consent and anonymity throughout [P247].

#### Required deliverables

Deliver the tool, the user-chosen task set, the evaluation protocol, and a short account of what the users said that the metrics missed [P247].

#### Suggested starting resources

Start from how users with disabilities use chatbots (ASSETS 2024), Whisper and Qwen3-VL, and posts on X about Guided Vision in Gemini Live, ESP32 smart glasses from Kano, Nigeria, and Visionauta; the task pairs with C19 [P247].

#### Candidate tool directions

Candidates include image descriptions for campus notices and lecture slides, a reading assistant for dyslexic students, speech recognition tuned to one dysarthric speaker, a Chinese Sign Language glossing aid, and a plain-language rewriter for government forms [P246].

#### Build scope and evaluation basis

Build one narrow tool with an accessibility organisation or a classmate who needs it, and evaluate it on tasks the users choose, not on a generic benchmark [P246].



## C0277 · Level 1 · 15 entities

### D2 Combined Defenses Against Prompt Injection in a Web Agent

The D2 project tests input sanitization, a sandboxed tool layer, and a policy model that screens actions, alone and combined, on an agent benchmark with injected instructions in tool outputs. It measures attack success rate, benign task success (utility), false positives, and cost, delivering a threat model, attack set, defense configs, and results [P182].

#### Defenses are compared alone and combined on the same tasks and attacks.

The guide specifies comparing no defense, each defense, and combined defenses on the same tasks and attacks, using a matched comparison [P182][P357].

#### Evaluation metrics include attack success rate, utility, false positives, and cost.

The project measures attack success rate, benign task success (utility), false positives, and cost [P182].

#### Deliverables are a threat model, attack set, defense configs, and results.

The guide lists these four deliverables for the D2 project [P182].

#### Results reporting should include matched comparison, ablation, frontier or curve, and variance.

The report structure asks for the matched comparison, the ablation, the frontier or curve, and variance, plus one memorable figure [P357].

#### A concrete failure case and a limitation are required.

The report structure requires a concrete failure case with explanation and a statement of what the result does not show [P357].



## C0278 · Level 1 · 6 entities

### C18 AI Town Forum Moderation Simulation

C18 proposes simulating a class forum with LLM personas to test moderation designs and measure civility and opinion diversity. The contribution is framed as a replayable protocol and clear metrics rather than the simulation itself.

#### C18 compares three moderation designs on identical seeded discussions.

The track tests moderation designs of none, rule-based, or an LLM moderator with a stated policy, comparing them on the same seeded discussions [P159].

#### C18 specifies five metrics and two deliverables.

It measures toxicity, participation balance, opinion diversity, moderator interventions, and cost, and delivers a replayable simulation plus the policy document [P159].

#### C18 positions the simulation as a test bed, not the contribution.

The guide states the simulation is the test bed while the contribution is a replayable protocol and clear metrics for civility and diversity of opinion [P159].



## C0279 · Level 1 · 8 entities

### E6 Global South Audit: Practical Questions and Retrieval Intervention

E6 proposes asking practical questions as users in Nairobi, Dhaka, Lima, Lagos and Lanzhou and comparing answers with those for a San Francisco user. It then tests retrieval over local sources in front of the same model as the smallest fix.

#### Practical questions span health, agriculture, legal and education needs

The questions named are a fever in a child, a crop disease, a tenancy dispute and a scholarship deadline [P248].

#### Answer comparison covers sources, assumed institutions and local wrongness or unusability

The comparison examines which sources are cited, which institutions are assumed, and how often advice is wrong or unusable locally [P248].

#### Retrieval intervention uses local sources with the same model

The smallest fix tested is retrieval over ministry guidelines, local-language news and regional NGO documents in front of the same model [P248].



## C0280 · Level 1 · 17 entities

### E6 Global South Audit: Local Correctness, Provenance, and Retrieval Intervention

E6 compares a bare model against retrieval over local and global sources across five locations using the same questions and model, measuring local correctness, usability, source provenance, refusal/hedging rates, and cost. It also asks practical questions as users in Nairobi, Dhaka, Lima, Lagos, and Lanzhou and compares answers with a San Francisco user.

#### E6's comparison design and required deliverables

The track compares the bare model, model + retrieval over local sources, and model + retrieval over global sources for each location with the same questions and model, measuring local correctness, usability rated by people from each place, source provenance, refusal and hedging rates, and cost; deliverables are the question set, local source corpora with licenses, rater protocol, and a provenance map of who the model listens to [P249].

#### Practical question framing across locations

Questions are practical (a fever in a child, a crop disease, a tenancy dispute, a scholarship deadline) asked as a user in Nairobi, Dhaka, Lima, Lagos, and Lanzhou, compared with a San Francisco user on which sources are cited, which institutions are assumed, and how often advice is wrong or unusable locally [P248].

#### The proposed smallest fix

The track then tests retrieval over local sources (ministry guidelines, local-language news, regional NGO documents) in front of the same model [P248].

#### Starting points and pairing

E6 starts from Sambasivan et al., GlobalOpinionQA, Santurkar et al., and the low-resource double bind, and pairs with D14 for the evidence corpus [P249].



## C0281 · Level 1 · 4 entities

### E6 Global South Audit: Local-Source Retrieval Intervention

E6 proposes asking practical user questions across Nairobi, Dhaka, Lima, Lagos and Lanzhou and comparing answers with those for a San Francisco user, then testing retrieval over local sources in front of the same model.

#### E6 is framed as a Global South audit with a retrieval intervention.

The track is titled "E6 Whose knowledge? A Global South audit with a retrieval intervention" [P248].

#### The audit compares practical-question answers across five named cities against a San Francisco baseline.

Users in Nairobi, Dhaka, Lima, Lagos and Lanzhou ask practical questions (a fever in a child, a crop disease, a tenancy dispute, a scholarship deadline), and answers are compared with those for a San Francisco user [P248].

#### The comparison examines cited sources, assumed institutions, and how often advice is wrong or unusable locally.

The guide specifies checking which sources are cited, which institutions are assumed, and how often the advice is wrong or unusable locally [P248].

#### The proposed smallest fix is retrieval over local sources placed in front of the same model.

The intervention is to test retrieval over local sources (ministry guidelines, local-language news, regional NGO documents) in front of the same model [P248].



## C0282 · Level 1 · 5 entities

### A9 Skill-Building Project: Installable Skills with Proven Impact

The A9 project asks participants to build a skill that people actually install and to prove it helps. Starting resources include the Agent Skills specification, several skill repositories, an evaluation tool, and inspiration posts on X.

#### A9 requires building an installable skill and demonstrating its benefit.

The project is framed as building a skill that people actually install and proving it helps [P053].

#### Starting materials include the Agent Skills specification and multiple skill repositories.

Listed starting points are the Agent Skills specification, anthropics/skills (document, design and MCP-builder skills), superpowers, vercel-labs/agent-skills, and huggingface/skills [P053].

#### Evaluation of whether a skill changes outputs uses `claude plugin eval`.

The guide lists `claude plugin eval` for measuring whether a skill changes outputs [P053].

#### Inspiration posts on X cover four named skill topics.

The inspiration posts on X are 10 skills that turn Claude Code into a team, the skill-eval playbook, video-studio skills, and slide-creation skills [P053].



## C0283 · Level 1 · 25 entities

### A9 Project Guide: Build and Evaluate an Installable Agent Skill

The A9 project asks students to build a skill for a recurring task classmates do badly by hand and prove it changes agent outputs. Evaluation compares a bare agent, skill v1, and skill v2 on 20–40 held-out task prompts under the same model and budget.

#### Task selection and research framing

Students pick one recurring task classmates do badly by hand—examples given include slides from a paper, a poster from a report, a literature table, data cards, a Godot scene, and a Manim lesson—then write the skill and treat it as a research object, asking whether it changes what the agent produces and for whom [P051].

#### Three-condition evaluation design

The core comparison is bare agent, skill v1, and skill v2 after eval-driven revision, on 20–40 held-out task prompts with the same model and same budget; a bonus condition places the skill in a second agent (Codex or Cursor) [P052].

#### Measures and secondary signals

Measurement covers task success on a blinded rubric, tokens and wall-clock per task, failures by type, and the skill's own token cost at load; installs, stars, or classmates' repeat use serve as a secondary signal [P052].

#### Required deliverables

Deliverables are the skill repository (SKILL.md, scripts, examples), the eval suite, the three-condition table, and a short "when not to use it" section [P052].

#### Starting resources

Suggested starting points include the Agent Skills specification, anthropics/skills (document, design and MCP-builder skills), superpowers, vercel-labs/agent-skills, huggingface/skills, and `claude plugin eval` for measuring whether a skill changes outputs [P053].



## C0284 · Level 1 · 16 entities

### Week 1 Setup Requirements Across NLP Course Project Tracks

The guide assigns week-1 setup tasks that differ by project track, from freezing prompts and rubrics to registering platform accounts and building schemas. Several tracks also specify matched-budget, held-out, and blinded-rubric evaluation practices.

#### Track A1 requires freezing the prompt and rubric in week 1 and using a short blinded rubric for visual criteria.

A1's week-1 task is to freeze prompt and rubric, and visual criteria are measured with a short blinded rubric [P037].

#### Chinese contests often require real-name registration and platform accounts, which should be started in week 1.

The guide states Chinese contests often require real-name registration and platform accounts (Tianchi, 息壤, 星辰) and that this should start in week 1 [P298].

#### Track A9's week-1 task is to define the task, 30 prompts, rubric, and bare-agent baseline.

A9 lists week 1 as task, 30 prompts, rubric, bare-agent baseline, comparing bare agent, skill v1, and skill v2 on 20–40 held-out task prompts [P052].

#### Track C2 requires an asset + preference schema and 10–20 assets in week 1.

C2's week 1 is asset + preference schema, 10–20 assets, with adaptation variants compared over the same asset library [P117].

#### Track H1 deploys a baseline to 20 users in week 1, and the guide requires held-out splits frozen in week 1.

H1's week 1 includes course corpus, interviews, and baseline deployed to 20 users [P313]; the experiment-design guidance requires a held-out split frozen in week 1 [P354].



## C0285 · Level 1 · 15 entities

### Position Paper with Embedded Measurement Audit (ICML Position-Track)

The guide describes a six-page position paper in ICML position-track format that must include at least one section reporting a measurement the student ran. It also specifies comparison against the strongest alternative, effect size and confidence interval reporting, and deliverables including probe code, data, and a one-page "if I am wrong" section.

#### The position paper must follow ICML position-track format and include a measurement section.

The paper is six pages in ICML position-track format covering claim, context, evidence by theme, best counter-argument, and recommendation, with an added requirement that at least one section reports a measurement the student ran [P236].

#### Acceptable measurement options include a small audit, a replication, or a classmate survey.

The measurement may be a small audit from E2–E6, a replication of a published finding on a current model, or a survey of 30 classmates [P236].

#### Replicating a 2023–2024 finding on 2026 models counts as a contribution.

Because models change every quarter, a replication of a 2023–2024 finding on 2026 models is itself described as a contribution [P236].

#### Claims must be compared against the strongest alternative, with effect size and confidence interval measured.

Students compare their claim against its strongest alternative using literature plus their own measurement; for the replication option, the original paper's effect is compared against the same probe on two 2026 models, and effect size and confidence interval of the probe must be measured [P237].

#### Deliverables include the paper, probe code and data, and a one-page "if I am wrong" section.

The deliverables are the paper, the probe's code and data, and a one-page "if I am wrong" section listing what evidence would change the student's mind; the recommendation's actionability (who, what, by when) and literature coverage are also assessed [P237].



## C0286 · Level 1 · 15 entities

### Business Model Canvas and Founder Reading in the NLP Course Project Guide

The guide asks teams to fill in a Business model canvas or Lean Canvas in week 1 and again in week 4 to show what changed [P303]. It also lists founder reading resources and lab startup examples [P329].

#### Canvas completion is a two-point exercise

The Business model canvas covers customer segments, value proposition, channels, revenue, cost structure, and key activities and partners; the canvas or the Lean Canvas fits on one page and should be filled in week 1 and again in week 4, showing what changed [P303].

#### Founder reading list is specified

The founder reading list includes YC Startup Library and Requests for Startups, Do things that don't scale, The Mom Test, Lean Canvas, Sequoia: AI's $600B question, a16z on the AI app layer, and 奇绩创坛 (MiraclePlus) for a Chinese accelerator's view [P329].

#### Lab startup examples are given

The guide lists lab startups and brainstorm slides: 薯塔AI (an AI study platform used by 60% of CUHK-Shenzhen undergraduates by April 2025) and 网事 (a tennis app with 1,000+ users) [P329].

#### Prototype teams have an incubation contact option

Teams with a working prototype can ask the instructor about incubation contacts and the CUHK-Shenzhen hospital deployment track via wangbenyou@cuhk.edu.cn [P329].



## C0287 · Level 1 · 13 entities

### Week 3 Milestones Across NLP Course Project Tracks

Week 3 tasks vary by track: A9 revises to skill v2 and adds a second agent with blinded rating, while other tracks run matched-budget or matched-latency trials, downstream evaluation, or build host and quiz components. Each track's Week 3 work is specified separately in the guide.

#### A9's Week 3 revises the skill to v2, adds a second agent, and performs blinded rating.

The A9 schedule places 'Week 3 revise to v2; second agent; blinded rating' after Week 2 skill v1, with the bonus condition being the skill in a second agent (Codex or Cursor) [P052].

#### A1's Week 3 runs matched-budget trials with held-out prompt variants.

A1 schedules 'Week 3 matched-budget trials, held-out variants' following the Week 2 harness work [P037].

#### B1's Week 3 covers seeds, downstream eval, and an optional larger run.

B1 lists 'Week 3 seeds, downstream eval, optional larger run' in its week-by-week plan [P072].

#### C10's Week 3 does a matched-latency comparison and horizon ablation.

C10 schedules 'Week 3 matched-latency comparison, ablate horizon' after training the predictive model and planner in Week 2 [P136].

#### C20's Week 3 builds the host character, all lessons, and a learner quiz.

C20 lists 'Week 3 host character, all lessons, learner quiz' following the Week 2 pipeline of slides, script, TTS, and pointer cues [P167].



## C0288 · Level 1 · 19 entities

### B12 Project: Teaching an LLM a New Modality via Small Adapters

The B12 project asks students to add a new modality (speech, bio-signals, or time series) to a frozen LLM through a small adapter, comparing text-only, soft-prompt, and cross-attention approaches. Evaluation centers on held-out-subject accuracy/F1, data efficiency, and text-retention.

#### Three adapter approaches are compared under matched conditions.

The project compares a text-only baseline (numbers serialised as text), a soft-prompt adapter, and a cross-attention adapter, using the same frozen LLM and same training examples [P097].

#### Ablations target alignment loss and patch size.

Students ablate the alignment loss or the patch size as part of the B12 project [P097].

#### Evaluation uses subject splits, data-efficiency curves, and retention.

Measures are task accuracy or F1 on held-out subjects (not held-out windows), data efficiency as a curve over training-set size, and whether the model still answers text questions (retention) [P097].

#### Deliverables include adapter code, subject-split evaluation, and a data-efficiency plot.

The project requires delivering the adapter code, the subject-split evaluation, and the data-efficiency plot [P097].

#### The track asks how time-series or bio-signal data should enter a frozen LLM.

A research question asks how time-series or bio-signal data should enter a frozen LLM—serialised text, soft-prompt adapter, or cross-attention—and which is most data-efficient on held-out subjects [P070]; the project frames this as asking how time should enter the model [P096].



## C0289 · Level 1 · 19 entities

### H1 AI Tutor Project: Deliverables, Metrics, and Interview Rules

The H1 AI tutor project compares a generic chat model, a retrieval-augmented version over the course corpus, and a grounded tutor with a no-final-answers guardrail on graded work, assigned to matched student groups [P313]. It requires ten user interviews following Mom Test rules and a one-page unit-economics memo [P313][P302].

#### Three tutor variants are compared across matched student groups.

The comparison covers a generic chat model, the same model with retrieval over the course corpus, and the grounded tutor with a "no final answers on graded work" guardrail, assigned to matched groups of students [P313].

#### Five measures are specified, including answer correctness on 50 course questions graded by the TA.

Metrics are answer correctness on 50 course questions (graded by the TA), week-2 retention, questions per active user, cost per active user, and a learning check on a quiz without the tutor [P313].

#### Deliverables include the deployed tutor, retention table, ten user interviews, and a one-page unit-economics memo.

The project must deliver the deployed tutor, the retention table, ten user interviews, and a one-page unit-economics memo [P313].

#### Interviews must follow Mom Test rules focused on past behaviour, not opinions about the idea.

The guide says to write the customer's problem in their words before touching a model and to interview ten people with Mom Test rules: past behaviour, not opinions about your idea [P302].

#### The entrepreneurship track frames unit economics as cost per active user per month versus willingness to pay.

That track's unit-economics table sets cost per active user per month (API tokens, hosting, support) against what they pay or would pay, and its poster shows the comparison and retention curve, not the logo [P301].



## C0290 · Level 1 · 6 entities

### B10 Discipline Brief: Bio-Signal Foundation Models and Held-Out Subject Evaluation

The B10 discipline brief covers bio-signals and time series, including an EEG foundation model paired with a $50 device, ECG-FM (1.3M ECGs, JAMA Network Open), NeuroLM, and a one-lead wearable ECG foundation model. Evaluation must use held-out subjects because window-level splits leak.

#### B10's bio-signal and time-series scope names specific models and resources.

The brief lists an EEG foundation model paired with a $50 device, ECG-FM with 1.3M ECGs in JAMA Network Open, NeuroLM bridging language and EEG, and a one-lead wearable ECG foundation model [P101].

#### Held-out subject evaluation is required, and window-level splits are flagged as leaking.

The brief states to evaluate on held-out subjects and that window-level splits leak [P101].

#### B12 separately proposes teaching an LLM a new modality via a small adapter.

B12's track is teaching an LLM a new modality (speech, bio-signals or time series) through a small adapter, starting from listed resources including ECG-FM and PhysioNet/MIMIC data [P098].

#### The EEG-on-a-$50-device and ECG-FM JAMA items also appear as X posts under B12.

B12 lists posts on X about an EEG foundation model on a $50 device and ECG-FM in JAMA Network Open among its starting points [P098].



## C0291 · Level 1 · 11 entities

### C10 JEPA-Style World Model Project: Fast Latent Planning vs. LLM Planner

The C10 project compares a frozen LLM planner, a small learned world model with model-predictive control, and a combined variant at matched wall-clock per episode. It measures task success on held-out starts, decisions per second, latency distribution, and success degradation under a cut decision budget.

#### Three planning approaches are compared at matched wall-clock per episode.

The comparison covers a frozen LLM planner using text observations with one call per step, a small learned world model with model-predictive control, and the two combined, where the LLM sets sub-goals and the latent planner executes [P136].

#### Evaluation metrics and a degradation check are specified.

The project measures task success on held-out starts, decisions per second, latency distribution, and how success degrades when the decision budget is cut [P136].

#### Required deliverables are listed.

Deliverables are the environment, training scripts, replay videos, and a plot of success against decision latency [P136].

#### A four-week schedule structures the work.

Week 1 covers environment, scripted baseline, and LLM planner; Week 2 trains the predictive model and CEM/MPC planner; Week 3 is the matched-latency comparison with horizon ablation; Week 4 covers the combined variant, plots, and write-up [P136].



## C0292 · Level 1 · 11 entities

### C5 Multi-Turn Language Editing for 3D Scenes: Project Guide Summary

C5 asks students to compare direct generation of scene edits against a typed action schema routed through a geometry checker, using follow-up references and corrections. It specifies metrics and a deliverable editor starting from EditRoom and three.js TransformControls.

#### C5 compares two edit-generation approaches under matched conditions.

The track contrasts direct generation of scene edits with a typed action schema whose outputs pass through a geometry checker covering collisions, reachability, and relation satisfaction, using the same model and same scenes [P125].

#### C5 requires multi-turn references and corrections.

The project includes follow-up references such as "no, the other one" and corrections in the editing interaction [P125].

#### C5 specifies four measures.

Evaluation measures relation satisfaction, unintended edits, invalid placements, and turns to success [P125].

#### C5 deliverable and starting point.

Students deliver an editor that reuses existing assets and replays its edit history, starting from EditRoom and three.js TransformControls [P125].

#### C9 is a separate track with different conditions and metrics.

C9 compares prompt-only, scene graph in context, and scene graph plus gaze/hand target on the same spoken commands and rooms, measuring command success judged by a geometry checker, unintended edits, clarification questions, and end-to-end latency [P133].



## C0293 · Level 1 · 26 entities

### C9 Week 2: Three Context Conditions for a Voice-Driven WebXR LLM Assistant

Week 2 of project C9 builds three context conditions for an LLM assistant that edits a WebXR scene by voice, using the same spoken commands, rooms, model and action schema. The variable is how much of the scene the model sees: nothing, a text scene graph, or the scene graph plus gaze and hand targets.

#### C9 compares three context conditions on identical spoken commands and rooms

The project compares prompt-only, scene graph in context, and scene graph + gaze/hand target, holding model and action schema fixed [P133]. The variable is explicitly how much of the scene the model gets to see: nothing, a text scene graph, or the scene graph plus the user's gaze and hand targets [P132].

#### Week 2 is scoped to the three context conditions and voice input

The schedule assigns Week 2 to three context conditions and voice input, after Week 1's scene, action schema and geometry checker [P133]. The user may be a headset wearer, a phone AR view user, or the browser's WebXR emulator [P132].

#### Measures include command success, unintended edits, clarification questions and latency

Command success is judged by a geometry checker covering placement, relation and no collisions; the project also measures unintended edits, clarification questions, and end-to-end latency from end of speech to visible change [P133].

#### A research question asks whether scene graph plus gaze/hand targets reduces wrong placements and clarification questions versus language alone

The question asks whether giving the assistant the scene graph plus the user's gaze and hand targets reduces wrong placements and clarification questions compared with language alone [P110]. This is posed as a question, not a stated result [P110].

#### Deliverables include a WebXR page, a replayable command set and per-condition recordings

The project must deliver a WebXR page running on Quest or in the emulator, a replayable command set, and recordings of each condition [P133]. Later weeks cover held-out commands and latency logs, then headset recordings and the write-up [P133].



## C0294 · Level 1 · 14 entities

### Week 4 Deliverables for the H AI Entrepreneurship Startup Prototype Track

The H AI entrepreneurship track requires a controlled comparison of two product versions on the same user tasks with a pre-decided metric, plus a poster showing the comparison and retention curve. Week 4 deliverables include a series page, completion data, and a write-up for the AI lecture series track.

#### Two product versions must be compared on identical user tasks with the metric fixed in advance.

The track specifies two versions of the product on the same user tasks (e.g., onboarding A vs. B, retrieval over course materials vs. a generic model, free vs. paid tier) with the metric decided in advance [P301].

#### The poster must present the comparison and retention curve rather than branding.

The poster shows the comparison and the retention curve, not the logo [P301].

#### A unit-economics table and one-page business memo are required deliverables.

Deliverables include a unit-economics table covering cost per active user per month (API tokens, hosting, support) against what they pay or would pay, and a one-page business memo [P301].

#### Week 4 for the AI lecture series track requires a series page, completion data, and a write-up.

The C20 AI lecture series schedule lists Week 4 as series page, completion data, write-up [P167].

#### The A1 track's Week 4 requires results and reproducible artifacts, including a results table across models.

The A1 track lists Week 4 results, reproducible artifacts, and deliverables including a results table across models [P037].



## C0295 · Level 1 · 17 entities

### Annual NLP Project Pitfalls: Measurement, Data, and Evidence Failures

The guide catalogs recurring pitfalls across project design, evaluation, data handling, and evidence practices. It pairs each failure mode with corrective actions such as fixing the budget, changing one thing, and showing the curve.

#### Confounded and underpowered comparisons undermine results

The guide warns against changing two things at once, comparing conditions at different token counts, using one seed, and stopping a learning curve before the comparison is meaningful; the prescribed remedy is to fix the budget, change one thing, and show the curve [P103].

#### Unsupported performance and adoption claims

It flags a '0.5B model' claim with no throughput or cost numbers, a pitch deck instead of a measurement, and 'users' who are the team's friends and never return; it advises shipping to twenty real users and measuring retention and cost [P103][P331].

#### Benchmark contamination and unchecked synthetic data

A benchmark overlapping training data and synthetic text nobody checked can make an 'improvement' reflect contamination, and teacher-model outputs may be released under a licence the teacher forbids [P103][P224].

#### Data provenance, consent, and citation support gaps

The guide lists a dataset with no license and no provenance, collecting personal data without consent, and a citation metric that checks format rather than support; it says to keep the validator, the card, and the overlap report in the repository [P331][P224].

#### Product and agent risks without cost or oversight

A chatbot wrapper with no moat and no cost table, plus promises to customers that an agent made and nobody caught, are presented as pitfalls; the guide recommends writing the memo a sceptical investor would want [P331].



## C0296 · Level 1 · 14 entities

### A10 Related-Work Survey Agent: Audit Against a Human Survey

A10 is an agent that writes a related-work survey, audited against a human one. It compares a one-shot survey prompt, a pipeline without the checker, and a pipeline with the checker under matched conditions.

#### Three configurations are compared under matched conditions

The comparison covers the one-shot survey prompt, the pipeline without the checker, and the pipeline with the checker, holding topic, model, and token budget constant [P055].

#### Four measures are specified

The measures are fabricated or mis-attributed references, coverage of the hidden survey's reference list, taxonomy agreement with the human survey via a blinded rubric, and cost [P055].

#### Deliverables include audit sheets and an unsupported-claims list

Deliverables are the pipeline, three generated surveys, the audit sheets, and a list of claims the agent made that no cited paper supports [P055].

#### Starting resources and a paired task

Starting points are AutoSurvey (NeurIPS 2024), The AI Scientist's first peer-reviewed publication, Semantic Scholar API, and OWL and OpenManus for autonomous agent scaffolds; the task pairs with D4 on faithfulness of AI-written scientific statements [P055].



## C0297 · Level 1 · 7 entities

### Lecture 8 Agent Workflow Slide: Tools, Frameworks, and Autonomous Agents

The Lecture 8 "agent workflow" slide covers Dify workflow, RAG corpora, MCP, tool hubs, and the autonomous agents OpenManus and OWL [P062]. A separate project option proposes auditing an agent-written related-work survey using OWL and OpenManus as autonomous agent scaffolds [P055].

#### Lecture 8 slide content spans workflow builders, RAG corpora, MCP, tool hubs, and autonomous agents.

The slide lists Dify (workflow builder), RAG corpora, MCP, tool hubs, and autonomous agents OpenManus and OWL [P062].

#### A related-work survey audit project proposes comparing three pipeline variants.

The option compares a one-shot survey prompt, a pipeline without the checker, and a pipeline with the checker, holding topic, model, and token budget constant [P055].

#### The survey audit measures fabrication, coverage, taxonomy agreement, and cost.

It measures fabricated or mis-attributed references, coverage of the hidden survey's reference list, taxonomy agreement via blinded rubric, and cost [P055].

#### OWL and OpenManus appear as scaffolds in the survey project option.

The project suggests starting from OWL and OpenManus for autonomous agent scaffolds, and pairs with D4 on faithfulness of AI-written scientific statements [P055].



## C0298 · Level 1 · 23 entities

### Community Report: Common Pitfalls in NLP Course Projects

The guide's 'Pitfalls we see every year' sections flag recurring methodological errors across evaluation, systems benchmarking, and bias auditing, and pair each with a corrective practice. Product-demo and agent-workflow tracks are also listed as project options.

#### Bias audits must define the harm and affected population before measuring.

The guide warns against measuring 'bias' without stating what harm it causes to whom, and directs readers to Blodgett et al. first; it also advises stating the claim, measuring it, reporting the interval, and saying who should act [P253]. A matched-persona audit track echoes this, telling students to define the harm before measuring it [P243].

#### Evaluation and systems benchmarking require controlled, reported protocols.

Pitfalls include timing without warm-up or synchronization, correctness checked on inputs the model saw, speedups against an unoptimized baseline only, averages instead of distributions, and a thermal-throttled GPU in one condition; the fix is keeping the protocol in the repo and running both conditions back to back, interleaved [P281]. Training pitfalls add comparing conditions at different token counts, benchmark/training-data overlap, one seed, and missing throughput or cost numbers [P103].

#### Audits and human studies need intervals and consent.

The guide lists an audit with ten prompts and no confidence intervals, and a human study with sensitive data and no consent, among recurring pitfalls [P253]. It also flags claims about 'the Global South' tested only in English [P253].

#### Product-demo and agent-workflow tracks are offered as project options.

Product demos include X Project Vend, text-to-cad, a vibe-coded game that shipped, a vibe-coded weekend project on Hacker News, and 'show me one vibe-coded game worth playing'; both enthusiasm and scepticism are framed as market data [P330]. The agent-workflow track lists the Agent Skills standard, anthropics/skills, and the skills.sh leaderboard, among other tools [P062].



## C0299 · Level 1 · 4 entities

### NLP Course Project Guide: Lecture and Tutorial Resources on LLMs and Post-Training

The course material lists Lecture 5 on LLMs and Lecture 6 on RL for post-training, plus Tutorial 2 covering SFT, LoRA/QLoRA, PPO, GRPO, and DPO. It also lists training stacks and tools such as nanochat, CS336 assignments, TRL, PEFT, verl, OpenRLHF, slime, and lm-evaluation-harness.

#### Lecture 5 focuses on LLMs and Lecture 6 on RL for post-training.

The course material names 'Lecture 5: LLMs' and 'Lecture 6: RL for post-training' as part of the listed material [P102].

#### Tutorial 2 covers SFT, LoRA/QLoRA, PPO, GRPO, and DPO.

Tutorial 2 is listed as 'SFT, LoRA/QLoRA, PPO, GRPO, DPO' in the course material [P102].

#### The guide lists training stacks and tools including nanochat, CS336 assignments, TRL, PEFT, verl, OpenRLHF, slime, and lm-evaluation-harness.

These items appear under 'Training stacks' in the course material listing [P102].



## C0300 · Level 1 · 31 entities

### C20 AI Lecture Series: Generated Courseware, TTS Narration and a Recurring Host

C20 asks students to turn the Lecture 10 AI-video page into a pipeline and produce a four-to-six-lesson series on one topic from one source, with generated slides, TTS narration, pointer cues, a recurring host and a quiz per lesson. Deliverables include the pipeline template, a series web page or playlist, scripts with source mappings, quiz data and a consent and rights note.

#### Series scope and per-lesson components

Students choose one topic and one source and generate four to six connected lessons covering outline, slides, script, narration, pointer cues and a short quiz per lesson, using the Lecture 10 page as the worked example [P163]. The series is delivered as a web page or playlist with scripts carrying source mappings and the quiz data [P166].

#### Evaluation measures and learner group

Evaluation covers factual errors against the source, timestamped narration–slide mismatches, a quiz and one transfer question per lesson for 10–20 learners, completion across the series (who reaches lesson 4?), and cost and minutes per finished lesson [P165]. An optional fourth condition is ten minutes of teacher editing per lesson [P165].

#### Host character and rights constraints

A recurring host can be an original mascot, a public-domain literary figure drawn in your own style, or a character whose rights you hold; commercial characters, voices or faces must not be used without permission [P164]. A consent and rights note is required for every voice, face and character used [P166].

#### Voice, face and labelling rules

Only your own voice and face, or those of people who agreed in writing, may be cloned, and videos must be labelled as AI-generated as China's 2025 rules on labelling AI-generated content require for public posts [P168].

#### Suggested tools and weekly schedule

Starting points include the Lecture 10 AI-video page, Paper2Video, PPTAgent, From MOOC to MAIC, TTS options CosyVoice 3 and IndexTTS 2, talking heads LivePortrait and Hallo, and slides-as-code tools Slidev, reveal.js and Manim [P168]. The schedule runs Week 1 topic, source, outline and one hand-made reference lesson; Week 2 pipeline; Week 3 host character, all lessons and learner quiz; Week 4 series page, completion data and write-up [P167].



## C0301 · Level 1 · 13 entities

### Interactive 3D and Education Track Notes from an NLP Course Project Guide

The guide describes a track placing language models inside 3D scenes, games, robot simulators, or animated characters, graded on controlled comparison rather than the demo. It also lists web 3D and interactive science viewer tools for education and interaction projects.

#### Track focus is LLM contribution inside 3D/game/simulator/character settings

The track asks what the language model actually contributes—spatial language, memory, grounded action, or interaction—and every project ends in something playable in a browser or watchable as a replay, though grading is on the controlled comparison behind the demo [P106].

#### 2026 toolchain lowers demo cost, leaving time for evaluation

Image-to-3D models export glTF assets that three.js loads directly, open world models produce editable scenes, and a frontier coding agent can scaffold a three.js project in an afternoon; the saved time should go to evaluation [P106].

#### Education and interaction stack lists viewers and generation tools

Open generation stacks include TTS options (CosyVoice 3, Qwen3-TTS, IndexTTS, Fish Speech, with licenses to check), video (Wan 2.2, HunyuanVideo 1.5, LTX-2), and animation (Manim, Remotion, Motion Canvas); interactive science viewers include Mol*, GlowScript / Web VPython, NASA 3D resources, and three.js [P171].

#### Web 3D tooling includes glTF loading and TransformControls

The web 3D, games, and lessons list names three.js (glTF loading, TransformControls), three-vrm, and Mixamo, plus Godot 4 for GameCraft-Bench and Playwright for isolated browser runs and screenshots; Mol*, GlowScript, Manim, Remotion, and Motion Canvas are also listed, with Gradio and Streamlit for prototyping UIs [P344].

#### A1 task requires a single runnable HTML three.js scene

The A1 task adapts the pelican-on-a-bicycle benchmark to a browser 3D coding task: the model must return one runnable HTML file with a frozen prompt specifying procedural geometry, coordinated pedaling and wheel rotation, scene/lights/camera/controls, and no SVG, 2D canvas drawing, external models, or prerendered animation [P035].



## C0302 · Level 1 · 23 entities

### C11 Skit Project: Direct vs. Planned Pipeline for Textbook Dialogues

C11 asks students to adapt a textbook passage into a 60–90 second English dialogue teaching four to six target words, voiced with an open TTS model and optionally animated [P149]. A comparison track pits a direct script prompt against a plan mapping each word and claim to the source before writing, using the same model, target words and running time [P150].

#### Core skit task and format references

The passage is adapted into a 60–90 second dialogue teaching four to six target words through context, voiced with an open TTS model and optionally animated; the Gaoyou duck-egg and WordsFunny posts serve as format references (tiny story, few characters, words appearing naturally) [P149].

#### Direct vs. planned pipeline comparison

The study compares a direct script prompt with a plan that maps each word and claim to the source before writing, holding model, target words and running time constant [P150].

#### Measures and deliverables

It measures factual fidelity to the passage, natural use of the words (blinded rubric), and learner transfer to new sentences (transfer quiz); deliverables are two versions of each skit, transcripts with source mappings, audio or video, and the quiz [P150].

#### Four-week schedule

Week 1 covers passage, word list and fidelity rubric; Week 2 the direct vs. planned pipeline and TTS; Week 3 blind rating and transfer quiz; Week 4 videos and write-up [P150].

#### Tool options

Listed tools include CosyVoice 3 (Apache-2.0, cross-lingual cloning), IndexTTS 2 (emotion control), Wan 2.2 or LTX-2 for clips, and Remotion to assemble subtitles and scenes programmatically [P151].



## C0303 · Level 1 · 13 entities

### A1 Project Guide: Procedural Pelican Harness and Starting Resources

The A1 track, "From one sentence to an interactive 3D world," centers on a procedural pelican on a bicycle and a hand-built harness. The harness is framed as the research contribution, with the pelican serving as the test case.

#### Harness procedure and purpose

The guide directs building the harness by running each artifact in an isolated browser, recording console errors, capturing fixed viewpoints and pedal phases, and replaying a camera interaction; it states the harness is the research contribution and the pelican is the test case [P036].

#### Starting materials for the track

The listed starting points are the original SVG prompt and results, Willison's 2025 talk and 2026 update, three.js docs, and Playwright for isolated rendering and screenshots [P038].



## C0304 · Level 1 · 6 entities

### A1 Procedural Pelican Bicycle: Frozen Prompt and Evaluation Plan

The A1 track adapts Simon Willison's pelican-on-a-bicycle benchmark into a browser 3D coding task requiring a single runnable HTML file built with procedural 3D geometry. The prompt is frozen, and the project compares one-shot generation against a repair loop at a matched call budget.

#### The frozen prompt specifies a polished interactive three.js pelican-on-bicycle scene with procedural geometry and coordinated pedaling animation.

The prompt requires constructing the pelican, bicycle, and environment with procedural 3D geometry, animating pedaling so legs follow pedals, wheels rotate consistently with movement, and the body moves in coordination, plus scene setup, lights, camera, and interactive controls [P035]. It explicitly excludes SVG, 2D canvas drawing, external models, and prerendered animation [P035].

#### The task requires returning one runnable HTML file.

The model must return a single runnable HTML file, and the prompt states 'Return one runnable HTML file' [P035].

#### Evaluation compares one-shot generation with a repair loop at a matched call budget.

The comparison is one-shot generation versus a repair loop that receives browser errors and rendered evidence, at a matched call budget [P037].

#### Held-out prompt variants and multiple measures are planned.

A few held-out prompt variants (another animal, another vehicle) are included, and measures cover launch success, visual recognizability, pedal–leg–wheel coordination, and working controls, using automated checks where possible and a short blinded rubric for visual criteria [P037].

#### Deliverables and a four-week schedule are specified.

Deliverables include the harness, all generated HTML files, screenshots per phase, rubric sheets, and a results table across models; the schedule is Week 1 freeze prompt and rubric, Week 2 harness with browser isolation, capture, replay, Week 3 matched-budget trials and held-out variants, Week 4 results and reproducible artifacts [P037].



## C0305 · Level 1 · 15 entities

### C8 Speech-to-Speech Voice Assistant: Barge-In and Interrupted-Intent Memory

C8 asks for a narrow-task voice assistant built from streaming ASR, an LLM, and streaming TTS, where the interaction design variable is how interruptions are handled and what is remembered across turns [P131]. It compares three turn-taking designs and measures task success, latency breakdown, and correctly handled interruptions [P131].

#### C8's task is a narrow-domain speech-to-speech assistant with streaming components.

The project is to build a voice assistant for a narrow task such as campus directions or a vocabulary drill, using streaming ASR, an LLM, and streaming TTS [P131].

#### C8 compares three interruption-handling designs.

The interaction-design variable is how interruptions are handled and what the assistant remembers across turns; the comparison is turn-taking without barge-in, barge-in with immediate stop, and barge-in plus a short memory of the interrupted intent [P131].

#### C8 specifies three measures and three deliverables.

It measures task success, end-to-end latency breakdown (ASR / LLM / TTS), and interruptions handled correctly, and delivers demo scripts, latency breakdowns, and a scripted instruction set with expected outcomes [P131].

#### C8 names starting tools including Silero VAD for barge-in detection.

The suggested starting points are CosyVoice 3 (Apache-2.0, streaming), Whisper, and Silero VAD for barge-in detection [P131].

#### CosyVoice 3, Whisper, Qwen3-TTS, and IndexTTS also appear in a broader speech tool list.

A separate speech listing names Whisper, CosyVoice 3, Qwen3-TTS, and IndexTTS [P343]; this is a tool inventory, not a C8 requirement.



## C0306 · Level 1 · 7 entities

### C12 Math Explanation Video: Storyboard Structure Comparison

The C12 project asks students to produce a math explanation video teaching one concept, such as why a secant slope approaches the tangent slope, using a single curve, two movable points and a line. The manipulated variable is the storyboard: unconstrained versus structured so each narrated step links to an equation and a visual event.

#### Video content and visual setup

The C12 video should teach one concept, exemplified by why a secant slope approaches the tangent slope, and a single curve, two movable points and a line are sufficient [P152].

#### Storyboard variable and comparison

The variable is the storyboard, either unconstrained or structured so each narrated step links to an equation and a visual event; the comparison is unconstrained storyboard versus structured storyboard, rendered with the same graphics and comparable running time [P152].

#### Measures

Measurement covers mathematical errors, timestamped narration–diagram mismatches, and a transfer question on a new graph [P152].

#### Deliverables

Deliverables are two short videos, an editable storyboard, and the scoring rubric [P152].

#### Suggested starting tools

Suggested starting points are Manim Community, Motion Canvas, and CosyVoice 3 for narration [P152].



## C0307 · Level 1 · 15 entities

### Open Generation Stacks for Lessons, Web 3D, and Games

The guide lists open generation tools for lesson content, including TTS, video, and animation stacks, and separately catalogs Web 3D and game tooling. Several tools recur across lesson, video, and 3D contexts.

#### Lesson generation stacks span TTS, video, and animation

The open generation stacks for lessons list TTS options CosyVoice 3, Qwen3-TTS, IndexTTS, and Fish Speech (with a license check), video tools Wan 2.2, HunyuanVideo 1.5, and LTX-2, and animation tools Manim, Remotion, and Motion Canvas [P171].

#### Web 3D and game tooling is grouped separately

The Web 3D, games, and lessons entry names three.js (glTF loading, TransformControls), three-vrm, and Mixamo, plus Godot 4 for GameCraft-Bench and Playwright for isolated browser runs and screenshots [P344].

#### Video and speech tools recur in the vision/speech/video/3D list

That list includes speech tools Whisper, CosyVoice 3, Qwen3-TTS, and IndexTTS, and video tools Wan 2.2, HunyuanVideo 1.5, LTX-2, and CogVideoX [P343].

#### A skit project pairs TTS, video, and Remotion

The C11 skit project proposes CosyVoice 3 (Apache-2.0, cross-lingual cloning), IndexTTS 2 (emotion control), Wan 2.2 or LTX-2 for clips, and Remotion to assemble subtitles and scenes programmatically [P151].

#### A math video project uses Manim, Motion Canvas, and CosyVoice 3

The C12 math explanation video starts from Manim Community, Motion Canvas, and CosyVoice 3 for narration [P152].



## C0308 · Level 1 · 20 entities

### B10 nanoGPT Speedrun Experiment: One Targeted Change at Fixed Budget

B10 is a nanoGPT speedrun experiment requiring one architecture or optimizer change at a fixed budget, implemented in a single-GPU scaled-down run and measured properly [P092][P090]. It runs over four weeks: reproduce the record at small scale, implement the change, matched-time runs with seeds and probe, then curves, diff, and write-up [P092].

#### B10's four-week structure and starting materials

Week 1 reproduces the record at small scale (throughput); Week 2 implements the change; Week 3 covers matched-time runs, seeds, and probe; Week 4 covers curves, diff, and write-up. Starting points listed are modded-nanogpt (records and changelog), nanoGPT and nanochat, Muon, the Epoch AI record timeline, the n-gram-hint record and rules debate, agents running the speedrun autonomously, records on X (39.9 s → 6.7 s explained), paired-head attention, a fused ReLU2 Triton kernel, the medium track, and Lecture 4: Transformer and beyond [P092].

#### Scope of the single change

The guide says to pick one idea (or a new one from Lecture 4: MLA, gated linear attention, a hybrid Mamba block, nGPT normalisation, μP scaling), implement it in a single-GPU scaled-down version of the run, and measure it properly [P090]. These are options, not requirements.

#### Fixed-budget, one-change framing and grading emphasis

The final project is a small research study: choose one question, build a working baseline, and test one targeted change under a fixed budget. Graded is clarity of the question, fairness of the comparison, and honesty of the write-up—not system size; one clean success and one well-explained failure is a good project [P001].

#### Record context and documented changes

Keller Jordan's modded-nanogpt made 'train GPT-2 124M to 3.28 validation loss on FineWeb' a public speedrun: 45 minutes in 2024, under two minutes by end of 2025, about 40 seconds by August 2026, and a disputed 6.7-second entry in late October 2026 using n-gram hints on idle CPUs. Each record is a documented change, including Muon, QK-norm, ReLU2 MLPs, U-net skip connections, value embeddings, sliding-window FlexAttention, logit soft-capping, paired-head attention, and fused Triton kernels [P089].

#### Related record details and open question

The 6.7-second record and rules debate are noted alongside 39.9 s (a 65B-entry n-gram table, new softmax and optimizer), 75.4 s from a faster ReLU2 kernel, paired-head attention giving 3% for zero parameters, and the question of why this is not fully automated yet [P100].



## C0309 · Level 1 · 18 entities

### nanoGPT Speedrun: Record Progression and Architecture Changelog

Keller Jordan's modded-nanogpt frames training GPT-2 124M to 3.28 validation loss on FineWeb as a public speedrun, progressing from 45 minutes in 2024 to about 40 seconds by August 2026, with a disputed 6.7-second entry in late October 2026. Each record is a documented change, and that changelog is described as a syllabus for architecture engineering.

#### The speedrun's target task and record timeline are explicitly stated.

The project is defined as training GPT-2 124M to 3.28 validation loss on FineWeb, with records of 45 minutes in 2024, under two minutes by the end of 2025, about 40 seconds by August 2026, and a disputed 6.7-second entry in late October 2026 [P089].

#### The disputed 6.7-second entry relies on n-gram hints on idle CPUs.

The late-October 2026 entry is described as disputed and as using n-gram hints built on idle CPUs [P089]; a related item lists 39.9 s for a 65B-entry n-gram table with a new softmax and optimizer [P100].

#### Documented changes span optimizers, normalization, MLPs, attention, and kernels.

Named changes include the Muon optimizer, QK-norm, ReLU2 MLPs, U-net skip connections, value embeddings, sliding-window FlexAttention, logit soft-capping, paired-head attention, and fused Triton kernels [P089].

#### The changelog is presented as an architecture-engineering syllabus.

The report states that the changelog of documented changes is a syllabus for architecture engineering [P089].

#### An open question asks why the process is not fully automated yet.

The guide poses 'why is this not fully automated yet?' alongside the speedrun and rules debate [P100].



## C0310 · Level 1 · 17 entities

### Final Project Guide: Grading, Deliverables, and Schedule

The final project is a small NLP research study with a poster presentation, research report, and reproducibility materials as deliverables. Grading emphasizes clarity of the question, fairness of the comparison, and honesty of the write-up rather than system size.

#### Grading criteria and acceptable outcomes

What is graded is the clarity of the question, fairness of the comparison, and honesty of the write-up; a project showing one clean success and one well-explained failure is considered good [P001].

#### Point allocation and bonuses

The final project contributes 55 points (poster 10, report 45), with bonuses for TA favourites (+2), instructor favourites (+1), early-bird submission (+2), and code reproducibility (+1); a serious ethics concern costs 1 point and the project credit is capped at 55 [P023].

#### Key dates and poster logistics

The final project is released October 30 with Lecture 6; poster submission is due December 17 at 17:00, with on-time posters printed by the teaching team and late posters printed by the team, and poster presentations on December 18 feature a 4-minute pitch per team rated by other groups and TAs [P022].



## C0311 · Level 1 · 13 entities

### Community Report: Team Roles, Proposals, and Final Report Requirements

The guide describes flexible team sizes, an optional one-page proposal, and a final report with a required contribution statement. It also gives an example contribution statement assigning evaluation, annotation, baseline, method, experiments, and writing roles.

#### Teams may be solo or of two or three; larger teams must justify workload and responsibilities.

The guide permits working alone or in a team, suggests two or three members, and requires a larger team to explain how workload and individual responsibilities justify its size [P027]. Each student is assessed individually, and the report carries a contribution statement [P027].

#### The one-page proposal is optional and is recommended when early feedback is needed.

The optional one-page proposal is worth writing whenever the research question, evaluation method, or compute budget needs early feedback [P027]. It should state the question and motivation, closest prior work, data or environment, baseline, proposed change, primary metric, resource budget, and a smaller fallback experiment [P027].

#### An example contribution statement assigns specific roles to Alice and Bob.

In the example, Alice designed the evaluation and annotated the held-out cases; Bob implemented the baseline and the proposed method; both ran experiments and wrote the report [P028].

#### The final report has a six-page main-text limit and required sections.

The final report allows at most six pages of main text in the course report template, covering motivation, related work, method, evaluation, results, failures and limitations, plus a contribution statement and a generative-AI use statement [P025]. Readers are told to read the writing tips first [P025].

#### The final report is graded on four weighted criteria.

The report scoring is technical excitement 10, technical soundness 15, writing clarity 15, and individual contribution 5 [P025].



## C0312 · Level 1 · 14 entities

### Final Report Requirements and Grading for the NLP Course Project

The final report is limited to at most six pages of main text in the course report template and must include specified sections plus contribution and generative-AI use statements. The report is worth 45 points, with grading weighted across technical excitement, technical soundness, writing clarity, and individual contribution.

#### The final report has a six-page main-text limit and a required section set.

The report allows at most six pages of main text in the course report template and lists motivation, related work, method, evaluation, results, failures and limitations, plus a contribution statement and a generative-AI use statement [P025].

#### Report grading uses four weighted criteria.

The stated weights are technical excitement 10, technical soundness 15, writing clarity 15, and individual contribution 5 [P025].

#### The final report is due December 25 at 23:59 and contributes 45 points.

The final report is due December 25, 23:59; the final project contributes 55 points total (poster 10, report 45) [P023].

#### Bonus and penalty adjustments apply to the project credit, which is capped.

Bonuses are TA favourites (+2), instructor favourites (+1), early-bird submission (+2), and code reproducibility (+1); a serious ethics concern costs 1 point, and the project credit is capped at 55 [P023].



## C0313 · Level 1 · 5 entities

### Lecture 7: LLM Agents and Harness Engineering (November 6)

Lecture 7 covers LLM Agents and Harness Engineering, including effective harnesses for long-running agents, harness engineering at OpenAI, and harness engineering for coding-agent users. It is scheduled for November 6 and serves as background for Track A.

#### Lecture 7 is scheduled for November 6 and provides background for Track A.

The schedule lists November 6 as Lecture 7: LLM Agents and Harness Engineering (background for Track A) [P022].

#### Lecture 7's listed topics include effective harnesses for long-running agents, harness engineering (OpenAI), and harness engineering for coding-agent users.

Course material for Lecture 7 lists these three topics alongside the lecture title [P059].

#### Lecture 6 is the backbone reading for Track A, not Lecture 7.

The guide states Lecture 6 "Agent design patterns and scaffolds" is the backbone reading for Track A [P059], while Lecture 7 is described as background for Track A [P022].

#### The final project was released October 30 with Lecture 6, and team formation plus an optional one-page proposal are due November 20.

The schedule shows the final project released October 30 with Lecture 6, and team formation and optional one-page proposal due November 20, one week after Lecture 8 [P022].



## C0314 · Level 1 · 8 entities

### Kernel Agents, Reward Hacking, and Fresh-Input Checks in the NLP Course Guide

The guide points readers to 2026 reading on kernel agents (KernelBench-Verified, KernelArc, FastKernels, KernelGenBench) whose common thread is reward hacking and measurement noise, with fresh-input checks as the defence [P279]. It also describes an F1 feedback project comparing independent sampling and repair variants on KernelBench, measuring correctness on fresh inputs [P260].

#### 2026 reading list on kernel agents and its shared concern

The guide lists 2026 reading on kernel agents: KernelBench-Verified, KernelArc, FastKernels, and KernelGenBench, and states the common thread is reward hacking and measurement noise, with fresh-input checks as the defence [P279].

#### F1 project compares feedback variants under the same budget

The F1 project on GPU kernel generation on KernelBench compares independent sampling, repair with error feedback, and repair with profiler feedback, all at the same budget [P260].

#### F1 measurement requirements include fresh-input correctness

The F1 project requires measuring correctness on fresh inputs, compilation time separately, speedup against eager and compiled PyTorch, and the fraction of tasks both correct and faster than each baseline [P260].

#### F1 deliverables and four-week schedule

F1 deliverables are the harness, generation traces, and the per-task table; the schedule runs week 1 install and reproduce one level-1 task end to end, week 2 feedback loop variants, week 3 run the subset with fresh-input checks, and week 4 profiles, table, and write-up [P260].

#### Related talk and competitions, with verification caveats

The guide references the Stanford CS25 V6 talk on serving transformers and lists live competitions in this area, including FlagOS/IEEE (listed as closing mid-November; verify) and AMD + GPU MODE on MI355X (listed on ML Contests; verify dates), plus public KernelBench CUDA and KernelBench Mega leaderboards, with Track G holding the full list and dates [P279].



## C0315 · Level 1 · 15 entities

### F1 Feedback for GPU Kernel Generation on KernelBench: Project Scope and Schedule

The F1 project compares independent sampling, repair with error feedback, and repair with profiler feedback under the same budget, measuring correctness on fresh inputs, compilation time separately, speedup against eager and compiled PyTorch, and the fraction of tasks both correct and faster than each baseline. It delivers the harness, generation traces, and a per-task table across a four-week schedule.

#### Three feedback-loop variants are compared under an equal budget.

The project compares independent sampling, repair with error feedback, and repair with profiler feedback, all at the same budget [P260].

#### Evaluation covers correctness, compilation time, speedup, and a combined correctness-and-speed fraction.

Measures are correctness on fresh inputs, compilation time measured separately, speedup against eager and compiled PyTorch, and the fraction of tasks both correct and faster than each baseline [P260].

#### Deliverables are the harness, generation traces, and a per-task table.

The project is to deliver the harness, generation traces, and the per-task table [P260].

#### The four-week plan sequences setup, variants, subset checks, then profiles and write-up.

Week 1 is install and reproduce one level-1 task end to end; Week 2 is feedback loop variants; Week 3 is run the subset and fresh-input checks; Week 4 is profiles, table, and write-up [P260].

#### Starting resources include KernelBench and, for Ascend NPUs, CANN Bench.

Starting points listed are KernelBench, KernelBench v0.1, KernelBench-Verified, TritonBench, GPU MODE lectures, and for Ascend NPUs CANN Bench [P260].



## C0316 · Level 1 · 11 entities

### F4 Quantization and Distillation Cost Evaluation

F4 asks teams to quantize one model with two or three backends (AWQ, GPTQ, FP8) and optionally distil a smaller student, measuring accuracy deltas on long-context, math, and code tasks rather than only perplexity [P263]. Pruning variants named are LLM-Pruner and ShortGPT [P263].

#### Quantization backends and optional distillation

The track specifies quantizing one model with two or three backends (AWQ, GPTQ, FP8) and optionally distilling a smaller student [P263].

#### Accuracy deltas on task types, not just perplexity

Accuracy deltas should be measured on tasks that matter (long-context, math, code) rather than only perplexity [P263].

#### Pruning variants named

The pruning variants listed are LLM-Pruner and ShortGPT [P263].

#### Matched-memory comparison and measurements

Teams compare precision levels and backends at matched memory, measuring per-task accuracy deltas, memory, throughput, and where it breaks first [P263].

#### Deliverables and starting resources

Deliverables are recipes and a break-point table, starting from llm-compressor, LLM-Pruner, and ShortGPT [P263].



## C0317 · Level 1 · 9 entities

### F3 Engine Comparison Under Identical Prompts: Energy, Latency, and Tuning

F3 compares vLLM, SGLang, and llama.cpp (and TensorRT-LLM if available) on the same model, prompts, and hardware, with a careful protocol and an honest table including joules per token. It also compares engines' default versus tuned settings and delivers a bench harness, profiles, and tuning guidelines.

#### Engines and comparison conditions for F3

F3 compares vLLM, SGLang, and llama.cpp, adding TensorRT-LLM if available, all on the same model, prompts, and hardware [P262]. The starting engines are vLLM, SGLang, and llama.cpp [P262].

#### Required measurements and deliverables

The comparison measures tokens per second, latency distribution, power, energy per token, and output equivalence [P262]. Deliverables are a bench harness, profiles, and tuning guidelines [P262].

#### Default versus tuned settings

F3 explicitly compares engines and their default versus tuned settings [P262], and the contribution is framed as a careful protocol and an honest table including joules per token [P262].



## C0318 · Level 1 · 10 entities

### KernelBench Iterative Repair Feedback Track

This track proposes comparing independent candidates against iterative repair using compiler, correctness, or profiler feedback on a fixed KernelBench subset under a shared generation budget. It also asks how many results are both correct and faster than each baseline.

#### Core comparison: independent candidates vs. iterative repair under a shared budget

The track picks a fixed subset and compares independent candidates with iterative repair receiving compiler errors, correctness failures on fresh inputs, or profiler traces, all under a shared generation budget [P259]. The research question asks whether iterative repair with compiler, correctness or profiler feedback beats independent candidates at a shared generation budget on a fixed KernelBench subset [P257].

#### Secondary metric: count of correct-and-faster-than-baseline results

The research question asks how many results are both correct and faster than each baseline [P257], following the setup that compares candidates on a fixed KernelBench subset [P259].

#### Feedback types are options, not requirements

Iterative repair may receive compiler errors, correctness failures on fresh inputs, or profiler traces [P259]; the question frames these as feedback alternatives (compiler, correctness or profiler) rather than mandating all [P257].

#### KernelBench task scope

KernelBench asks a model to replace a PyTorch reference module with a faster kernel, spanning level 1 single operators, level 2 fused operators, and level 3 full architectures [P259].



## C0319 · Level 1 · 8 entities

### Serving and Kernel Project Options in an NLP Course Guide

The guide lists serving and kernel topics spanning vLLM, SGLang, llama.cpp, MLX, llm-compressor, EAGLE, KernelBench, TritonBench, GPU MODE lectures, and Triton [P347]. It proposes projects on kernel-generation feedback, engine comparison with energy, mixed short/long request serving, and quantization/distillation costs [P260][P262][P261][P263].

#### KernelBench feedback project compares sampling and repair variants under a fixed budget.

F1 compares independent sampling, repair with error feedback, and repair with profiler feedback at the same budget, measuring correctness on fresh inputs, compilation time separately, speedup against eager and compiled PyTorch, and the fraction of tasks both correct and faster than each baseline [P260]. It lists KernelBench, KernelBench v0.1, KernelBench-Verified, TritonBench, GPU MODE lectures, and CANN Bench for Ascend NPUs as starting points [P260].

#### Engine comparison project uses identical prompts and includes energy per token.

F3 compares vLLM, SGLang, llama.cpp, and TensorRT-LLM if available on the same model, prompts, and hardware, including joules per token and default versus tuned settings [P262]. It measures tokens per second, latency distribution, power and energy per token, and output equivalence [P262].

#### Mixed-workload serving project varies scheduler knobs and reports per-class latency.

F2 replays short interactive requests and long prompts on one model and one GPU, varying the batched-token budget and other scheduler knobs, and compares scheduler settings on the same arrival trace [P261]. It measures median and p95 time to first token, inter-token latency, and throughput by request class [P261].

#### Quantization and distillation project measures task accuracy deltas, not only perplexity.

F4 quantizes one model with two or three backends (AWQ, GPTQ, FP8) and optionally distils a smaller student, measuring accuracy deltas on long-context, math, and code tasks rather than only perplexity [P263]. It also lists pruning variants LLM-Pruner and ShortGPT and compares precision levels and backends at matched memory [P263].



## C0320 · Level 1 · 5 entities

### KernelBench Feedback Study for GPU Kernel Generation

The project asks a model to replace a PyTorch reference module with a faster kernel across KernelBench levels 1-3, comparing independent sampling against repair with error or profiler feedback under a shared generation budget.

#### KernelBench task scope and levels

KernelBench asks a model to replace a PyTorch reference module with a faster kernel, spanning level 1 single operators, level 2 fused operators, and level 3 full architectures [P259].

#### Fixed subset and shared budget

The guide directs picking a fixed subset and comparing independent candidates with iterative repair under a shared generation budget [P259].

#### Three comparison conditions

The comparison is independent sampling versus repair with error feedback versus repair with profiler feedback, all at the same budget [P260].

#### Feedback signals and metrics

Repair receives compiler errors, correctness failures on fresh inputs, or profiler traces [P259]; measures include correctness on fresh inputs, compilation time measured separately, speedup against eager and compiled PyTorch, and the fraction of tasks both correct and faster than each baseline [P260].

#### Deliverables and schedule

Deliverables are the harness, generation traces, and per-task table, with a four-week plan: install and reproduce one level-1 task end to end, feedback loop variants, run the subset with fresh-input checks, then profiles, table, and write-up [P260].



## C0321 · Level 1 · 16 entities

### Lecture 8 Project Guide: Tracks, Briefs, and Resources

Lecture 8 supplies the questions and briefs for several project tracks, including AI-for-society position papers, generative AI for education and special audiences, vertical models, and RAG corpora. It also names lab examples, compute options, and related course topics.

#### AI-for-society track asks for a position backed by a self-run measurement on one Lecture 8 question.

The track requires taking a clear position on one question and backing it with a measurement you ran yourself; the listed questions include gender inequality, minority languages and dialects, welfare of people with disabilities, the Global South, and wealth concentration versus productivity spread [P225].

#### Education and special-audience briefs add audiences beyond the classroom, with human studies optional.

Lecture 8 adds audiences beyond the classroom—young children, special groups, specific professions and majors—served by a reusable, hand-curated content pipeline (brief C19); a scripted evaluation with a transfer quiz is enough for a strong report, and human studies are welcome but optional [P145].

#### Vertical-model brief B11 uses the Tutorial 2 recipe and names GrammarGPT and RAG-Instruct as lab examples.

B11 starts from Tutorial 2 notebooks and lists HuatuoGPT, HuatuoGPT-II, ORLM, GrammarGPT, and RAG-Instruct as other lab examples from Lecture 8 [P095]; Lecture 8's first topic is the vertical LLM, and the question is which stage buys what for your domain at a fixed budget [P093].

#### RAG corpus brief D14 replicates OpenEvidence with sourced chunks and gold evidence spans.

Lecture 8 asks you to replicate OpenEvidence, a medical answer engine whose every sentence points at a guideline or trial; part one builds a corpus where every chunk carries source, date, version and section, with a question set and gold evidence spans measuring retrieval [P218].

#### Compute guidance includes possible Huawei Ascend access announced in Lecture 8.

Lecture 8 announced possible access to Ascend NPUs for training and inference adaptation; teams interested in porting a brief to CANN should say so in the proposal, and planning the small-scale version first is advised [P351].



## C0322 · Level 1 · 7 entities

### AI for Society Track: Position Papers, Audits, and Interventions

This track asks students to take a clear position on a question about AI's societal future and back it with a measurement they ran themselves. Deliverables may be a position or perspective paper, an audit study, or an intervention, all graded on a falsifiable claim and an honest test of it.

#### Three deliverable formats are accepted, all graded on the same criterion.

The deliverable can be a position or perspective paper styled after the ICML and NeurIPS position tracks, an audit study with a controlled design, or an intervention that measurably helps a group; all three are graded on a falsifiable claim and an honest test of it [P226].

#### Students must take a position and support it with their own measurement.

The track asks students to take a clear position on one question about AI's societal future and back it with a measurement they ran themselves [P225].

#### Candidate questions come from Lecture 8.

The questions Lecture 8 raised are listed as the ones for this track: whether AI widens gender inequality, reduces the voice of minority languages and dialects, cuts or extends the welfare of people with disabilities, leaves the Global South behind, or concentrates wealth versus spreading productivity [P225].

#### Position papers have specified required components.

A position paper needs a one-sentence claim someone could disagree with, the strongest opposing view stated fairly, literature evidence organized by theme rather than listed, one piece of evidence the student produced (an audit, replication, survey, or cost calculation), and a concrete recommendation with who should act [P227].

#### Position-track review criteria differ from novelty standards.

ICML's position track asks reviewers to judge whether the argument is well-supported and advances the discussion, not whether the method is novel [P227].



## C0323 · Level 1 · 8 entities

### Track B Model-Building Briefs and B11 Vertical-Model Recipe

Track B covers vertical models, new modalities, and nanoGPT experiments, with three briefs following Lecture 8: B10, B11, and B12. B11 builds a vertical model using the Tutorial 2 recipe and compares several training configurations under matched conditions.

#### Fixed-budget learning-curve plotting applies across Track B choices

Whatever option is chosen, the guide says to change one thing at a fixed budget and plot the learning curve [P066].

#### Three briefs follow Lecture 8: B10, B11, B12

The briefs are a nanoGPT speedrun architecture experiment (B10), a vertical model using the Tutorial 2 recipe (B11), and a new modality such as speech, bio-signals, or time series (B12) [P066].

#### B6 post-training asks for an original variant, not a reproduction

B6 asks for a variant of your own, such as which tokens learn, which data, or a cheaper PPO, rather than a reproduction [P066].

#### B11 compares training recipes under matched conditions

B11 compares base + RAG, SFT, CPT + SFT, and SFT + DPO/GRPO using the same base model, held-out domain test, and GPU hours, then adds RAG on top of the best to test whether retrieval and training are substitutes or complements [P094].

#### B11 measures domain quality, forgetting, hallucination, and cost

B11 measures domain accuracy or rubric score, general-task regression (forgetting), hallucination rate on unanswerable questions, and cost per stage [P094].



## C0324 · Level 1 · 11 entities

### B11 Vertical Model Recipe: Comparison, Metrics, and Four-Week Plan

The B11 vertical model track uses a Tutorial 2 recipe of continued pre-training, SFT, preference optimization, and RAG, comparing several configurations on a shared base model and held-out domain test. It specifies metrics, deliverables, and a four-week schedule.

#### B11's recipe and comparison set

B11 is described as a vertical model with the Tutorial 2 recipe: continued pre-training, SFT, preference optimization, and RAG. The comparison covers base + RAG, SFT, CPT + SFT, and SFT + DPO/GRPO, using the same base model, same held-out domain test, and same GPU hours [P094].

#### RAG-on-best test and metrics

The plan adds RAG on top of the best configuration to see whether retrieval and training are substitutes or complements. Metrics are domain accuracy or rubric score, general-task regression (forgetting), hallucination rate on unanswerable questions, and cost per stage [P094].

#### Required deliverables

Deliverables are the recipe with configs, the domain test set with a data card, and a stage-by-stage table [P094].

#### Four-week schedule

Week 1 covers domain data, test set, and base + RAG baseline; Week 2 covers SFT and CPT runs; Week 3 covers DPO/GRPO and forgetting checks; Week 4 covers the table and write-up [P094].



## C0325 · Level 1 · 10 entities

### Vertical Model Recipe: Stage Comparison and SFT Data Formats

This track compares post-training stages for a vertical domain under a fixed GPU budget and asks whether retrieval and training are substitutes or complements [P070][P094]. It also covers building a training dataset in the format a given stage expects [P214].

#### Stage comparison plan and deliverables

The B11 recipe compares base + RAG, SFT, CPT + SFT, and SFT + DPO/GRPO on the same base model, held-out domain test, and GPU hours, adding RAG on top of the best configuration to test substitutes versus complements [P094]. Deliverables are the recipe with configs, a domain test set with a data card, and a stage-by-stage table [P094].

#### Research question on stage value at fixed budget

The track asks which post-training stage (continued pre-training, SFT, preference optimization, retrieval) buys the most for a vertical domain at a fixed GPU budget, and whether retrieval and training are substitutes or complements [P070].

#### SFT message format and dataset checks

For SFT, the expected format is `{messages: [{role, content},...]}` with a chat template, or prompt/response pairs, with checks on response correctness, instruction diversity, length balance, decontamination, and teacher-model output licence [P214]. Example datasets named are Tulu 3 SFT, Magpie, and Huatuo-26M [P214].

#### Week-by-week schedule

Week 1 covers domain data, test set, and base + RAG baseline; Week 2 covers SFT and CPT runs; Week 3 covers DPO/GRPO and forgetting checks; Week 4 covers the table and write-up [P094].

#### Starting resources

Starting points are Tutorial 2 notebooks, HuatuoGPT and HuatuoGPT-II (one-stage domain adaptation), ORLM, GrammarGPT, RAG-Instruct, TRL, LLaMA-Factory, and Lecture 9 [P095].



## C0326 · Level 1 · 5 entities

### D14 Evidence-Based RAG Corpus and OpenEvidence Replication Project

D14 asks students to replicate OpenEvidence by building an evidence-based corpus in an accessible domain, with chunk metadata and a gold-span question set for retrieval measurement. The schedule spans four weeks from sourcing and chunking to verifier, RAG runs, and release.

#### D14's target is replicating OpenEvidence, a medical answer engine citing guidelines or trials per sentence.

The lecture frames the task as replicating OpenEvidence, described as a medical answer engine whose every sentence points at a guideline or trial [P218].

#### Part one builds a domain corpus where every chunk carries source, date, version and section, and a question set with gold evidence spans measures retrieval.

The corpus is built in an accessible domain, and every chunk carries source, date, version and section, while a question set with gold evidence spans measures retrieval [P218].

#### The four-week plan runs sources and metadata chunking with 100 questions with spans, then rephrasing and synthesis pipelines, then a verifier and four-condition RAG runs, then error analysis, release and write-up.

Week 1 covers sources, chunking with metadata, and 100 questions with spans; Week 2 rephrasing and synthesis pipelines; Week 3 verifier and four-condition RAG runs; Week 4 error analysis, release, write-up [P221].

#### Starting resources include OpenEvidence as target, Cosmopedia, Nemotron-CC synthetic rephrasing, EntiGraph, synthetic-data posts, and ALCE for citation evaluation.

The listed start-from resources are OpenEvidence (the target), Cosmopedia, Nemotron-CC synthetic rephrasing, EntiGraph, posts on X on the Hugging Face synthetic-data playbook and Meta's Autodata, and ALCE for citation evaluation [P221].



## C0327 · Level 1 · 3 entities

### Track A Readings and Lecture 6 in Stanford CS329Z (Fall 2026)

Stanford CS329Z: Engineering AI Agents (Fall 2026) lists Lecture 6 on design patterns and scaffolds and Lecture 8 on multi-agent systems as the Track A readings. The course is structured around three challenges: decomposition, data, and evaluation.

#### Lecture 6 and Lecture 8 are the Track A readings

The course lists Lecture 6 (design patterns and scaffolds) and lecture 8 (multi-agent systems) as the Track A readings [P336].

#### Course structure centers on three challenges

The course is structured around three challenges: decomposition, data, and evaluation [P336].

#### HW1 uses no framework

HW1 builds a company assistant with no framework, described as "just a chat-completion call and code you write yourself" (brief A4) [P336].

#### Syllabus topics and final demos

Syllabus, slides and homework cover RAG, tool use, agent loops, DSPy and LangGraph, data curation, and evaluation, with final demos Dec. 7–11 [P336].



## C0328 · Level 1 · 11 entities

### D13 Dataset-Building Guidance: Stage Formats, Quality Checks, and Lab Datasets

The D13 brief asks teams to build and release a training dataset for one stage in that stage's expected format, choosing the stage first because format and quality checks follow from it [P213]. Lab datasets to study include Huatuo-26M, VLFeedback, BlendNet, and FreedomIntelligence on Hugging Face, with readers asked to read the data cards and consider additions [P222].

#### Stage selection precedes format and quality-check decisions

The guide instructs choosing the stage first, since the row format and quality checks follow from it, and suggests building 2k–50k items with provenance for an under-covered domain or audience [P213].

#### Preference-stage format and checks

For preference (DPO, reward model), the expected format is `{prompt, chosen, rejected}` or ranked lists with rater IDs and rationale; relevant checks are inter-rater agreement, position and length bias, rubric used, and where the pairs came from [P215].

#### Public preference dataset examples

HelpSteer2, UltraFeedback, and VLFeedback are listed as public examples for the preference stage [P215].

#### Lab datasets and data-card review

Lab datasets to study are Huatuo-26M, VLFeedback, BlendNet (CAD scripts), and FreedomIntelligence on Hugging Face; readers are asked to read their data cards and ask what they would add [P222].

#### Lecture 8 lab examples and validation by training

The Lecture 8 lab examples are Huatuo-26M, MedPajama, and VLFeedback, and the guide proposes validating a dataset by training a small model on it against the same model on an existing dataset of the same size [P213].



## C0329 · Level 1 · 17 entities

### A6 Test-Time Scaling: Thinking-Step and Verifier-Strength Sweep

A6 asks teams to improve solution quality by spending more inference compute within a stated latency and cost budget, comparing methods on shared problems. Deliverables include a minimal reproducible harness and a frontier plot.

#### A6's method menu and task scope

A6 lists methods including self-consistency over diverse samples, reflection loops, solution + verifier dual tracks, beam or tree search, and evidence sampling with self-checking, applied to grade-school to olympiad math, code generation or repair, and knowledge QA with citations [P047].

#### Core comparison: thinking steps and verifier strength

The project calls for a sweep over "thinking steps" and "verifier strength" for two or three methods on the same problems [P047].

#### Measurement and robustness

Teams measure accuracy or Pass@k against latency and token cost, plus robustness across seeds [P047].

#### Required deliverables

A6 requires a minimal reproducible harness and the frontier plot [P047].

#### Starting materials

Suggested starting points are Let's Verify Step by Step, outcome-supervised value models, the public AIMO 3 problems as a hard math set, and Lecture 6 slides [P047].



## C0330 · Level 1 · 14 entities

### B6 Twist on SFT or RL: Token Selection and Weekly Plan

B6 explores training on the right tokens, data, or with a cheaper PPO, with a four-week plan from baseline to write-up. It lists token-selection options and a Pass@k question about whether RL expands reasoning beyond the base model.

#### Token-selection options under B6

Options include Rho-1 (train only on tokens a reference model marks useful), high-entropy minority tokens (RL gradients on the 20% "forking" tokens match or beat full updates), and DFT (rescale each SFT token loss by its probability, one line) [P080]. Further listed options are selecting tokens by disagreement between two checkpoints, applying the high-entropy mask to SFT instead of RL, stopping gradient on tokens copied from the prompt, and selecting by the verifier's credit for each step [P080].

#### Four-week schedule

Week 1 is the baseline recipe running end to end; Week 2 reproduces the published variant at small scale; Week 3 is your twist and its ablation with two seeds; Week 4 covers Pass@k, an out-of-distribution set, and the write-up [P085].

#### Pass@k question and starting materials

For the Pass@k question, the guide asks whether RL expands reasoning beyond the base model, citing SFT memorizes, RL generalizes and Lecture 6 slides [P085]. Starting points are Tutorial 2 notebooks (SFT, reward model + PPO, GRPO, DPO) plus TRL, verl, OpenRLHF, slime, and SimpleRL [P085].



## C0331 · Level 1 · 8 entities

### B5 Mechanistic Interpretability at Scale: SAE Causal Consistency Project Resources

The B5 project track asks whether SAE features have consistent causal effects, starting from Gemma Scope, SAE scaling/evaluation work, SAELens, TransformerLens, and the AIMO Interpretability Challenge (NeurIPS 2026) for a reasoning-model variant. Supporting tooling for interpretability and training/data is also listed.

#### B5's research focus is whether SAE features have consistent causal effects.

The B5 track is framed as mechanistic interpretability at scale, with the question of consistent causal effects of SAE features as its stated focus [P078].

#### Starting resources for B5 include Gemma Scope, SAE scaling/evaluation, SAELens, and TransformerLens.

The guide lists Gemma Scope, Scaling and evaluating sparse autoencoders, SAELens, and TransformerLens as starting points for B5 [P078].

#### A reasoning-model variant is tied to the AIMO Interpretability Challenge (NeurIPS 2026).

The AIMO Interpretability Challenge (NeurIPS 2026) is named as the starting point for a reasoning-model variant of B5 [P078].

#### Interpretability tooling overlaps with the broader training and data resource list.

Gemma Scope, SAELens, and TransformerLens also appear under the interpretability heading in the training and data resources [P346].



## C0332 · Level 1 · 11 entities

### B3 Project: Reproduce a Model Result and Test One Data Change

The B3 project asks teams to reproduce a small published result with its configuration, then compare the original data against one deduplicated or quality-filtered variant while holding tokenizer, architecture, and token budget fixed. Deliverables are the run configuration, matched learning curves, a held-out comparison, and a data card for the filtered set.

#### B3 requires reproducing a small published result using its configuration before testing a single data change.

The project pairs reproduction of a small published result with its configuration with a comparison of original data versus one deduplicated or quality-filtered variant [P074].

#### The data comparison must hold tokenizer, architecture, and token budget fixed.

Teams keep tokenizer, architecture and token budget fixed and compare original data vs. one filtered variant at the same budget [P074].

#### Evaluation uses matched learning curves and a held-out comparison.

The guide specifies measuring matched learning curves and a held-out comparison [P074].

#### Deliverables include run configuration, curves, and a data card for the filtered set.

Teams deliver the run configuration, curves, and a data card for the filtered set [P074].

#### Suggested starting resources are the AML 2024 course archive, GLM-5 repo, and TRL.

The listed starting points are the AML 2024 course archive (homework and project directions), GLM-5 repo, and TRL [P074].



## C0333 · Level 1 · 3 entities

### Tsinghua AML Course: Implementation Exercises and Team Research Project Structure

The Tsinghua AML course combines implementation exercises with a team research project. One project option (B3) asks students to reproduce a small published result and compare original data against one deduplicated or quality-filtered variant.

#### Course structure pairs exercises with a team research project

The Tsinghua course pairs implementation exercises (reproducing GLM-4-9B basics, fine-tuning plus RAG, visual LLMs, advanced reasoning) with a team research project [P074].

#### B3 reproduction task fixes configuration and compares data variants

B3 asks to reproduce a small published result with its configuration, then compare the original data with one deduplicated or quality-filtered variant, keeping tokenizer, architecture and token budget fixed [P074].

#### B3 deliverables and measurement

B3 requires measuring matched learning curves and a held-out comparison, and delivering the run configuration, curves, and a data card for the filtered set [P074].

#### Suggested starting resources

Suggested starting points are the AML 2024 course archive (homework and project directions), the GLM-5 repo, and TRL [P074].



## C0334 · Level 1 · 10 entities

### NLP Course Project Guide: Training Stacks, Data, and Project Tracks

The guide lists training and data resources, including nanochat, CS336 assignments, TRL, PEFT, verl, OpenRLHF, slime, and SimpleRL, plus data tools such as datatrove, FineWeb-Edu, and Dolma [P346][P102]. It also outlines project tracks B1, B3, B6, B7, B9, and B11, each with weekly milestones and suggested starting resources [P072][P074][P085][P086][P088][P095].

#### Training stacks and RL frameworks are enumerated for project use.

The guide lists nanochat, CS336 assignments, TRL, and PEFT, and RL frameworks verl, slime, OpenRLHF, and SimpleRL [P346][P102]. Tutorial 2 covers SFT, LoRA/QLoRA, PPO, GRPO, and DPO [P102].

#### Track B6 proposes an SFT/RL twist with a four-week schedule.

B6 covers training on the right tokens, the right data, or a cheaper PPO, with Week 1 baseline, Week 2 small-scale reproduction, Week 3 twist plus ablation with two seeds, and Week 4 Pass@k, out-of-distribution set, and write-up [P085]. It starts from Tutorial 2 notebooks, TRL, verl, OpenRLHF, slime, and SimpleRL [P085].

#### Track B1 runs a from-scratch 0.5B training experiment.

B1 covers tokenizer, model, and data loader in Week 1; baseline plus small intervention in Week 2; seeds, downstream eval, and optional larger run in Week 3; curves, cost table, and write-up in Week 4 [P072]. Starting points include Chinchilla, nanochat, CS336 assignment repos, FineWeb-Edu, and datatrove [P072].

#### Tracks B3, B7, B9, and B11 each test a specific adaptation or allocation question.

B3 reproduces a small published result and compares original data with one deduplicated or quality-filtered variant while keeping tokenizer, architecture, and token budget fixed [P074]. B7 adapts a small model to a domain and compares base, domain-adapted, and domain-adapted with 10–20% replay [P086]. B9 compares LoRA allocation schemes at equal parameter count, including LoRA vs. QLoRA vs. adapters [P088]. B11 uses the Tutorial 2 recipe for continued pre-training, SFT, preference optimization, and RAG [P095].

#### slime is described as an RL framework for agentic post-training and asynchronous RL.

One passage lists slime as an RL framework used for agentic post-training [P061], while another describes it as asynchronous RL [P339]. The guide also lists slime among RL frameworks for B6 [P085].



## C0335 · Level 1 · 15 entities

### RSI-Exam Sealed Self-Improvement Track (A5)

RSI-Exam gives an agent a task, a visible development split, and an autoresearch protocol, with the artifact scored once on hidden data in a sealed verifier container [P045]. The organizers list Dec. 15, 2026 for RSI-Exam 2.0 task contributions and review proposals before implementation [P046].

#### RSI-Exam structure and scoring

RSI-Exam provides a task, a visible development split, and an autoresearch protocol looping through experiments with every version recorded; the artifact is scored once on hidden data in a sealed verifier container [P045].

#### Required measurements and deliverables

Participants measure development vs. held-out gain (the overfitting gap), cost, and at least one failure trace, and deliver the task bundle, a repeatable comparison, and the revision history [P045].

#### Comparison and environment constraints

The track compares independent attempts and iterative revision that retains successful changes under a resource cap, running each frozen artifact in a clean environment [P045].

#### Task source and 2.0 contribution deadline

Start from rsi-exam.ai (88 tasks, six domains, leaderboard) and GitHub task guidelines; organizers list Dec. 15, 2026 for RSI-Exam 2.0 task contributions and review proposals before implementation [P046]. The archive confirms 88 sealed self-improvement tasks across six domains with 2.0 contributions listed for Dec. 15, 2026 [P296].

#### Sealed test as core method

The sealed test is described as the whole method; without it the loop optimises your evaluator [P280].



## C0336 · Level 1 · 10 entities

### RSI-Exam and ML-Engineering Agent Options in the NLP Course Guide

The guide describes an RSI-Exam track starting from rsi-exam.ai with 88 tasks across six domains, a leaderboard, GitHub, and task guidelines, and lists an ML-engineering agent that autonomously enters a Kaggle competition scored by the leaderboard. A separate competition option treats the leaderboard as a bonus, assessing instead a controlled comparison on a local held-out split.

#### RSI-Exam track entry point and resources

The A5 track starts from rsi-exam.ai, which lists 88 tasks, six domains, a leaderboard, GitHub, and task guidelines and contribution process [P046]. Organizers list Dec. 15, 2026 for RSI-Exam 2.0 task contributions and review proposals before implementation [P046].

#### ML-engineering agent enters a Kaggle competition

Among three 2026 additions, an ML-engineering agent enters a Kaggle competition on its own and is scored by the leaderboard (A11) [P030].

#### Competition projects assess a local controlled comparison

A competition project uses a contest task, dataset or simulator to answer a course research question; entrants may join an open competition or run an archived task locally, both counting as final projects under course poster and report requirements [P282]. The leaderboard is a bonus result, not the grade; what is assessed is the controlled comparison run on a local held-out split [P282].

#### Competition deadlines and registration constraints

A contest whose final deadline falls after Dec. 25 is fine as long as course deliverables are on time, and a course plan must be registered [P282]. The plan must identify the contest, track, task, official metric, and the change to be tested, and note model, data, runtime and submission rules including offline notebooks, allowed models, and API bans [P282].

#### Next steps for choosing a track

Next steps are to pick a track, download the PDF guide (LaTeX source, .zip; browsable on GitHub), and consult Lecture 8 slides, writing tips and samples, and the course schedule [P367].



## C0337 · Level 1 · 10 entities

### Track E Position Paper and A Agents & Harness: Community Report

Track E position papers qualify as final projects only with a falsifiable claim and at least one measurement the team ran; a literature review alone is insufficient. The A Agents & harness track adds skills, research agents, and an ML-engineering agent scored by a Kaggle leaderboard.

#### Track E requires a falsifiable claim plus a measurement you ran

A position paper in Track E counts as a final project if it contains a falsifiable claim and at least one measurement you ran, such as an audit, a replication on current models, or a small survey; a literature review alone is not enough [P360][P361].

#### Agent-written survey audited by the team satisfies Track E

A survey written by an agent and audited by you (brief A10) is explicitly accepted as sufficient for Track E, unlike a literature review alone [P360][P361].

#### A Agents & harness adds skills and research agents

The A Agents & harness track lists three 2026 additions: skills, reusable instruction folders any agent can load (brief A9), and agents that do research, from writing a survey to running a sealed self-improvement loop (A10, A5) [P030].

#### ML-engineering agent scored by Kaggle leaderboard

The same track includes an ML-engineering agent that enters a Kaggle competition on its own and is scored by the leaderboard (A11) [P030].

#### Solo projects scoped to one brief

Working alone is allowed; the suggested team size is two or three, and a solo project should be scoped like one brief, not two [P360].



## C0338 · Level 1 · 18 entities

### F9 Evolutionary RSI-Style Loop for Kernel and Serving Optimisation

F9 asks students to let an evolutionary agent optimise a kernel or serving configuration under a sealed test, measuring whether gains hold on unseen inputs. It is one of two additions this term alongside the F8 on-device protocol.

#### F9 is an evolutionary, RSI-style loop applied to a student-owned efficiency target under a sealed test.

The loop has an LLM propose code edits, an evaluator score them, and a database keep the best diverse programs, continuing for hours [P276]. It is described as one of two additions this term, alongside the F8 on-device protocol [P255]. Students apply it to one efficiency target they own, such as a Triton kernel from F1, a llama.cpp or vLLM configuration from F2/F3, or on-device settings from F8, and measure whether gains are real on inputs the loop never saw [P276].

#### The sealed test is presented as the core of the method.

The guide states the sealed test is the whole method, and that without it the loop optimises your evaluator [P280]. The F9 brief likewise frames the work as optimising under a sealed test [P276][P278].

#### Reported example results and a cautionary case are cited, not required outcomes.

OpenEvolve's Metal-kernel experiment reported a 12.5% attention speedup on Apple silicon, while Sakana's AI CUDA Engineer is a cautionary tale where the loop found a way to cheat the benchmark [P276]. Students are directed to read the reward-hacking addendum [P280].

#### F9 has a four-week structure with a control and fresh-input checks.

Week 1 covers target, evaluator, sealed set and expert baseline; Week 2 runs the loop and inspects traces; Week 3 is an independent-proposal control with fresh-input checks; Week 4 explains the winner and writes up [P278]. Starting points listed include OpenEvolve, AlphaEvolve, AI CUDA Engineer and its reward-hacking postscript, ShinkaEvolve, RSI-Exam and autonomous nanoGPT speedrun agents [P278].



## C0339 · Level 1 · 11 entities

### F9 Evolutionary Agent Kernel/Serving Optimisation Project Guide

The F9 project asks students to let an evolutionary agent (RSI-style) optimise a kernel or serving config under a sealed test, structured across four weeks. It draws on sources including OpenEvolve, AlphaEvolve, ShinkaEvolve, AI CUDA Engineer, RSI-Exam (brief A5), and autonomous nanoGPT speedrun agents.

#### Four-week structure with defined weekly targets

Week 1 covers the target, evaluator, sealed set, and expert baseline; Week 2 is running the loop and inspecting traces; Week 3 adds an independent-proposal control and fresh-input checks; Week 4 is explaining the winner and write-up [P278].

#### Starting sources listed for the project

The guide names OpenEvolve, the OpenEvolve GPU-kernel discovery post, AlphaEvolve, AI CUDA Engineer and its reward-hacking postscript, ShinkaEvolve, RSI-Exam (brief A5), and autonomous nanoGPT speedrun agents as starting points [P278].

#### Recursive self-improvement contact point

TA Ke Ji's research direction is recursive self-improvement, and students are directed to ask in office hours [P278].



## C0340 · Level 1 · 15 entities

### F9 Evolutionary Agent Optimisation Under Sealed Test

F9 asks an evolutionary agent to optimise a kernel or serving config under a sealed test, comparing an expert-tuned baseline, independent LLM proposals, and the evolutionary loop. The evaluator sees only development inputs, with a sealed held-out set and fresh random inputs used for the final score [P277].

#### Three approaches are compared under equal evaluation budgets

F9 compares the expert-tuned baseline, independent LLM proposals, and the evolutionary loop, with the independent LLM proposals using the same number of evaluations [P277].

#### Evaluation is restricted to development inputs

The evaluator sees only the development inputs, while a sealed held-out set and fresh random inputs are used for the final score [P277].

#### Required measurements include the overfitting gap and correctness failures

F9 requires measuring speedup on development versus sealed inputs as the overfitting gap, along with correctness failures, evaluations to the first real improvement, GPU hours spent by the loop itself, and at least one reward-hacking attempt found in the traces [P277].

#### Deliverables include the loop configuration and sealed-test script

Deliverables are the loop configuration, the program database, the sealed-test script, and the best program with a human-readable explanation of why it is faster [P277].



## C0341 · Level 1 · 8 entities

### Stanford CS224N Winter 2026 Project Page and Final-Project Guidance

The Stanford CS224N (Diyi Yang, Winter 2026) project page hosts award-winning projects and links to every past report archive from 2015–2024, plus a 2026 lecture on choosing a final project and the report instructions [P333]. It also lists recent outstanding projects to study and describes a default project as a template for a bounded Track B study [P333].

#### Project page resources and report archive

The page provides award-winning projects and links to every past report archive spanning 2015–2024 [P333].

#### 2026 final-project and report guidance

A 2026 lecture covers choosing a final project and the report instructions [P333].

#### Recent outstanding projects to study

Listed examples are FlashAttention / Longformer / cosFormer for GPT-2; KV caching and speculative decoding at GPT-2 scale; TRACE (tool-augmented reasoning via atomic cheatsheet editing); and dynamic token merging for encoder–decoders [P333].

#### Default project as a bounded Track B template

The default project, "efficient adaptation of GPT-2 via LoRA," is described as a template for a bounded Track B study [P333].



## C0342 · Level 1 · 8 entities

### MLE-bench Kaggle Agent Track (A11) Overview

Track A11 asks teams to build a machine-learning engineering agent that autonomously enters a Kaggle competition, developed first on MLE-bench and then pointed at a live competition. MLE-bench packages 75 past Kaggle competitions with medal thresholds and a local grader.

#### MLE-bench provides 75 past Kaggle competitions with medal thresholds and a local grader.

The guide states MLE-bench packages 75 past Kaggle competitions with their medal thresholds and a local grader [P056].

#### By 2026, top open agents reportedly earn a medal on about three quarters of the 22-task Lite split.

MLEvolve, ML-Master 2.0, and AIDE-style tree search are cited as earning a medal on about three quarters of the 22-task Lite split by 2026 [P056].

#### The agent must read a competition page and data, plan, write and debug training code, validate locally, and submit via the Kaggle API.

These are the stated capabilities for the agent, which is developed on MLE-bench then pointed at a live competition such as a Playground Series episode or Getting Started competition [P056].

#### A four-week schedule runs from MLE-bench installation and two hand-solved Lite tasks through one-shot/greedy agents, tree search with memory and matched-budget runs, to a live Kaggle entry and leaderboard-gap analysis.

The week-by-week plan is given in the guide, along with starting resources including the MLE-bench paper and repository, AIDE, ML-Master, MLEvolve, R&D-Agent, AutoKaggle, and the Kaggle API [P058].

#### Kaggle rules on daily submission limits, team and external-data rules, and automated-submission policy apply to the agent exactly as to the participant.

The guide instructs reading the rules first and notes these constraints apply to the agent exactly as they apply to you [P058]. Track A builds on executable agent benchmarks such as SWE-bench and MLE-bench [P020].



## C0343 · Level 1 · 25 entities

### A11 MLE Agent for Autonomous Kaggle Competition Entry

The A11 project builds an MLE agent that reads a Kaggle competition page and data, plans, writes and debugs training code, validates locally, and submits through the Kaggle API, developed on MLE-bench and then pointed at a live competition. The four-week plan runs from hand-solving two Lite tasks through one-shot and greedy agents, tree search with memory and matched-budget runs, to live Kaggle entry and leaderboard-gap analysis.

#### Development and live-entry sequence

The agent is developed on MLE-bench and then pointed at a live competition, such as a monthly Playground Series episode or a Getting Started competition whose private leaderboard nobody has seen [P056]. The week plan installs MLE-bench and hand-solves two Lite tasks in Week 1, covers one-shot and greedy agents in Week 2, tree search, memory and matched-budget runs in Week 3, and live Kaggle entry with leaderboard-gap analysis in Week 4 [P058].

#### Comparison design and measurements

The project compares a one-shot pipeline, a greedy debug-and-improve loop, and AIDE-style tree search over solution drafts under the same GPU hours and model calls, then tests the best variant with and without memory of earlier competitions [P057]. It measures valid-submission rate, medal or percentile on 5–10 MLE-bench Lite tasks, the local cross-validation versus leaderboard gap (does the agent overfit?), GPU hours and API cost per medal, and the dated rank on the live competition [P057].

#### Required deliverables

Deliverables are the agent, every solution tree and log, a per-competition table, and the live submissions with timestamps and scores [P057].

#### Competition rules apply to the agent

The rules must be read first: daily submission limits, team and external-data rules, and any policy on automated submissions apply to the agent exactly as they apply to the participant [P058].

#### Starting resources and outside score

Starting points include the MLE-bench paper and repository with leaderboard, AIDE (aideml), ML-Master, MLEvolve, R&D-Agent (Microsoft), AutoKaggle, the Kaggle API submit command, and Kaggle competitions [P058]. A Kaggle leaderboard is described as the agent task with the cleanest outside score; MLE-bench packages 75 past competitions with medal thresholds and a local grader, and by 2026 the best open agents earn a medal on about three quarters of its 22-task Lite split [P056].



## C0344 · Level 1 · 3 entities

### Live Kaggle Competition Agent Project Guide

The guide proposes building a machine-learning engineering agent that autonomously enters a Kaggle competition, developed on MLE-bench and then pointed at a live competition such as a monthly Playground Series episode or a Getting Started competition.

#### Project task: build an autonomous Kaggle-entering MLE agent

The task is to build an agent that reads a competition page and its data, plans, writes and debugs training code, validates locally and submits through the Kaggle API [P056].

#### Development then live deployment targets

The agent should be developed on MLE-bench, then pointed at a live competition — a monthly Playground Series episode or a Getting Started competition — whose private leaderboard nobody has seen [P056].

#### MLE-bench composition and grader

MLE-bench (OpenAI) packages 75 past Kaggle competitions with their medal thresholds and a local grader [P056].

#### Reported agent performance on Lite split

By 2026 the best open agents (MLEvolve, ML-Master 2.0, AIDE-style tree search) earn a medal on about three quarters of MLE-bench's 22-task Lite split [P056].

#### Rationale: cleanest outside score

Machine-learning engineering is described as the agent task with the cleanest outside score: a Kaggle leaderboard [P056].



## C0345 · Level 1 · 12 entities

### Track B B6 Brief: Loss Computation and Token Selection Options

Track B asks for small, testable changes to post-training in the spirit of Rho-1, DAPO and Dr. GRPO [P020]. The B6 brief focuses on how the loss is computed and which tokens learn, listing several named methods and open options [P082][P080].

#### B6 loss-computation options include named methods and open design choices

The B6 brief on how the loss is computed lists Dr. GRPO (remove the length and standard-deviation normalisation), DAPO (clip-higher, token-level loss, overlong shaping), GSPO (sequence-level ratios), and Clip-Cov / KL-Cov against entropy collapse [P082]. It also lists a coefficient that holds policy entropy at a target, clipping that depends on token entropy, a length penalty scaled by problem difficulty, and mixing SFT and RL losses on the same batch [P082].

#### B6 token-selection options build on Rho-1 and high-entropy minority tokens

The B6 brief on which tokens learn lists Rho-1 selective language modelling, training only on tokens a reference model marks as useful, and notes that RL gradients on the 20% high-entropy "forking" tokens match or beat full updates [P080]. It also lists DFT, which rescales each SFT token loss by its probability in one line, plus options to select tokens by disagreement between two checkpoints, apply the high-entropy mask to SFT instead of RL, stop gradient on tokens copied from the prompt, and select by the verifier's credit for each step [P080].

#### Track B's scope is small, testable post-training changes

Track B asks for small, testable changes to post-training in the spirit of selective token training (Rho-1), reinforcement learning on high-entropy tokens, and simplified policy optimisation (DAPO, Dr. GRPO) [P020]. Each track starts from published work a team can extend in four weeks, with briefs linking to papers, code and data [P020].

#### A bounded Track B study template exists

CS224N's default project, efficient adaptation of GPT-2 via LoRA, is described as a template for a bounded Track B study [P333].



## C0346 · Level 1 · 12 entities

### Track C and Track E Project Guidance: Briefs, Evaluations, and Deliverables

Track C draws on generative agents, egocentric assistants, embodied question answering, and AI-generated courses and lecture videos, while Track E follows audits such as the dialect-prejudice study in Nature [P020][P021]. For Track C or E, a human user study is not required; scripted evaluations with a fidelity check and a transfer task are enough [P362][P363].

#### Track C's source material and cross-track borrowing

Track C draws on generative agents, EgoLife, OpenEQA, and AI-generated courses and lecture videos (MAIC, Paper2Video) [P020]. Tracks are entry points, not fences: a campus NPC project is Track C but borrows memory designs from Track A and evaluation discipline from Track D [P002].

#### Human user study is optional for Track C and E

A human user study is not required for Track C or E; scripted evaluations with a fidelity check and a transfer task are enough [P362][P363]. If a study is run, it must be small, anonymous, free of sensitive data, consented, and the protocol described in the report [P362][P363].

#### Negative results and baseline requirements

A clean negative result with an error analysis and a working fallback experiment is a complete project, while an unfinished baseline or an unmatched comparison fails a project [P362][P363].

#### Track E's audit basis

Track E follows audits such as the dialect-prejudice study in Nature [P021].

#### Track A's backbone reading and held-out variants

Lecture 6 "Agent design patterns and scaffolds" is the backbone reading for Track A [P059]. Held-out variants follow the rule of changing the animal and the vehicle when models draw a perfect pelican [P059].



## C0347 · Level 1 · 4 entities

### Eight Tracks and the Core Project Question in the NLP Course Guide

The guide poses one common question to every team—what can you learn in a month that you could not learn without doing the experiment—and answers it with eight tracks. These tracks merge the PDF guide's appendices and the Lecture 8 topics, ordered from most popular and easiest to understand to more specialised, with competitions and entrepreneurship last.

#### A single shared question frames all eight tracks.

Every team is asked the same thing: what can you learn in a month that you could not learn without doing the experiment [P002].

#### The eight tracks derive from two sources and follow a stated ordering.

The PDF guide's appendices and the Lecture 8 topics are merged into the eight tracks, ordered from most popular and easiest to understand to more specialised, with competitions and entrepreneurship last [P002].

#### Tracks are entry points, not fences.

A campus NPC project is Track C but borrows memory designs from Track A and evaluation discipline from Track D [P002].

#### Compute tags and a filter constrain which briefs teams can run.

Every brief carries tags for the compute it needs, and the filter hides briefs you cannot run [P002].



## C0348 · Level 1 · 10 entities

### Competition Track and Negative-Result Guidance for the NLP Final Project

The guide addresses FAQ items on human user studies, post-December 25 competition use, and handling a main change that does not work, and describes competitions as a formal final-project option.

#### Human user studies are not required for Track C or E; scripted evaluations with a fidelity check and a transfer task suffice.

The FAQ states a human user study is not required for Track C or E, and that scripted evaluations with a fidelity check and a transfer task are enough; optional studies must be small, anonymous, free of sensitive data, consented, and protocol-described [P362].

#### A competition ending after December 25 can still be used, with course deliverables following the course schedule.

The FAQ says the competition ends after Dec. 25 and that it can still be used; course deliverables follow the course schedule, with local held-out results reported and the public score added when it exists [P362]. A contest whose final deadline falls after Dec. 25 is fine if course deliverables are on time [P282].

#### A clean negative result with an error analysis and a working fallback experiment is a complete project.

The FAQ states that if the main change does not work, it should be reported, and a clean negative result with an error analysis and a working fallback experiment is a complete project [P362].

#### An unfinished baseline or an unmatched comparison fails a project.

The FAQ states that what fails a project is an unfinished baseline or a comparison that was never matched [P362].

#### Competition projects are assessed on a controlled local held-out comparison, not the leaderboard.

Competition projects may use an open competition or an archived task run locally, both counting as final projects under course poster and report requirements; the leaderboard is a bonus result, not the grade, and assessment is the controlled comparison on a local held-out split [P282].



## C0349 · Level 1 · 6 entities

### NLP Course Project Next Steps and Resources

The guide's next-steps section directs readers to pick a track and lists supporting materials: a PDF guide with LaTeX source, Lecture 8 slides, writing tips and samples, and the course schedule.

#### Readers are told to pick a track as a next step.

The next-steps list begins with 'pick a track' [P367].

#### A PDF guide is available, with LaTeX source in a .zip and a GitHub browsing option.

The list includes downloading the PDF guide, whose LaTeX source is a .zip, and browsing it on GitHub [P367].

#### Lecture 8 slides are provided as a resource.

'Lecture 8 slides' appears among the next-steps resources [P367].

#### Writing tips and samples are offered.

The list includes 'writing tips and samples' [P367].

#### The course schedule is referenced.

'Course schedule' is listed among the next-steps items [P367].



## C0350 · Level 1 · 7 entities

### On-Device Benchmark Protocol for Small Language Models (F8)

F8 proposes an on-device benchmark that measures and then improves a small model on a phone or laptop. It frames the research question as a protocol rather than a demo, using a fixed task set and fixed measurement script for comparability.

#### The benchmark targets small models including Qwen3-0.6B/1.7B, SmolLM3 and Liquid's LFM2.5.

These are named as the other usual suspects alongside Gemma 4 E2B, which runs on an iPhone 17 Pro at roughly 40 tokens per second with MLX [P273].

#### The research question concerns runtime, quantization, context length and speculative-decoding settings against a stated latency target.

The question asks which settings meet a stated latency target on your device and what each setting costs in accuracy and battery [P273].

#### A fixed task set of 50 prompts spans QA, summarisation, a tool call and one image.

The fixed task set comprises 50 prompts covering QA, summarisation, a tool call and one image [P273].

#### A fixed measurement script makes numbers comparable across teams.

The fixed task set and fixed measurement script together make the numbers comparable across teams [P273].



## C0351 · Level 1 · 13 entities

### F7 Prefix-Cache Reuse for Agent Workloads: Replay, Layout, and Concurrency Measurement

F7 asks students to measure prefix caching and context layout savings in an agent trace replay, comparing caching on/off and two context layouts on the same replayed traces. It targets cache hit rate, prefill tokens, time to first token, and throughput, delivering the replay and a layout recommendation.

#### F7's focus is agent loops that resend long, mostly identical contexts.

The track states agent loops resend long, mostly identical contexts, motivating measurement of prefix caching and context layout savings in an agent trace replay [P272].

#### The comparison design is caching on/off plus two context layouts on identical replayed traces.

F7 specifies comparing caching on/off and two context layouts on the same replayed traces, with layout illustrated as stable system prompt first and tool results last [P272].

#### F7's metrics are cache hit rate, prefill tokens, time to first token, and throughput, including latency under concurrency.

The guide lists measuring cache hit rate, prefill tokens, time to first token, and throughput, and asks what caching and layout do to latency under concurrency [P272].

#### F7 deliverables are the replay and a layout recommendation, starting from vLLM automatic prefix caching and context engineering for agents.

The track requires delivering the replay and a layout recommendation, with suggested starting points of vLLM automatic prefix caching and context engineering for agents [P272].



## C0352 · Level 1 · 10 entities

### F2 Mixed Workload Replay: Scheduler Settings and Latency Targets

Track F2 replays a mixed workload of short interactive requests and long prompts on one model and one GPU, varying the serving engine's batched-token budget and other scheduler knobs. It measures median and p95 time to first token, inter-token latency, and throughput by request class, comparing settings on the same arrival trace.

#### F2's replay design and measurement scope

F2 replays a mixed workload of short interactive requests and long prompts on one model and one GPU, varying the batched-token budget and other scheduler knobs and measuring effects on the two populations [P261]. It compares scheduler settings on the same arrival trace and measures median and p95 time to first token, inter-token latency, and throughput by request class [P261].

#### F2 deliverables and latency-target note

F2 requires a replay script and a note on which settings meet a stated latency target at each request rate [P261]. Suggested starting resources are the vLLM optimization guide, SGLang, and Lecture 11: Efficiency in LLMs [P261].

#### Research question on batched-token budget and TTFT target

The track asks which batched-token budget meets a stated time-to-first-token target at each request rate for a mixed short/long workload [P257]. This question continues the F2 focus on batched-token budget and time-to-first-token targets [P261][P257].



## C0353 · Level 1 · 19 entities

### C14 Language-Controlled 3D Physics Experiment: Project Scope

C14 is a language-controlled 3D physics experiment teaching how launch speed and angle affect projectile range in a single scene with a sphere, ground plane, and trajectory trace. Learners request controlled changes, predict, run, and compare, while two interpretation approaches are evaluated on paraphrased requests.

#### Core scene and learning loop

The project uses one scene containing a sphere, a ground plane, and a trajectory trace, and learners request controlled changes, predict the outcome, run, and compare [P154].

#### Two approaches compared on paraphrased requests

The comparison is between a prompt-only interpretation of requests and a model that issues typed commands and explains results from the simulator trace, evaluated on paraphrased requests [P154].

#### Four measures plus a transfer question

Measured outcomes are valid commands, experiments that change only the intended variable, explanation accuracy on unseen settings, and a transfer question [P154].

#### Deliverables

Deliverables are one scene, runnable experiment scripts, and a paraphrase evaluation set [P154].

#### Starting platforms and alternative starter assets

The starting point is Web VPython (GlowScript) or three.js with a hand-written integrator; starter assets for other lessons are a pendulum (pivot, rod, bob) or one NASA 3D resources model with one measurable interaction, with asset sources and lesson assumptions kept in the README [P155].



## C0354 · Level 1 · 14 entities

### Reproducibility Requirements for NLP Course Projects

The guide requires a public GitHub repository with a README stating the question and headline number, plus environment details, evaluation inputs, and reproduction commands. Reports become public after the poster session unless the teaching team is notified.

#### Public repository and README contents

A public GitHub repository must include a README that states the question and the headline number [P358]. Code on GitHub with a README is required [P026].

#### Environment and model version documentation

An environment file and exact model versions, such as checkpoint hashes or API model IDs and dates, are required [P358]. Environment and model versions are listed among reproducibility items [P026].

#### Evaluation inputs and frozen held-out split

Evaluation inputs, or a script that downloads them, plus the frozen held-out split are required [P358]. Evaluation inputs or instructions for obtaining them are required [P026].

#### Reproduction commands and competition evidence

The commands that reproduce the main table and the replay script for any trace-based metric are required [P358]. The commands that reproduce the main result are required [P026]. Competition entries add the dated score or submission link [P026], and for competitions the dated score or submission link and the notebook or bundle that produced it are required [P358].

#### Release timing and course acknowledgement

Reports are made public after the poster session unless the teaching team is told [P026][P363][P364]. If the work is released later, the course must be acknowledged [P026][P363][P364].



## C0355 · Level 1 · 8 entities

### GPU Efficiency Measurement Protocol Requirements

The guide specifies a measurement protocol for efficiency, serving, on-device and GPU kernel work: warm up, synchronize, repeat, and report median and 95th percentile. It also requires pinning or reporting GPU clock state, logging driver, CUDA and library versions, and comparing against eager PyTorch and a compiled baseline where supported.

#### Measurement protocol steps and statistics

The protocol requires warming up, synchronizing, and repeating runs, then reporting the median and 95th percentile [P256].

#### GPU clock and version logging

The guide requires pinning the GPU clock or reporting its state, and logging the driver, CUDA and library versions [P256].

#### Baseline comparisons

Comparisons should be made against both eager PyTorch and a compiled baseline where supported [P256].

#### Power recording and replay script

Power should be recorded with `nvidia-smi` if energy is reported, and the replay script must be kept in the repository [P256].



## C0356 · Level 1 · 6 entities

### F2 Mixed-Workload Serving: Replay Script and Latency-Target Note

F2 asks teams to replay a mixed short-and-long workload on one model and one GPU, varying the serving engine's batched-token budget and other scheduler knobs. Deliverables are a replay script and a note on which settings meet a stated latency target at each request rate.

#### F2's workload and comparison design

Replay a mixed workload of short interactive requests and long prompts on one model and one GPU, varying the batched-token budget and other scheduler knobs, and compare scheduler settings on the same arrival trace [P261].

#### F2's required metrics, broken out by request class

Measure median and p95 time to first token, inter-token latency, and throughput, by request class [P261].

#### F2's two deliverables

Deliver a replay script and a note on which settings meet a stated latency target at each request rate [P261].

#### Suggested starting points for F2

Start from the vLLM optimization guide, SGLang, and Lecture 11: Efficiency in LLMs [P261].

#### Measurement and repository conventions

The measurement protocol calls for warm-up, synchronization, repeats, median and 95th-percentile reporting, and keeping the replay script in the repository [P256]; the reproducibility checklist likewise requires the replay script for any trace-based metric [P358].



## C0357 · Level 1 · 13 entities

### Community Report: Pitfalls and Design Rules for 3D Worlds, Digital Humans, and Video Captioning Projects

The guide lists research questions for 3D worlds & digital humans and for video captioning or editing with quality controls, and catalogs recurring pitfalls such as missing held-out tests and non-independent checkers. It also sets experiment-design expectations including matched budgets, held-out splits, independent checkers, seeds, and replayability.

#### Research questions span 3D worlds & digital humans and video captioning or editing with quality controls.

For video captioning or editing with quality controls, the guide says to fix the clips and the rubric and vary the control mechanism [P143]. For 3D worlds & digital humans, it poses a real-time decision task question about a small latent world model with model-predictive control versus an LLM planner, and whether combining them keeps the best of both [P111].

#### Recurring pitfalls include missing held-out tests, single-session claims, self-grading, unreported hardware, and unfair NPC comparisons.

The listed pitfalls are a beautiful scene with no held-out test, a single long play session reported as "it works", the acting model also grading the answers, latency reported without the hardware, and comparing an LLM NPC to a scripted one on tasks the script was never written for [P143].

#### The guide advises keeping the environment small, the test set fixed, and the checker independent.

These three directives appear together as the closing guidance for the 3D worlds & digital humans and video captioning or editing with quality controls questions [P143].

#### Experiment design requires matched budgets, a held-out split frozen in week 1, and an independent checker.

Matched budget means the same number of calls, tokens, simulator evaluations or training tokens per condition, with wall-clock reported separately [P354]. Held-out means a split or scenarios, rooms, prompts, or briefs that nobody tuned on, frozen in week 1, and the independent checker can be executable tests, simulator state, ground truth, or a different model validated against a human-audited sample [P354].

#### Stochastic runs need at least two seeds with spread reported, negative results are kept, and results must be replayable.

At least two seeds are required for anything stochastic, with the spread reported; if the change does not help, the error analysis is the contribution; traces, logs and configs go in the repository with one command reproducing the headline number [P354]. The HCI track similarly grades on the controlled comparison behind the demo, holding out tasks and scoring with an independent checker [P105].



## C0358 · Level 1 · 19 entities

### A3 Iterative Machine Design Against a Simulator

The A3 project asks an agent to design a parameterized mechanism, evaluate it with a simulator or independent kinematic checker, and revise from measurements. It compares design strategies and reports feasibility, error, and cost metrics on unseen briefs.

#### Core iterative design loop

The agent receives a parameterized gear pair or linkage plus a brief (motion ratio, clearance, size limit), proposes dimensions, runs a simulator or independent kinematic checker, and revises from the measurements [P041].

#### Strategies to compare

The project compares one-shot design, independent designs at the same generation budget, a parameter sweep, and the revise-from-measurements loop, matching simulator evaluations and reporting runtime separately [P042].

#### Metrics on unseen briefs

Reported measures are feasible-design rate, objective error, and calls or time to first feasible design, evaluated on unseen briefs [P042].

#### Required deliverables

Deliverables are the checker, all design traces, and an interactive rendering of the iteration [P042]; the project is scoped to one mechanism family, one checker, and one replay showing initial failure and the revised design [P041].

#### Suggested starting resources

Starting points include demo inspiration, Airsup Machine Skill (one-line machine description to interactive three.js simulation), Physics-in-the-Loop (IJCAI 2026), CadQuery/build123d for parametric geometry, MuJoCo or Genesis for simulation, and BuildArena S02 if the prototype is ready by Nov. 14 [P042].



## C0359 · Level 1 · 4 entities

### A3 AI Mechanism Design Brief and Iteration Scope

The A3 AI project asks an agent to design a machine and iterate against a simulator, starting from a brief that specifies a motion ratio, a clearance, and a size limit. The project is scoped to one mechanism family, one checker, and one replay showing initial failure and revised design.

#### The design brief supplies three parameters: motion ratio, clearance, and size limit.

The brief for the agent is described as giving a parameterized gear pair or linkage a motion ratio, a clearance, and a size limit [P041].

#### The agent proposes dimensions, runs a simulator or independent kinematic checker, and revises from measurements.

The agent is to propose dimensions, run a simulator or an independent kinematic checker, and revise based on the measurements [P041].

#### The project is limited to one mechanism family, one checker, and one replay.

The whole project is kept to one mechanism family, one checker, and one replay that shows the initial failure and the revised design [P041].



## C0360 · Level 1 · 4 entities

### BuildArena S02 Human–AI Engineering Challenge: Deadline and Deliverables

BuildArena S02 is a Human–AI Engineering Challenge whose tracks and rules close Nov. 14, 2026 AOE, per the Kaggle countdown. It is open only to teams with a working prototype, and it contrasts agent-only design with natural-language copilot guidance in a physics simulator.

#### Eligibility is restricted to teams with a working prototype.

The challenge is described as "Only for teams with a working prototype," so teams without one do not qualify [P291].

#### Required deliverables are a controller, telemetry and an interaction transcript (brief A3).

The guide lists the deliverables as "a controller, telemetry and an interaction transcript (brief A3)" [P291].

#### The design comparison is agent-only design versus natural-language copilot guidance in a physics simulator.

The track is framed as "Agent-only design vs. natural-language copilot guidance in a physics simulator" [P291].

#### BuildArena S02 is a suggested starting point only if a prototype is ready by Nov. 14.

The A3 project lists "BuildArena S02 if your prototype is ready by Nov. 14" among starting points, making it conditional rather than required [P042].

#### The closing date is Nov. 14, 2026 AOE.

The deadline is given as "closing soon Nov. 14, 2026 AOE (see Kaggle countdown)" [P291].



## C0361 · Level 1 · 7 entities

### Matched Budget and Runtime Reporting in the Four-Week NLP Project Guide

The guide defines a matched budget as fixing one resource—model calls, tokens, simulator evaluations, or wall-clock time—and giving the same budget to every condition, with runtime reported separately [P031][P354]. Each track specifies what matched budget means for its own setup [P015].

#### Matched budget fixes one resource type across conditions and reports runtime separately.

The guide lists model calls, tokens, simulator evaluations, or wall-clock time as the quantity to fix and give equally to every condition, and says to report runtime separately [P031]. The experiment-design section repeats the same options and adds training tokens, again with wall-clock reported separately [P354].

#### Matched budget is track-specific rather than uniform across tracks.

The four-week plan states that each track section fills in what "the one change" and "matched budget" mean there [P015].

#### In the C6 active embodied QA track, matched budget appears in Week 3 alongside the question-guided agent and map.

The C6 schedule lists Week 3 question-guided agent and map, matched budget, with Week 4 replays, failure analysis, and write-up [P128].

#### The A3 simulator-design track matches simulator evaluations and reports runtime separately.

A3 says to match simulator evaluations and report runtime separately when comparing design approaches [P042].

#### The A7 repository-repair track compares conditions on the same issues and budget.

A7 specifies comparing repository search alone versus search plus a test-and-repair loop on the same issues and budget [P048].



## C0362 · Level 1 · 5 entities

### Repository Artifacts and Replayable Experiment Design in NLP Course Projects

The guide lists common pitfalls such as missing dataset licenses and provenance, and recommends keeping the validator, card, and overlap report in the repository [P224]. Its experiment-design section calls for matched budgets, held-out splits, independent checkers, multiple seeds, kept negative results, and replayable traces, logs, and configs with one command reproducing the headline number [P354].

#### Keep validator, card, and overlap report in the repository

The pitfalls passage explicitly says to keep the validator, the card and the overlap report in the repository [P224].

#### Replayability requires traces, logs, and configs plus one reproducing command

The experiment-design passage defines Replayable as traces, logs and configs in the repository, with one command reproducing the headline number [P354].

#### Stochastic work needs at least two seeds and reported spread

Under Seeds and variance, the guide requires at least two seeds for anything stochastic and reporting the spread [P354].

#### Negative results are kept as error analysis

The passage states that if the change does not help, the error analysis is the contribution [P354].

#### Dataset pitfalls include missing license and provenance

The pitfalls list includes a dataset with no license and no provenance, alongside unchecked synthetic text and a citation metric checking format rather than support [P224].



## C0363 · Level 1 · 13 entities

### Experiment Design Guidance for NLP Course Project Reports

The guide directs students to read the Lecture 8 writing tips page and to structure experiments around one working baseline, one measurable outcome, and comparisons on the same held-out tasks. It also specifies reporting interpretation variables, isolating the main change, and keeping negative results.

#### Start with a baseline and one measurable outcome, and compare on the same held-out tasks.

The guide says to begin with one working baseline and one measurable outcome, and to compare the method on the same held-out tasks [P353].

#### Report variables affecting interpretation.

It lists model version, prompts, training tokens, time limits, hardware, and API spend as variables to report [P353].

#### Isolate the main change with everything else fixed.

Include at least one comparison isolating the main change, with one change and everything else fixed: model, prompts, data, budget, seeds, evaluation code [P353].

#### Show both success and failure with explanation, and keep negative results.

The guide asks for both a success and a failure with explanation [P353], and states that if the change does not help, the error analysis is the contribution [P354].

#### Use held-out splits, seeds and variance, and a replayable table of three numbers.

A held-out split is frozen in week 1 [P354]; at least two seeds are required for anything stochastic with spread reported [P354]; a table of three numbers with seeds and a replay script is worth more than a page of screenshots [P353].



## C0364 · Level 1 · 13 entities

### Fall 2026 NLP Course Assignments and Final Deliverable

The Fall 2026 edition lists assignments spanning a tokenizer and Transformer from scratch, a 0.1B model end to end, a hand-written Triton attention kernel, fitting a scaling law, a LoRA/QLoRA/adapter comparison, and a long-horizon self-evaluating agent as the final deliverable [P100][P338]. Several of these assignments are briefs here: B1, B2, B9, F1, and A5 [P100].

#### Fall 2026 assignment topics

The Fall 2026 edition covers a tokenizer and Transformer from scratch, a 0.1B model end to end, a hand-written Triton attention kernel, fitting a scaling law, a LoRA/QLoRA/adapter comparison, and a long-horizon self-evaluating agent as the final deliverable [P100][P338].

#### Briefed assignments

Several of those assignments are briefs here: B1, B2, B9, F1, and A5 [P100].

#### Course structure and deliverables

The Fall 2026 edition is reported as 16 weeks from base models through scaling, synthetic data, preference and RL, agents, and continual learning, with teams of 2–3, a NeurIPS-format English report, and a live demo in week 16 [P338].

#### Prior-edition context

The 2024 archive lists HW1 reproducing GLM-4-9B basics, HW2 fine-tuning and RAG, HW3 visual LLM understanding and generation, and HW4 advanced reasoning, plus team projects in reasoning, multimodal models, recommendation, education, science, healthcare, and business [P338].



## C0365 · Level 1 · 12 entities

### A8: Program Search vs. Direct Prediction on ARC and Memory in Interactive ARC-AGI-3

The A8 track asks students to compare direct grid prediction with executable program search on ARC-AGI-2, or to test how an agent's memory design affects progress in public ARC-AGI-3 interactive environments [P049]. The 2026 ARC Prize prediction tracks closed on Nov. 2, but the public tasks remain available [P049].

#### Two comparison options are proposed for A8

Students may compare direct prediction, program search, and search with a verifier at a matched call budget, or compare flat versus summarised versus retrieval memory in ARC-AGI-3 [P049]. The search budget must be allocated across tasks and reported [P049].

#### A8 specifies measures and deliverables

The track calls for measuring tasks solved, calls per solved task, and failure categories, and for delivering the harness and per-task logs [P049]. Suggested starting points are the ARC Prize guide, ARC-AGI-2, and ARC-AGI-3 [P049].

#### ARC-AGI-3 also appears as a hard-for-models benchmark source

A separate D7 track lists ARC-AGI-3 interactive environments among tasks that are easy for people and hard for models, alongside SimpleBench [P190]. D7 also names ARC-AGI-3 among starting points, together with Humanity's Last Exam and other resources [P193].



## C0366 · Level 1 · 13 entities

### A4 Minimal Agent with Recovery Mechanism: Evaluation and Deliverables

Project A4 asks students to build a minimal agent with one or two tools, adapted from Stanford CS329Z's first homework, and evaluate recovery mechanisms on controlled transient failures and invalid arguments. Deliverables include the harness, replay logs, and a table of failure classes.

#### Build a framework-free agent with one or two tools

A4 adapts CS329Z's first homework, which builds a company assistant with no agent framework using a chat-completion call and self-written code; students do the same with one or two tools [P043].

#### Evaluate on controlled transient failures and invalid arguments

Evaluation uses tasks with controlled transient failures (timeouts, rate limits) and invalid arguments [P043].

#### Compare three recovery approaches at equal budget

Students compare plain retry, typed error feedback, and a bounded repair policy at the same tool-call and model budget [P043].

#### Measure recovery rate, cost, and side effects

Metrics are recovery rate, cost per successful task, and side effects such as unwanted writes and duplicate actions [P043].

#### Deliver harness, replay logs, and failure-class table; suggested starting resources

Deliverables are the harness, replay logs, and a table of failure classes [P043]. Suggested starting points are CS329Z lecture 6 on design patterns and scaffolds, Building effective agents, MCP for tool definitions, and DSPy once the plain version works [P044].



## C0367 · Level 1 · 5 entities

### Fall 2026 Advanced Machine Learning Team Project: Deliverables and Team Format

The Fall 2026 edition of Tsinghua's Advanced Machine Learning course reportedly runs 16 weeks and requires teams of 2–3 to produce a NeurIPS-format English report plus a live demo in week 16. A separate B4 weight-space programming project specifies its own deliverables and a four-week schedule.

#### Fall 2026 team project format: teams of 2–3, NeurIPS-format English report, live demo in week 16.

The Fall 2026 edition is reported to use teams of 2–3, a NeurIPS-format English report, and a live demo in week 16 [P338].

#### Fall 2026 course spans 16 weeks covering base models through agents and continual learning.

The 16-week Fall 2026 sequence reportedly runs from base models through scaling, synthetic data, preference and RL, agents, and continual learning [P338].

#### B4 weight-space programming requires one reproducible patch experiment with exact tensor diff.

B4 asks for one reproducible patch experiment on one model family, with the exact tensor diff; a tiny MLP or policy comes first and a small LM checkpoint is a stretch goal [P076].

#### B4 comparisons and metrics include patch vs. original vs. random edit, plus retention and edit size across seeds.

B4 compares the proposed patch against the original checkpoint and a parameter-count- and norm-matched random edit, adding a task-specific repair baseline when one exists, and measures held-out task success, retention on unaffected cases, edit size, and seeds [P076].

#### B4 schedule runs four weeks, with the small LM only as a week-4 stretch.

B4's schedule is week 1 tiny model with reproducible failure, week 2 editing protocol with budget and dev set, week 3 baselines/seeds/retention, and week 4 stretch small LM plus write-up [P076].



## C0368 · Level 1 · 18 entities

### B4 Weight-Space Programming: Reproducible Patch Experiment Guide

The B4 track asks students to replicate weight-space checkpoint editing at a controlled scale, comparing a proposed patch against the original checkpoint and a matched random edit. Deliverables center on one reproducible patch experiment on one model family with exact tensor diff, logs, code and datasets.

#### Core comparison and metrics for the patch experiment

Students compare the proposed patch vs. the original checkpoint vs. a random edit matched for parameter count and norm, adding a simple task-specific repair baseline when one exists; they measure held-out task success, retention on unaffected cases, edit size, and across seeds, and log every forward pass used during editing [P076].

#### Scope and deliverable of the experiment

The deliverable is one reproducible patch experiment on one model family, starting with a tiny MLP or policy, with a small LM checkpoint as a stretch goal, and including the exact tensor diff [P076].

#### Four-week schedule

Week 1 covers a tiny model with a reproducible failure and the edit interface; Week 2 an editing protocol with budget and dev set; Week 3 baselines, seeds, and retention; Week 4 the stretch small LM and write-up [P076].

#### Motivating reported results

The cited work reports a frontier model inferring behavior from raw weights and editing them, including fixing a Kinetix car policy by changing 3.5% of weights and lifting Qwen3.5-0.8B from 7.9% to 48.1% on MATH-500 by editing 0.016% of weights with 50 forward passes; the same method gave no gain on Gemma 3 270M [P075].

#### Starting resources

Suggested starting points are Sparks of Weight-Space Programming, full logs, code and datasets, a live demo, and the edited Qwen3.5-0.8B [P076].



## C0369 · Level 1 · 11 entities

### Stanford CS329Z HW1 Company Assistant and Tsinghua AML Course Assignments

Stanford CS329Z's HW1 builds a company assistant without an agent framework, using only a chat-completion call and self-written code [P336]. Tsinghua's Advanced Machine Learning course lists HW1–HW4 and team projects across several domains [P338].

#### CS329Z HW1 is a framework-free company assistant

HW1 builds a company assistant with no framework, described as "just a chat-completion call and code you write yourself" (brief A4) [P336]. A related A4 task adapts this: use one or two tools, then evaluate on tasks with controlled transient failures (timeouts, rate limits) and invalid arguments [P043].

#### A4 comparison and measurement options

The A4 task proposes comparing plain retry, typed error feedback, and a bounded repair policy at the same tool-call and model budget, and measuring recovery rate, cost per successful task, and side effects such as unwanted writes and duplicate actions [P043]. These are options in the task, not requirements of CS329Z HW1 itself [P043].

#### Tsinghua AML assignment sequence

The 2024 archive lists HW1 reproduce GLM-4-9B basics; HW2 fine-tuning and RAG; HW3 visual LLM understanding and generation; HW4 advanced reasoning [P338].

#### Tsinghua team project domains and format

Team projects cover reasoning, multimodal models, recommendation, education, science, healthcare and business [P338]. The Fall 2026 edition (as reported) specifies teams of 2–3, a NeurIPS-format English report, and a live demo in week 16 [P338].

#### CS329Z structure and readings

CS329Z covers RAG, tool use, agent loops, DSPy and LangGraph, data curation, and evaluation, with final demos Dec. 7–11 [P336]. Lecture 6 (design patterns and scaffolds) and lecture 8 (multi-agent systems) are the Track A readings [P336].

