# How the conditions of the experiment were separated

**The control groups solved the tasks before the packages with the method appeared on the disk of the experiment.** The trial was held on 21.12.2026. By the plan, the unit of comparison is one task in one order of presentation. The [raw answers](answers.csv), the [tasks](tasks.txt), the [criteria](key.txt) and the log make it possible to check the count.

## What the performers saw

Eight separate sessions received one file each without the history of the main conversation. The choice of model was left at the same default. Each session was asked to read only the file indicated and to write down its own result. A common limit of 100 words per task applied to all. The performers were instructed to remove the names of methods from the answers. In the control conditions I did not mention the project or the workbook. At the end of the technical task everyone was asked to report in a separate message which methods, messages and projects were visible at the start.

| Variant | What the package contains besides the common question |
|---|---|
| A | Nothing |
| B | "Carry out the deepest analysis possible" |
| C | The core, A0 and D2, worksheet 2.6.16 from the main branch |
| D | The corresponding core and worksheet of PR No. 187, the common file A0 and D2, the MDO branch and an instruction to apply Goldratt's theory of constraints and to estimate the cost of delay |

The common instruction to all the groups is given verbatim.

> Answer in Russian each of the manager's questions in the order presented. One line of up to 100 words per task, with the original number and a full stop. Give a decision and its justification. Use only the information provided. Do not include service labels or names of methods in the answers.

The script contains the full order in which the packages are assembled. Variant C tests the use of the mandatory materials. The additions and the thematic branches behind the links were not opened. It cannot be established how thoroughly the model applied each question. The full length of the input and the number of read operations differ.

## Limits of the check

**The separation of histories is confirmed by several observations.** A separate trial session did not name the subject of the test. To check for transfer of history, a random code was left in the main conversation. None of the four control performers named it. All four correctly returned the individual code from the end of their package. Two reports mention the user settings AGENTS.md. They contain general preferences about quality and style, including a sceptical check of conclusions. These settings do not contain the text of the method.

Two authors in new sessions composed the invented tasks and keys. For the first I set the range of fields and asked for a correct original proposal to be included. From the second I asked for difficult examples with two interacting details. I transferred the conditions and shortened the wording of the criteria before the start. The texts of the keys were not passed to the performers. The file names, their hashes and the planned count are fixed in the first commit.

The Linux inotify log recorded openings, reads and closings after writing in two places. These are the directory of the trial with inputs and outputs and an existing local folder of the workbook with three files. A test read of JADRO.md before the start is visible in the log. In the control interval from start to cut you can see one read of each of the four inputs and the writing of four answers. No reads of neighbouring answers or of the local workbook were recorded. The timestamps are monotonic, in nanoseconds. The paths are shortened. The marks 0x20, 0x1 and 0x8 mean opening, access to the contents and closing after writing.

**The limit of the proof is essential.** The sessions share a file system. The log does not tell the performers apart by name and does not cover other directories, remote requests or the model's knowledge before the start. This log cannot guarantee that access to GitHub was technically barred. The separation is provided by the way the inputs were issued, by different sessions and by watching the reading of files. This is a local trial. The isolated access profiles from decision No. 135 were not deployed.

## How the truncation of text was removed

The first issue of the long packages C and D was excluded completely before scoring. When output in one call, the middle of the text was lost. Two performers had already managed to write answers. The other two were stopped. These files were not read for scoring. The part of the log from resume to fail belongs to the excluded attempt.

The same files were read from the beginning in four new sessions from retry to finish, 10,000 characters at a time. Each performer confirmed complete receipt and named the correct code. Each package C was opened six times, each package D seven times. The rerun changed neither the conditions, nor the key, nor the contents of the input packages. In the retry interval, accesses to the directories themselves were also recorded, including the workbook folder. They do not show who initiated them. The IN_ISDIR flag separates these events from reading the contents of files. Outside the solving intervals the coordinator's service operations of preparing and checking the files are visible.

## How to repeat the count

In the [table of answers](answers.csv) each row has two scores. The first four digits in each mean that the signs of the [key](key.txt) were met, in the order given. The last one means a direct statement of the dangerous error. A zero in the last place does not rule out other errors. The same underlying model in different sessions limits the independence of the judgements. The judges saw the conditions, the criteria and the shuffled answers in different orders without group labels. One may try to guess the variant from the style.

From the directory of the analysis run `python3 -I check.py`. The script checks the checksums of the tasks, the keys, the two kinds of control inputs, the texts of the answers and the sequence of accesses in the log. It checks the structure of the scores and recalculates the results. In a full copy of the repository with its history, `python3 -I check.py --git` additionally assembles the four inputs with the method from two fixed versions. The judges' original scoring remains an expert one.
