# Classroom Protocol: Invertebrate Y-Maze Behavioral Assays

A starter protocol for high school science research courses using **Drosophila** or **Planaria** Y-mazes awarded through the ConductScience Foundation Advance Program (https://conductsciencefoundation.org/advance).

## 1. Regulatory context for high school science fairs

Under published Regeneron ISEF rules, student research involving vertebrate animals requires pre-approval by a review committee that includes a veterinarian or a qualified animal care provider. Most invertebrates fall outside that vertebrate review requirement, with cephalopods treated as vertebrates. That makes fruit flies (*Drosophila melanogaster*) and planaria (*Dugesia* spp.) accessible model organisms for original high school behavioral experiments. Always verify current year ISEF, state, and district rules with your lead science teacher before beginning.

## 2. Two-choice Y-maze experimental structure

1. **Baseline bias check:** Before introducing a test stimulus, run at least 20 blank control trials per maze to verify left-arm and right-arm choice rates sit near 50/50 under symmetrical room lighting.
2. **Counterbalancing:** Alternate which arm holds the test stimulus (left vs. right) across blocks of trials to eliminate directional bias from room light, airflow, or magnetic/visual cues.
3. **Cleaning between runs:** Rinse or wipe arms cleanly between trials (using water for planaria rigs; odor-free cleaning and full drying for *Drosophila* rigs) so chemical trails from prior subjects do not confound subsequent choices.
4. **Trial counts:** Plan enough independent trials per condition (typically 30 or more per group) so binomial or chi-square tests have adequate statistical power.

## 3. Recording and sharing results

Log one row per trial with `subject_id`, `date`, `maze_id`, `stimulus_arm` (`L` or `R`), `chosen_arm` (`L`, `R`, or `none`), and `latency_sec`. Keep raw trial sheets alongside any summary proportions so peers and judges can verify your calculations directly.
