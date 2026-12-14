# AP Research Protocol: Stroop Color-Word Test

A reproducible classroom study protocol for high school research students running a Stroop Color-Word experiment (for example, in AP Research or a school science research course).

## 1. Scientific background

In the classic Stroop Color-Word Test (Stroop, 1935), participants identify the display color of a printed word while ignoring what the word spells:

- **Congruent trials:** word and ink color match (for example, `RED` displayed in red).
- **Incongruent trials:** word and ink color conflict (for example, `RED` displayed in blue).
- **Neutral trials (optional):** non-color word or symbol string (for example, `XXXX` displayed in blue).

Because reading is highly automated, incongruent trials reliably produce slower reaction times (RT) and more errors than congruent trials. The primary dependent measure is the **Stroop interference score**:

```text
interference_ms = mean_correct_rt(incongruent) - mean_correct_rt(congruent)
```

## 2. Study design checklist

Before collecting data, record every design choice in your methods section:

1. **Research question and independent variable:** Clearly define what varies across groups or conditions (for example, sleep duration, caffeine intake, quiet vs. background noise, bilingualism, or grade level).
2. **Design type:** Choose between-subjects (each student tested once under one condition) or within-subjects (each student tested under two conditions, with order counterbalanced across participants to prevent practice effects).
3. **Sample size:** For an AP Research or high school study comparing two independent groups, aim for at least 30 to 50 participants per group (60 to 100+ total) after exclusions. Larger samples (100 to 499 participants) allow subgroup analyses and tighter confidence intervals.
4. **Standardized environment:** Keep device type (keyboard vs. touchscreen), screen brightness, lighting, and instructions consistent across participants. Record device type if students test on personal devices.
5. **Color-vision screening:** Ask a simple self-report question for red-green color-vision deficiency and note how those records are handled in your pre-registered exclusion rule.

## 3. School ethics, consent, and privacy

- Obtain approval from your AP Research teacher and school IRB/administration before recruiting any participants.
- Collect signed parental/guardian consent and student assent for participants under 18 as required by your district and College Board / ISEF human-participant rules.
- **Store no direct identifiers inside trial CSV files.** Assign each participant a random anonymous ID (for example, `P001`, `P002`) so your analysis dataset contains zero names, emails, or student ID numbers.

## 4. Running the task on ConductCognition

High schools approved through the ConductScience Foundation Advance Program (https://conductsciencefoundation.org/advance) receive a no-cost one-year Academic Research license for **ConductCognition** (https://conductcognition.com), built and operated by ConductScience, Inc.

1. Configure your study with the **Stroop Color-Word Test** and include a short practice block so participants learn the color-key mappings before scored trials begin.
2. Pilot test with 3 to 5 classmates (excluding pilot rows from final analysis) to confirm instructions, timing, and CSV export columns.
3. Export raw trial data as CSV once recruitment finishes.

## 5. Pre-registered data cleaning rules

Decide and document exclusion rules before inspecting group differences:

- Exclude practice trials before computing scores.
- Compute reaction-time summaries on **correct trials only** (report accuracy separately so speed-accuracy tradeoffs stay visible).
- Exclude implausibly fast anticipatory responses (`rt_ms < 200`) and timed-out/distracted trials (`rt_ms > 3000`).
- Report the exact count and percentage of excluded trials and participants.

## 6. Reproducible analysis template

`analysis_template.py` reads any trial-level CSV containing `participant_id`, `condition` (`congruent`, `incongruent`, and optionally `neutral`), `correct` (`1`/`0` or `true`/`false`), and `rt_ms`.

Run it on the included synthetic sample file (`sample_trials.csv`):

```bash
python protocols/ap-research-stroop/analysis_template.py protocols/ap-research-stroop/sample_trials.csv
```

The script outputs per-participant congruent RT, incongruent RT, accuracy, and Stroop interference (ms), plus cohort summary statistics (mean, standard deviation, and median).

## References

- Stroop, J. R. (1935). Studies of interference in serial verbal reactions. *Journal of Experimental Psychology*, 18(6), 643-662.
- MacLeod, C. M. (1991). Half a century of research on the Stroop effect: An integrative review. *Psychological Bulletin*, 109(2), 163-203.
