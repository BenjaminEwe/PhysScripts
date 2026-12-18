# Not relevant / re-routed problems

Problems from `InputProblems/ProblemSets/` that were evaluated during test creation and
deliberately left out of the tests, with the reasoning. Problems that *are* scriptable
but belong to a different chapter are listed under "Re-routed to another chapter" so
future test-creation runs can pick them up there without rescanning the PDFs.

Note: the exam PDFs are mostly vector figures, so any question whose data live only in
a figure could not be recovered with `pdftotext`. Those are marked below.

## Not relevant for scripting

### Exam_Physics_(PF)_Summer_2024, Q2 (and 202506-style uncertainty comparisons)
Uncertainty-contribution bookkeeping for the preceding free-fall result (which
quantities contribute most to the uncertainty in t). The underlying propagation rules
are a cross-cutting feature (see also 202412 Q2, which *is* covered as an uncertainty
scenario in the ch. 3 tests), not chapter-3 kinematics. Revisit only if a general
uncertainty-propagation module is built.

### Exam_Physics_(PF)_Summer_2024, Q4; 201705 English Exam Q1; 202506 Exam Q6
Conceptual figure-matching questions (car turning given velocity/acceleration arrows;
acceleration graph matching a velocity graph; vertical acceleration of a diving bird).
No computation is requested — the answer is a picture choice. The closest scriptable
kernel (differentiating/integrating tabulated motion data) is already covered by the
ch. 3 tests. 201705 Q1 and 202506 Q6 additionally depend on figures not extractable
from the PDF.

### 202506 Exam Q9 (curling stone friction coefficient)
Friction is ch. 6 material, and the numbers needed (initial speed, sliding distance)
are given only in a figure that pdftotext cannot extract. Re-routable to ch. 6 only if
the figure values can be recovered.

## Re-routed to another chapter

### Exam_Physics_(PF)_Summer_2024 Q5 / Exam_training_Physics_PF_10060_2025 Q4
Matching a projectile's impact point to its initial speed and angle from a figure.
Projectile motion is ch. 4 (Motion in Two and Three Dimensions). The underlying
computation (range for given speed/angle) is scriptable there; the figure-matching
form is not.
**Update (ch. 4 done):** the range computations are now covered in
`Tests/ch04_motion_in_two_and_three_dimensions/03_projectile_motion.feature`
(the figure-matching form itself remains out of scope).

### 10060 Fysik (PG) 20251222 Q3 (direction of average acceleration from a vector figure)
Two-dimensional vectors and a figure-only answer set: ch. 4 material, not recoverable
from the text.

### 201705 English Exam Q3 (astronaut drop test → planet radius)
Only the free-fall part (infer local g from drop height and fall time, 1.80 m / 0.87 s)
is chapter 3 — it is covered in `05_free_fall.feature`. The planet-radius part
(g = GM/R²) belongs to ch. 13 (Gravitation) and is deliberately left for that chapter.
**Update (ch. 13 done):** the planet-radius part is now covered in
`Tests/ch13_gravitation/02_gravitation_near_earths_surface.feature`.

### 202412 - Exam Q9 (satellite in an elliptical orbit → where is Earth?)
Conceptual Kepler's-first-law question: the answer is which marked point of a drawn
ellipse the focus sits at. The data live in a figure pdftotext cannot extract, and no
computation is requested. The scriptable Kepler content (third law, areal velocity,
vis-viva) is covered by the ch. 13 tests.
