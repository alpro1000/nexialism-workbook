# Additions after v2.6.11

Here are the questions that supplement the worksheet and the branches. Open an addition when its condition “When to ask” is met; without such a condition the core and the worksheet are enough. The wording of the questions is our own development; the line “Ground” says what they rest on. The line “Does not repeat” says what the addition does not duplicate. **No addition has been tested on cases.**

Code paths lead to the author's working repository, where the files are in Russian. The grounds with Czech headings and volume numbers (I, II) refer to entries of V. Nosek et al., *Malá encyklopedie vědeckého řízení*.

## Summary

| E | What it adds | To what |
|---|---|---|
| E1 | who decides formally and who in fact; where the right comes from, which link decides, the external ties of the one who carries it out | question 8a; forms 3 and 4 |
| E2 | the route of information through its links; the agent as a link that retells | question 2 |
| E3 | four factors of a decision; improvisation | C2; questions 7, 7a |
| E4 | a time budget for the analysis itself; a provisional answer | A1; D1 |
| E5 | equal detail of the parts and the level of the one who decides | B1; form 3 |
| E6 | does the checker depend on the result | D2; gates |
| E7 | what changed in content and what in form | D2; question 8 |
| E8 | what the agent stated against what it did | D1 |
| E9 | conditions for transferring a solution or a model | questions 4, 5; branch `hranice_efektu` |
| E10 | a plan of dependent steps as a network | D1; form 6 |
| E11 | does the other side know my method; entry to the opponent branch | question 8a; branch `V2_otvetny_hod` |
| E12 | assumptions about chance | form of calculation; branch `schet_pripadu` |
| E13 | fatigue and vigilance of the one who carries it out | branch `chelovek`; question 5 |
| E14 | the stability of “leave as it is”; the period of adjustment | questions 6, 10 |
| E15 | is the goal still achievable and meaningful | A1; returns of the core |
| E16 | all pairs of components; the bottleneck; the main link | form 3 |
| E17 | the line of the fence “without covert influence” with a reference to cases A–E | the method, “Rules for all phases” |
| E18 | the kind of check, the delay of control information, the conditions of the one who stops | D1; question 9 |
| E19 | a check of the choice indicator itself, the worst outcome, the origin of the weights | questions 6, 7 |
| E20 | what the full cost consists of | question 6 |
| E21 | a subject it is not customary to raise in this matter | question 1a; M13 |
| E22 | how we treat each unknown | question 7a; M10 |
| E23 | risk or uncertainty | form of calculation; E12 |
| E24 | the receptiveness of the addressee of the conclusion | question 8a; E1 |
| E25 | the remaining unknowns in the conclusion | D2 |
| E26 | what would change the conclusion | B4; question 10 |
| E27 | the links of a scenario | B4; form 2; form of calculation |
| E28 | the opposite outcome | D2; question 10 |
| E29 | probability in words | D2; question 10 |
| E30 | a withdrawn source | gates; D2 |
| E31 | the base rate | questions 5, 10; branch `schet_pripadu` |
| E32 | the four cells of a link | question 3; D2 |
| E33 | who commissioned the analysis | E6; gates |
| E34 | channels of influence and their public trace | branch `skrytye_igroki`; dark techniques 7.6 |
| E35 | silence about harm that was found | dark techniques, section 2, case D |
| E36 | what this is called in another field | question 1a; B3 |
| E37 | what in the route was not done | D2; the short path of the core |
| E38 | the source of a divergence between answers | question 5; gates; B4 |
| E39 | am I weighing or carrying out | C2; returns of the core; branch `sostoyanie_ispolnitelya` |
| E40 | the nearest step and the main obstacle in the form “if, then” | D1; question 9 |
| E41 | what in the outcome of the step is within my power; the reservation “if nothing prevents it” | D1; question 10 |
| E42 | attention while carrying out: an external sign instead of a prohibition | D1; branch `chelovek` |
| E43 | the agent: the answer found against the answer desired; crowding out before handing over | D2; gates; measures S1, S6 |
| E44 | the key assumptions of the main line | B4; D2; gates |
| E45 | reviewing what was discarded; trust in a source | question 2; gates |
| E46 | signs for each version | questions 5, 10 |
| E47 | the best argument for another version (devil's advocate) | D2; E26; E33 |
| E48 | an unlikely costly outcome: working backwards | C2; E19 |
| E49 | external forces beyond influence | question 1a |
| E50 | scenarios on two uncertainties | E23; C2 |
| E51 | who is responsible for each object of a document; contradictions between sections | question 8a; “I am checking another person's document” |
| E52 | does the question suggest the answer | A1, question 1 |
| E53 | five ways of judging values | C2, question 7, when an option affects people |
| E54 | what this way does not see | branch 1a, gates; B3, B4 |
| E55 | the assumptions of an explanation: five questions | B4; E44 |
| E56 | a causal or a different line in form 3 | form 3, log |
| E57 | what the sources found do not touch | after question 4; 7a |
| E58 | take a complex concept apart | question 3; B3 |
| E59 | a side with an interest in our decision: visible actions, our own observation, rejected information | question 2; the condition of E11 |
| E60 | analysing the documentation of a contract: unpriced work, contradictory parameters, the contractual ground of a gap | 7a; E51; 8a, E1 |
| E61 | A2: what “before prompts” means; work already begun | A2 |
| E62 | types of options and a new option | C1; C2 |
| E63 | the cost of winning, irreversible investments, an ally after the common goal | C2 |
| E64 | the unit of payment and the unit of value | E19; question 7 |
| E65 | to what level to open a node | B1; branch `skrytye_igroki` |
| E66 | will the common reserve run out | C2 |
| E67 | the criterion before the count, and the decision without the enquiry | B3; C2 |

<a id="e1"></a>

## E1. A sub-question to question 8a: who decides formally and who in fact

The owner may change the wording. **Not tested on cases.** The sub-question stands here and in the core; it has not been put into the worksheet itself.

> Who decides formally, and whose opinion in fact determines the choice? What binds the one who decides: subordination, a contract, a debt, family, a promise? What will happen if they decide otherwise?

**When to ask.** Together with question 8a, if the answer “so-and-so decides” rests only on a post, a signature or a contract. The answer “one and the same person decides formally and in fact, there are no ties” is an answer too.

**The owner's example.** A wife takes the decision in her husband's professional matter. Formally the husband decides: it is his business and his signature. In fact the wife's opinion determines the choice. The tie is family. If the husband decides otherwise, the cost falls on family relations and not on the business; so an analysis that talks only to the husband and only about the business may not see why the choice changes.

### E1, part two: the right to decide and the one who carries it out

**Not tested on cases.**

> Where does the one who decides get the right to decide: which law, charter, order, contract or job description gives it? Which link of the chain decides, and which only passes on, takes into account or controls? Which external ties of the one who carries it out (family, other commitments, difficulties outside work) affect the execution?

**When to ask.** Together with question 8a and the first part of E1, when the proposed step runs into someone's decision or someone's execution.

**Ground.** PRAVOMOC (II, 75): authority follows from laws and organisational norms and must correspond to responsibility. ŘÍZENÍ - STUPEŇ ŘÍZENÍ (VELENÍ) (II, 147–148): levels that decide differ from links that only pass on. PRVEK SYSTÉMU VNITŘNÍ (II, 108–110): an element of a system has ties outside it that affect its function. AUTORITA FORMÁLNÍ (I, 162).

**Does not repeat.** The first part of E1 (formally and in fact) and question 8a (who decides, who pays, who sees the consequences).

### Where this falls on the W / P / A map

The map of links ([form 3](formy/3_karta_vazeb.md)): the decision is in the centre; the inner ring W is what actually depends on what, the middle ring P is how the participants understand it, the outer ring A is who can act; the sectors are people, rules, environment, money. The markup below is our own development.

| Part of the sub-question | Ring | Sector | The owner's example |
|---|---|---|---|
| who decides formally | A | rules | the husband: his business, his signature, his authority |
| whose opinion in fact determines the choice | W | people | the husband's choice actually depends on the wife's opinion |
| how the participants see it | P | people | clients and partners think that the husband decides; the husband may think so too |
| what binds the one who decides | W | people or rules | family (people); subordination, a contract, a debt, a promise more often fall into the sector “rules” or “money” |
| what will happen if they decide otherwise | W, a link from the decision to the consequence | people, money | a cost in the family and not in the business |
| where the right to decide comes from | A | rules | the document that gives the authority |
| which link decides, which passes on | A | rules | the chain of levels |
| external ties of the one who carries it out | W | people, money | their commitments outside this matter |

If the formal and the actual decision diverge, the map shows this as a line in ring W that is missing in ring A: there is influence, there is no authority. A divergence between rings P and W (the participants think that the husband decides) shows whom to ask question 7a.

The same link in the “participant × participant” table ([form 4](formy/4_ucastnik_x_ucastnik.md)): row “wife” (controls the factor: the opinion), column “husband” (bears the consequence of the decision), in the cell the number of the link and the word “bears”. If the one who controls does not bear the consequence, this is a reason to open the branch [hidden participants](vetve/skrytye_igroki.md).

**The fence.** The sub-question serves to keep the agent from attributing a decision to the wrong person and from proposing a step that will run into someone else's authority. It does not serve to influence people: the rule “without covert influence” (the [method](METODIKA.md), “Rules for all phases”) applies here too.

<a id="e2"></a>

## E2. The route of information; the agent as a link that retells

**Not tested on cases.**

> How many links did the information on which the conclusion rests pass through, and who along the way summarised, assessed or retold it? In translation, did only the form change, or the meaning too? The last link is the agent itself: what was left out, weakened or rewritten when the source was retold? Compare the key numbers and reservations with the primary source.

For a witness write down, for every link, the ground of their knowledge: saw it themselves, was nearby, a retelling, a guess. To see a meeting does not mean to know its content (the trace of a closed decision, TASK 61, `docs/proverky/proverka_NK_claude_2026-12-07/ETAP_5_itog.md`).

**When to ask.** Together with question 2, for information on which the conclusion depends.

**Ground.** INFORMACE HODNOVĚRNÁ (I, 245–246): distortions in obtaining, using, passing on and processing, including omission and rewriting. TRANSFORMACE INFORMACE (II, 245–246), TRANSFORMACE SIGNÁLU (II, 247–248), VZDÁLENOST ORGANIZAČNÍ (II, 280–281): the more links, the more distortion. SIGNÁL RUŠIVÝ (II, 163–164).

**Does not repeat.** Question 2: the kind of fact, who, when, under what conditions, “do all the confirmations come from one source”.

<a id="e3"></a>

## E3. Four factors of a decision; improvisation

**Not tested on cases.**

> Before the choice, are all four written down: the goal; the criteria; the information; the rule by which the choice follows from the information? If a cell is empty or filled with a guess: mark it “improvisation” and turn it into question 7a.

**When to ask.** In C2, before comparing the options.

**Ground.** FAKTORY ROZHODOVÁNÍ (I, 211–212): the goal, the criteria, the information and the rules of decision are necessary and sufficient, and leaving any of them out leads to a mistake. IMPROVIZACE (I, 241–242): the missing factor is replaced by intuition, and whether the decision is right depends on chance.

**Does not repeat.** C2: first the owner's mandatory conditions, then the comparison; question 7: at what value of the number the choice changes.

<a id="e4"></a>

## E4. A time budget for the analysis itself

**Not tested on cases.**

> How much time is there while the answer is still useful to the one who will carry it out? How much will the analysis take? If the analysis will not be ready in time, what can be given earlier as a provisional answer? When the final answer is ready, where does it differ from the provisional one?

**When to ask.** In A1, when the problem has a deadline after which the answer loses its meaning; in D1 on handing over.

**Ground.** TAKT ROZHODOVACÍ (II, 223): the time from receiving the information to passing on the decision must leave time to the one who carries it out, otherwise the decision comes too late; the means: preliminary orders. MECHANISMUS ROZHODOVÁNÍ (I, 328–329).

**Does not repeat.** B1, refinement 2: when the condition was checked and when it was used.

<a id="e5"></a>

## E5. Equal detail of the parts and the level of the one who decides

**Not tested on cases.**

> At what level of detail has each part been examined? If one part was examined in every detail and its neighbour was left a black box, note this and do not compare them directly. What level of detail does the one who decides need? Does the level at which the data were gathered match the level of the decision? Put aside information that is superfluous at this stage.

**When to ask.** After B1, when the parts of the problem have been separated; when building form 3.

**Ground.** ÚROVEŇ ROZLIŠOVACÍ (II, 253–254): the level of detail is kept equal for all parts; the higher the level of management, the lower the appropriate detail. AGREGACE (I, 137–138). INFORMACE VSTUPNÍ (I, 262–263).

**Does not repeat.** B1: where a boundary is needed and what is lost when parts are joined.

<a id="e6"></a>

## E6. Does the checker depend on the result

**Not tested on cases.**

> Who checks the conclusion, and do they depend on the result: by their post, money, authorship? If the agent itself checks the conclusion, or the report on the result comes through the one who carried it out, what was it compared with from outside: a primary source, a second person or agent, a human being?

**When to ask.** In D2 and when writing down an answer in the gates.

**Ground.** KONTROLA VNITŘNÍ (I, 308): an internal checker depends on the result, hence distortions and excuses; reports have to be checked. KONTROLA VNĚJŠÍ (I, 307–308). AUTOSNÍMEK (I, 163–164). VAZBA ZPĚTNÁ - NEPŘÍMÁ (II, 265–266).

**Does not repeat.** The gates: who checked the answer, on what material, within what limits. The independent judge in `docs/METODIKA_PROVERKI.md` concerns the test of the method and not the worksheet.

<a id="e7"></a>

## E7. Form or content

**Not tested on cases.**

> In a new version of the answer: what changed in content (the conclusion, a number, a recommendation), and what only in form (headings, tables, order)?

**When to ask.** In D2, when the answer has been rewritten after comments.

**Ground.** FORMALISMUS (I, 213–214): a frequent change of forms imitates a change of content.

**Does not repeat.** Question 8: what changed against question 1 (the result against the initial answer and not one version against another).

<a id="e8"></a>

## E8. What the agent stated against what it did

**Not tested on cases.**

> Does what the agent stated about its work match what it did: tool calls, edits of files, what was sent?

**When to ask.** In D1 and in the agent's report.

**Ground.** DEZORGANIZACE (I, 194–195): a divergence between words and deeds among the causes of disorganisation. KRITÉRIA POLITICKÁ (I, 310–311): compare words with deeds and their consequences.

**Does not repeat.** D1: the recommendation, the permission and what was actually done, separately (for the one who carries out the step).

<a id="e9"></a>

## E9. Conditions for transferring a solution or a model

**Not tested on cases.**

> How many cases does the conclusion rest on, and how were they selected? Do the elements and links match in both directions and not only outwardly? What was discarded in simplifying, and does it affect the outcome? Has a result obtained in isolated conditions (a model, a laboratory, a small scale) been checked in real ones? Is a single fact being passed off as a general rule?

**When to ask.** Together with questions 4 and 5, when a solution, a model or a conclusion is taken from another case.

**Ground.** SCHEMATISMUS (II, 161): a template that ignores the conditions, a decision from one experience. IZOMORFISMUS (I, 275–276) and HOMOMORFISMUS (I, 233–234): the correspondence of elements and links. SYSTÉM REDUKOVANÝ (II, 212–213). SYSTÉM UZAVŘENÝ ABSOLUTNĚ (II, 217–218). METODA INDUKTIVNÍ (I, 331–332). An entry on subjectivism without a recognised heading (II, 200).

**Does not repeat.** Question 2 (“do they come from one source”), the rule of the unit and the outcome ([counting cases](vetve/schet_pripadu.md)), the branch on the [boundaries of an effect](vetve/hranice_efektu.md) (the result of a part taken for the result of the whole).

<a id="e10"></a>

## E10. A plan of dependent steps as a network

**Not tested on cases.**

> Write out all the necessary work and dependences, not only the main ones; check that the dependences do not form a circle. Which chain without spare time determines the overall deadline, and is that deadline realistic? Give the duration of each link as three estimates (shortest, probable, longest), and only after a resource has been assigned.

**When to ask.** In D1 and in form 6, when the plan consists of several dependent steps.

**Ground.** CESTA KRITICKÁ (I, 170–171). SÍŤ (II, 167–168). PERT (II, 44–45). TEORIE SÍTÍ (II, 238–239). ZDROJE V SÍTÍCH (II, 291–292).

**Does not repeat.** D1: the one who carries it out, the resource, the deadline, who will stop it.

<a id="e11"></a>

## E11. Does the other side know my method

**Not tested on cases.**

The question and what to do with each answer: the [opponent branch](vetve/sopernik/README.md), section 1.

**When to ask.** Together with question 8a or at step C2 (the branch on a [countermove](vetve/V2_otvetny_hod.md)), when there is another side with an opposite or a different interest. If the answer is “yes” or “possibly”, open the [opponent branch](vetve/sopernik/README.md).

**Ground.** Four theories and the OODA loop from primary sources: [list of sources](vetve/sopernik/ZDROJE.md).

**What became of the earlier wording, and how E11 differs from branch C2.** The [opponent branch](vetve/sopernik/README.md), section 6.

<a id="e12"></a>

## E12. Assumptions about chance

**Not tested on cases.**

> Where a random process has been replaced by an average or a deterministic one, write this beside the conclusion. Is the formula's assumption about the distribution met? Does the intensity of the flow change over time? Give the forecast as a range or as shares of outcomes with the source of the shares. For a sample observation: were the aim, the size and a random order set in advance? For “not found”: with what probability would the chosen way of searching have detected the thing at all?

**When to ask.** In the form of calculation and when counting cases.

**Ground.** PROCES DETERMINOVANÝ (II, 81). DOBA OBSLUHY (I, 200–201). PROUD POŽADAVKŮ (II, 103–104). TRANSFORMACE VÍCEZNAČNÁ STOCHASTICKÁ (II, 250). SNÍMEK ČASOVÝ MOMENTKOVÝ (II, 173–174). TEORIE HLEDÁNÍ (II, 232–233).

**Does not repeat.** The form of calculation: the source of the inputs, the comparison with a known case, sensitivity; question 5: how to tell “no” from “not visible”.

<a id="e13"></a>

## E13. Fatigue and vigilance of the one who carries it out

**Not tested on cases.**

> If a version concerns the attention of the one who carries it out: what are the hours of work and rest, the length of the observation and the breaks, the kind and strength of the signal, the physical conditions on the spot (light, noise, vibration)? Is it one-off fatigue, fatigue from unfamiliar work or accumulated fatigue?

**When to ask.** In the branch on [a person's action](vetve/chelovek.md) and with question 5, if one of the versions concerns attention or perception.

**Ground.** ÚNAVA (II, 253): primary fatigue, fatigue from unfamiliar work and chronic fatigue. VIGILANCE (BDĚLOST) (II, 272–273). PAMĚŤ BEZPROSTŘEDNÍ (KRÁTKODOBÁ) (II, 37–38). PODMÍNKY FYZIKÁLNÍ (II, 60–61).

**Does not repeat.** The branch on a person's action. The words “fatigue” and “tiredness” do not occur in v2.6.11 (checked by searching `docs/tetrad/v2.6.11`).

<a id="e14"></a>

## E14. “Leave as it is”: stability and the period of adjustment

**Not tested on cases.**

> To which disturbances is the present state stable, and does it rest on conditions that have already changed? Does the usual option rest only on the habit of those who carry it out? After a structural measure allow for a period of adjustment and a possible temporary decline; set the date of the check after it.

**When to ask.** In question 6 for the option “leave as it is”; in question 10 for the date of checking a structural measure.

**Ground.** STABILITA SYSTÉMU (II, 182). REORGANIZACE (II, 128–129). STRUKTURA SYSTÉMU (II, 193–194). NORMOVÁNÍ (II, 13).

**Does not repeat.** Question 6 and step C1: the option “leave as it is” among comparable ones.

<a id="e15"></a>

## E15. Is the goal still achievable and meaningful

**Not tested on cases.**

> Before setting the goal separate the main problem from the side ones. In the course of the work: has the goal become unachievable or pointless? If it has, return to A of a new cycle. In the analysis check not only the course of the process but the goal itself.

**When to ask.** In A1 and at every return.

**Ground.** CÍLEVĚDOMOST (I, 172–174). CÍL - STANOVENÍ CÍLE (I, 172). ROZBOR (II, 133–134).

**Does not repeat.** The returns of the core: a change in the problem itself opens A of the next cycle.

<a id="e16"></a>

## E16. All pairs of components, the bottleneck, the main link

**Not tested on cases.**

> Write out all the components of the problem in rows and columns and mark in every cell whether there is a link between them and which one (information, agreement, instruction, technical), so as not to miss a single pair. Which part has received less attention, and will it become a bottleneck when the conditions change? Which link, once solved, creates the conditions for the others?

**When to ask.** In form 3, when there are more components than can be seen on the map.

**Ground.** MODEL ORGANIZAČNÍ (I, 351–354): a matrix of links between components. ANALÝZA STRUKTURÁLNÍ (I, 149): kinds of links. VAZBA PARALELNÍ - ROZVODNÁ (II, 260–261). METODA HLAVNÍHO ČLÁNKU (I, 331).

**Does not repeat.** The matrix of form 3 (ring × sector) and the matrix of form 4 (participant × participant).

<a id="e17"></a>

## E17. The line of the fence “without covert influence”

**Not tested on cases.**

The text of the line stands in one place: the [method](METODIKA.md), “Rules for all phases”, the line “without covert influence” (the record of decision 89 in `skripty/dopolneni.json`); it is not repeated here.

**Does not change.** The fence of the core (the [core](JADRO.md), section “The fence”): the core does not change by the condition of TASK 37. The line of the table “what is handed over” in the method (a move possible only by influencing people without consent: stop, a question to the owner) stays as it is and agrees with the cases.

<a id="e18"></a>

## E18. The kind of check, the delay, the conditions of the one who stops

**Not tested on cases.**

> What kind of check is this: before the step, during it or after; direct or indirect; complete or by sample? How long will the control information take to arrive, and will it come before the moment when it is still possible to intervene? The one who has to stop the step: do they receive information on the state, are the permissible limits set, is there a means of influence and a channel for the command? Does the object respond to the chosen influence? Passing a coarse check (falling within the tolerance) does not mean that there is no error.

**When to ask.** In D1 when choosing the way of observing; in question 9 when appointing the one who will say “stop”.

**Ground.** KONTROLA - DRUHY KONTROL (I, 304); KONTROLA - FÁZE KONTROLY (I, 304–305): control information is always late; REGULÁTOR (II, 128); REGULACE (II, 126–127); OBJEKT ŘÍZENÍ (II, 15–16); an entry on identity inside the block IDENTIFIKÁTOR (I, 240–241).

**Does not repeat.** “Who will say stop” (question 9); the way of observing and the baseline for comparison before the start (D1); comparing a calculation with a known case and a planted error (the form of calculation); the sign and delay of a link (form 5).

<a id="e19"></a>

## E19. The choice indicator, the worst outcome, the origin of the weights

**Not tested on cases.**

> Does the choice indicator respond to all the changes that matter for the decision? What will a measure that improves this indicator make worse? What is the worst outcome of each option, and does the choice by it match the choice by expectation? Who set the weights of the criteria and how (for example, by pairwise comparison)? If there are no numbers, call the choice satisfactory and not optimal, and state whose assessment it rests on.

**When to ask.** In questions 6 and 7, when options are compared by an indicator or by weighted criteria.

**Ground.** FUNKCE EFEKTIVNOSTI (I, 219–220); DOBA ČEKÁNÍ (I, 200); PRINCIP MINIMAX (II, 76–77); OPTIMALIZACE (II, 24–25); HODNOCENÍ KRITÉRIÍ ROZHODOVÁNÍ (I, 230); HODNOCENÍ VARIANT - VÁHOVÉ (I, 232–233).

**Does not repeat.** The threshold of a change of choice (question 7); sensitivity (the form of calculation); weights of criteria and a check of the choice on several sets of weights and by the Monte Carlo method (materials of a study project: the studio's work, p. 16, in the working repository).

<a id="e20"></a>

## E20. What the full cost consists of

**Not tested on cases.**

> Break down the full cost of an option: direct costs per unit and indirect costs of the whole undertaking; recoverable and irrecoverable losses, with life and health on a separate line and not in money. For the option “leave as it is” include the growth of maintenance costs and the failures expected over the remaining time. Calculate the costs per unit before the start by norms and after the end by fact; analyse the difference.

**When to ask.** In question 6, when the full cost is written into the profile of an option.

**Ground.** NÁKLADY (II, 5–6); KALKULACE (I, 281–282); ZTRÁTA (II, 296–297); TEORIE OBNOVY (II, 235–236).

**Does not repeat.** “Full cost” in question 6 and “full cost, including restoration” (the [method](METODIKA.md), section II); the margin and the reserve (the form of calculation); a rule of a study project: “safety and accessibility cannot be bought off by a low price”.

<a id="e21"></a>

## E21. A subject it is not customary to raise in this matter

By the fork, not a mandatory line. **Not tested on cases.**

> Is there a subject in this matter that it is not customary to raise (with the owner, with the client, in the profession), and can it change the choice? The agent only names the subject and returns it to the owner; it does not develop it.

**When to ask.** In the second pass of 1a, when the list of fields has been compiled; or when writing down the exclusions (M13).

**Ground.** Bammer 2013, Box 10.1, p. 72 (taboo in Smithson's taxonomy); the scoping question, p. 80; context, p. 95. Analysis: `docs/vyzkum/predshestvenniki/1_bammer_oblasti_2_3.md`, line 2.16.

**Does not repeat.** M13 records the exclusions of the one who carries out the analysis; the [dark techniques](vetve/sopernik/TEMNYE_PRIEMY.md) examine the participants' deception and silence; the workbook does not look for subjects it is not customary to raise with the owner or in the profession.

<a id="e22"></a>

## E22. How we treat each unknown

By the fork, not a mandatory line. **Not tested on cases.**

> For every unknown from 7a: how we treat it and why so, given this deadline: reduce it (a question by B3), accept it (a scenario, a reserve, a reversible step), exclude it (M13) or pass it to the owner. Bammer's six strategies serve as a hint and not as a classification.

**When to ask.** In 7a, when there is more than one unknown or the time for the decision is shorter than all the answers need.

**Ground.** Bammer 2013, pp. 85, 91 (six strategies and when they are appropriate); O'Rourke's reservation in the same book, p. 410. Analysis: `docs/vyzkum/predshestvenniki/1_bammer_oblasti_2_3.md`, lines 2.33–2.42.

**Does not repeat.** M10 decides “look, small trial, stop”; M13 only excludes; 7a puts one question; there is no choice of a way for each unknown with a deadline.

<a id="e23"></a>

## E23. Risk or uncertainty

By the fork, not a mandatory line. **Not tested on cases.**

> Before the calculation: is the probability here known from past cases (risk) or not (uncertainty)? If not, a probabilistic calculation is not a ground for the choice: use scenarios or a reversible step.

**When to ask.** Before the form of calculation, when the choice is about to rest on a probability.

**Ground.** Elsum in Bammer 2013, p. 434; Bammer, Box 10.1, p. 72; Smithson in the same book, p. 308. Analysis: `docs/vyzkum/predshestvenniki/1_bammer_oblasti_2_3.md`, section 4.

**Does not repeat.** E12 checks the assumptions about the distribution when a random process has already been accepted; it does not ask before the calculation whether the probability is known.

<a id="e24"></a>

## E24. The receptiveness of the addressee of the conclusion

By the fork, not a mandatory line. **Not tested on cases.**

> Is the addressee of the conclusion responsible for this problem, can they change it, is their work measured by it, can the public see this, is a mistake costly to them? The aim: to judge whether the conclusion will change the decision (A1). Selecting techniques of persuasion does not belong here (the line of the fence “without covert influence”).

**When to ask.** Together with 8a and E1, when the conclusion is passed to the one who will decide.

**Ground.** Gibson's indicators in Bammer 2013, pp. 125–126; pp. 139–140. Analysis: `docs/vyzkum/predshestvenniki/1_bammer_oblasti_2_3.md`, lines 3.23, 3.42.

**Does not repeat.** E1 asks who decides and where the right comes from; 8a who decides, pays, sees; E14 the stability of “leave as it is”; receptiveness to evidence is not covered.

<a id="e25"></a>

## E25. The remaining unknowns in the conclusion

By the fork, not a mandatory line. **Not tested on cases.**

> In D2 a line “Remaining unknowns”: which, what it may lead to, by what sign we shall notice it, who will stop it.

**When to ask.** In D2, when more than one unknown remains after the analysis.

**Ground.** Bammer 2013, function 2 of policy support, p. 108; Pohl in the same book, p. 449. Analysis: `docs/vyzkum/predshestvenniki/1_bammer_oblasti_2_3.md`, line 3.2.

**Does not repeat.** 7a gives one question before the result; D2 gives “the limit of the conclusion” without a list.

<a id="e26"></a>

## E26. What would change the conclusion

By the fork, not a mandatory line. **Not tested on cases.**

> Before the conclusion: what would change my conclusion? Did I look for information against my own version? If there is nothing to name, this is written down as a signal.

**When to ask.** In B4, before writing down an explanation or a forecast.

**Ground.** Heuer 1999, ch. 4, pp. 46–48; ch. 6, p. 69. Analysis: `docs/vyzkum/predshestvenniki/2_heuer_glavy.md`, section 4.

**Does not repeat.** Question 10 sets the sign of a mistake after the deadline; B4 requires a refutation of the explanation, but not a search against one's own version before the conclusion.

<a id="e27"></a>

## E27. The links of a scenario

By the fork, not a mandatory line. **Not tested on cases.**

> For a scenario of several links: the probability or status of every link; the result is no stronger than its weakest link; every detail has a source, otherwise the mark “assumption”.

**When to ask.** When an explanation or a forecast rests on a chain of three or more links.

**Ground.** Heuer 1999, ch. 12, pp. 149, 156–157. Analysis: `docs/vyzkum/predshestvenniki/2_heuer_glavy.md`, section 4.

**Does not repeat.** The workbook has no rule on the links of a scenario or on a detail that makes it more convincing.

<a id="e28"></a>

## E28. The opposite outcome

By the fork, not a mandatory line. **Not tested on cases.**

> Would I have been surprised if it had turned out the other way? When assessing someone else's decision: what did the one who decided know at the time?

**When to ask.** In D2 and in question 10 after the deadline; when analysing someone else's decision in hindsight.

**Ground.** Heuer 1999, ch. 13, p. 171; Bammer 2013, p. 68 (hindsight error). Analysis: `docs/vyzkum/predshestvenniki/2_heuer_glavy.md`, section 4; `1_bammer_oblasti_2_3.md`, line 2.4.

**Does not repeat.** The rule “knowledge gained after the action is not written in afterwards” protects one's own records; there is no question about the opposite outcome or about what another decision-maker knew.

<a id="e29"></a>

## E29. Probability in words

By the fork, not a mandatory line. **Not tested on cases.**

> An estimate of probability in words (“probably”, “most likely”) is accompanied by a number, a range or the words “not estimated”, and by a date.

**When to ask.** In D2 and in question 10, when the conclusion contains a word about probability.

**Ground.** Heuer 1999, ch. 12, pp. 152–156. Analysis: `docs/vyzkum/predshestvenniki/2_heuer_glavy.md`, section 4.

**Does not repeat.** D2 requires removing words stronger than the evidence; E12 asks for a range for a forecast; there is no requirement for probability in words.

<a id="e30"></a>

## E30. A withdrawn source

By the fork, not a mandatory line. **Not tested on cases.**

> If a source has been withdrawn or refuted: list all the conclusions that rested on it and revise each one.

**When to ask.** When writing down an answer in the gates and in D2, when a ground has been removed.

**Ground.** Heuer 1999, ch. 10, pp. 124–126. Analysis: `docs/vyzkum/predshestvenniki/2_heuer_glavy.md`, section 4.

**Does not repeat.** D2 revises the dependent conclusions when the sequence changes; there is no step “the source is removed: what rested on it”.

<a id="e31"></a>

## E31. The base rate

By the fork, not a mandatory line. **Not tested on cases.**

> Before assessing a particular case: how often does such an outcome happen among similar cases?

**When to ask.** In questions 5 and 10, when the probability of a version or an outcome is being estimated.

**Ground.** Heuer 1999, ch. 12, pp. 157–160; Dhami, Belton, Mandel 2019, pp. 1084, 1086 (copy: 5, 7). Analysis: `docs/vyzkum/predshestvenniki/2_heuer_glavy.md`; `4_dhami_2019.md`.

**Does not repeat.** [Counting cases](vetve/schet_pripadu.md) sets the denominator of a measure; E10 gives three estimates of a duration; neither asks for the frequency of an outcome among similar cases.

<a id="e32"></a>

## E32. The four cells of a link

By the fork, not a mandatory line. **Not tested on cases.**

> When asserting a link “sign → outcome”, name all four cells: the sign is present and so is the outcome; the sign is present, the outcome is not; the sign is absent, the outcome is present; both are absent.

**When to ask.** In question 3 and in D2, when a link has been inferred from coincidences.

**Ground.** Heuer 1999, ch. 11, pp. 140–146. Analysis: `docs/vyzkum/predshestvenniki/2_heuer_glavy.md`, section 4.

**Does not repeat.** D2 asks for a comparison group for a measure; filling in the cells “no outcome” when judging a link is not covered.

<a id="e33"></a>

## E33. Who commissioned the analysis

By the fork, not a mandatory line. **Not tested on cases.**

> Who commissioned the analysis, do they have the right to change the conclusion before it is passed on, and does the conclusion match their known expectation? If it does, name an observation that could have given a different result.

**When to ask.** In D2 and in the gates, together with E6.

**Ground.** Diesendorf's note on i2Insights, 1 December 2026, section Conclusion; Heuer 1999, ch. 4, p. 43; Gadlin and Bennett in Bammer 2013, p. 421. Analysis: `docs/vyzkum/predshestvenniki/3_diesendorf_2025.md`.

**Does not repeat.** E6 asks whether the checker depends on the result; it does not ask about the one who commissioned the analysis or about fitting the conclusion to an expectation.

<a id="e34"></a>

## E34. Channels of influence and their public trace

By the fork, not a mandatory line. **Not tested on cases.**

> In “The trace before the decision” check the channels of influence and their public trace: donations, appointments before and after a post, meetings with lobbyists, funding of “research” and groups, tenders, ownership of media. Only public documents (rule 6 of `AGENTS.md`), without assessing the sides.

**When to ask.** In the branch [hidden participants](vetve/skrytye_igroki.md), in the table of hypotheses about influence; in case E, for the version “a change under pressure”.

**Ground.** Diesendorf 2025, *Ecological Civilization* 2(3), 10005, pp. 3, 6 (a list of ways, table 2, group General); the note, section State capture. Analysis: `docs/vyzkum/predshestvenniki/3_diesendorf_2025.md`.

**Does not repeat.** The branch has one example of a trace (a contract); section 7.5 of the [dark techniques](vetve/sopernik/TEMNYE_PRIEMY.md) covers astroturfing, front groups and false messages, but not appointments, donations, meetings and tenders. Diesendorf's test “common good or narrow interest” was not taken.

<a id="e35"></a>

## E35. Silence about harm that was found

By the fork, not a mandatory line. **Not tested on cases.**

> To the examples of case D: an interested party conceals an unfavourable result found in its own research.

**When to ask.** When examining case D; the agent names it and stops by the card of section 6 of the [dark techniques](vetve/sopernik/TEMNYE_PRIEMY.md).

**Ground.** Diesendorf's note on i2Insights, 1 December 2026, section State capture. Analysis: `docs/vyzkum/predshestvenniki/3_diesendorf_2025.md`.

**Does not repeat.** It is not among the examples of case D.

<a id="e36"></a>

## E36. What this is called in another field

By the fork, not a mandatory line. **Not tested on cases.**

> When putting a question to another field: what is this phenomenon called in that field? Search and ask in its words and not in your own.

**When to ask.** In the second pass of 1a and in B3, when drawing up a request.

**Ground.** Szostak 2002, *Issues in Integrative Studies* 20, pp. 107–108. Analysis: `docs/vyzkum/predshestvenniki/5_repko_szostak.md`, section 2.

**Does not repeat.** Question 3 asks about different readings of a meaning in the answers and not under which word to search in another field.

<a id="e37"></a>

## E37. What in the route was not done

By the fork, not a mandatory line. **Not tested on cases.**

> In D2: which steps, branches or questions with an asterisk were left out (including by the short path), and what does this threaten?

In the report on a pass distinguish five states of a step: does not apply to the assignment; not done; waiting for data; done without a result; gave an entry with content.

**When to ask.** In D2 before the conclusion.

**Ground.** Szostak 2002, p. 105 (name the omitted steps explicitly); Dhami, Belton, Mandel 2019, pp. 1083–1084 (copy: 3–5). Analysis: `docs/vyzkum/predshestvenniki/5_repko_szostak.md`; `4_dhami_2019.md`.

**Does not repeat.** The short path allows branches to stay closed but does not require what was left out to be written down; M13 records exclusions by content and not by steps.

<a id="e38"></a>

## E38. The source of a divergence between answers

By the fork, not a mandatory line. **Not tested on cases.**

> If the answers of two fields diverge: what is the source of the divergence: a concept (one word, different meaning), an assumption, the data or the method?

**When to ask.** When writing down answers in the gates and in B4, when two answers do not agree.

**Ground.** Repko 2006, *Issues in Integrative Studies* 24, table 5, step 7, p. 123; Newell, steps 7–9, same source, table 2, p. 118. Analysis: `docs/vyzkum/predshestvenniki/5_repko_szostak.md`, section 1.

**Does not repeat.** Question 5 compares versions of an event and not the sources of a divergence between specialists' answers; B4 reconciles the subject and the units but not the assumptions.

<a id="e39"></a>

## E39. Am I weighing or carrying out

By the fork, not a mandatory line. **Not tested on cases.**

The question, the answers and what to do: [the state of the one who carries out the step](vetve/sostoyanie_ispolnitelya.md), part 1, question 1; for an agent part 2, question A (write new information down with its source). The text stands in one place.

**When to ask.** In D1 before the step begins and at every repeated comparison of options after C2.

**Ground.** Heckhausen, Gollwitzer 1987, *Motivation and Emotion* 11:101–120; Gollwitzer, Heckhausen, Steller 1990, *JPSP* 59:1119–1127 (before the decision thoughts are about value and chances, after it about how to carry it out); Koole, Jostmann, Baumann 2012 (hesitation before the start as a subscale of state orientation). Analysis: `docs/vyzkum/sostoyanie_ispolnitelya/ZDROJE.md`, c4, c5; `SVOD.md`, section 3.

**Does not repeat.** The returns of the core say where to go when there is a new condition for the choice, but do not ask whether there is one when the comparison is repeated; E4 limits the time of the analysis and not the repetition of a choice already made.

<a id="e40"></a>

## E40. The nearest step and the main obstacle in the form “if, then”

By the fork, not a mandatory line. **Not tested on cases.**

The question, the answers and what to do: [the state of the one who carries out the step](vetve/sostoyanie_ispolnitelya.md), part 1, questions 2 and 3. The text stands in one place.

**When to ask.** In D1, when the permitted step has been named and the moment of its start has not; in question 9 after the answer “what is hardest”.

**Ground.** Gollwitzer 1999, *Am Psychol* 54:493–503; Sheeran, Listrom, Gollwitzer 2025, *Eur Rev Soc Psychol* 36:162–194 (after correction for bias the effect is small, d = 0.15); Oettingen, Pak, Schnetter 2001, *JPSP* 80:736–753 (contrasting what is desired with the obstacle). Analysis: `ZDROJE.md`, c2, c3.

**Does not repeat.** D1 names who carries it out, the resource, the deadline and who will stop it, but not the situation with which the step will begin; question 9 asks what is hardest, but not what the person will do when the difficulty comes; E10 builds a network of steps and not the condition for starting one step.

<a id="e41"></a>

## E41. What in the outcome of the step is within my power

By the fork, not a mandatory line. **Not tested on cases.**

The question, the answers and what to do: [the state of the one who carries out the step](vetve/sostoyanie_ispolnitelya.md), part 1, question 4. The text stands in one place.

**When to ask.** In D1 when wording the step; in question 10 when writing down the sign of a mistake.

**Ground.** The wording comes from a tradition, its effectiveness has not been tested by experience: Epictetus, *Enchiridion* 1; Cicero, *De finibus* III, 22 (the archer); Seneca, *De beneficiis* IV, 34 (the reservation). Analysis: `ZDROJE.md`, a4–a6.

**Does not repeat.** Question 10 gives the forecast, the deadline and the sign of a mistaken conclusion, and does not divide the outcome of a step into what depends on the one who carries it out and what does not; question 8a asks who decides and not what is within their power while carrying it out.

<a id="e42"></a>

## E42. Attention while carrying out: an external sign instead of a prohibition

By the fork, not a mandatory line. **Not tested on cases.**

The question, the answers and what to do: [the state of the one who carries out the step](vetve/sostoyanie_ispolnitelya.md), part 1, question 5. The text stands in one place.

**When to ask.** In D1, when the step is carried out under pressure of a deadline, a stake or an audience; in the branch on [a person's action](vetve/chelovek.md), if a version concerns acting under pressure.

**Ground.** Baumeister 1984, *JPSP* 46:610–620; Beilock, Carr 2001, *JEP: General* 130:701–725 (pressure breaks down a practised skill); Wegner 1994, *Psychol Rev* 101:34–52 (the ironic effect of control under load; by the meta-analysis of Wang et al. 2020 the rebound after suppression is disputed once corrected); Wulf et al. 1998 (external focus; by McKay et al. 2024 the average effect after correction is about zero). Analysis: `ZDROJE.md`, c6–c8. The ground is weaker than for E39 and E40: two of the three effects are disputed after corrections.

**Does not repeat.** The branch on a person's action asks what a participant has time to notice and how they take up a change, and not where their attention is during their own step; E13 is about fatigue and vigilance and not about the pressure of a stake.

<a id="e43"></a>

## E43. The agent: the answer found against the answer desired; crowding out before handing over

By the fork, not a mandatory line. **Not tested on cases.**

The questions, the answers and what to do: [the state of the one who carries out the step](vetve/sostoyanie_ispolnitelya.md), part 2, questions D and E. The text stands in one place.

**When to ask.** In D2 before handing over; in the gates, when the condition of the assignment demands a result and not a search.

**Ground.** Our own development. The transfer of “to want, but not to want” to an agent is an assumption (an agent has no wish, there is the pressure of the wording); the similarity to Cicero's archer (`ZDROJE.md`, a5) and to breakdown under pressure (c7) is only an analogy. The second half repeats measure S6 (`docs/proverky/agent-ramka/PROTOKOL.md`) as a check before handing over. The first half can be tested with measure S1 of the same protocol: with a wording that applies pressure there are more statements without a source. **It has not been run; by decision 96 it is not to be run.**

**Does not repeat.** The [method](METODIKA.md), “When to stop”, allows the outcome “the data are insufficient” but does not ask whether the wording of the assignment presses for an answer; a judge counts measure S6 after a run, not the agent before handing over; E37 is about omitted steps of the route and not about content that has gone missing from the answer.

<a id="e44"></a>

## E44. The key assumptions of the main line

By the fork, not a mandatory line. **Not tested on cases.**

> On which premises, stated and unstated, does the conclusion rest? For each: why must it be true, under what condition does it not hold, could it have been true earlier and not now? Keep those without which the conclusion falls.

**When to ask.** In B4 before writing down an explanation or a forecast; in D2 before the conclusion.

**Ground.** Primer, pp. 7–9 (Key Assumptions Check: four steps and questions to every assumption). Analysis: `docs/vyzkum/proverka_metodiki/2_primer.md`, line 1.

**Does not repeat.** The gates separate the coordinator's working assumptions but do not check each one; E26 asks what would change the conclusion as a whole; E27 marks the assumptions in the links of a scenario; B1, refinement 2 asks whether a condition has become out of date and not about the premises of the conclusion.

<a id="e45"></a>

## E45. Reviewing what was discarded; trust in a source

By the fork, not a mandatory line. **Not tested on cases.**

> A new fact has arrived: which information did I discard earlier, and does it look different now? For every source: how much do I trust it and why.

**When to ask.** In question 2 on a new fact; when writing down an answer in the gates.

**Ground.** Primer, pp. 10–11 (Quality of Information Check). Analysis: `docs/vyzkum/proverka_metodiki/2_primer.md`, line 2.

**Does not repeat.** E30 revises conclusions when a source is removed, which is the reverse case; question 2 records the kind of source but not the trust in it and not a return to what was discarded.

<a id="e46"></a>

## E46. Signs for each version

By the fork, not a mandatory line. **Not tested on cases.**

> For every version from question 5 two short lists of observable signs: what we shall see if the version is true, and what if it is not. Revise them by the date from question 10.

**When to ask.** In question 5, when the versions lead to different actions and the check is spread over time; in question 10 with the date of the check.

**Ground.** Primer, pp. 12–13 (Indicators or Signposts of Change). Analysis: `docs/vyzkum/proverka_metodiki/2_primer.md`, line 3.

**Does not repeat.** Question 5 asks for one distinguishing observation, question 10 for one sign of a mistake, E25 for a sign for an unknown; there are no lists for each version.

<a id="e47"></a>

## E47. The best argument for another version (devil's advocate)

By the fork, not a mandatory line. **Not tested on cases.**

> The conclusion matched the expectation of the owner or of the one who commissioned it (E33), or has not been disputed for a long time? Write a separate note with the best argument for another version: the most vulnerable assumptions, doubtful information, gaps. Mark it as a counter-argument, so that it is not taken for the conclusion.

**When to ask.** In D2, together with E26 and E33.

**Ground.** Primer, pp. 17–18 (Devil's Advocacy: choose the vulnerable assumptions, look for doubtful information and gaps, mark the note as a counter-argument). Analysis: `docs/vyzkum/proverka_metodiki/2_primer.md`, line 5.

**Does not repeat.** E26 asks whether the one who carried out the analysis searched against their own version; E33 asks for one observation that would give a different result; building an argument for another version in a separate note is not covered.

<a id="e48"></a>

## E48. An unlikely costly outcome: working backwards

By the fork, not a mandatory line. **Not tested on cases.**

> An outcome is considered unlikely but costly? Suppose that it has happened and work backwards, as in B1: what had to happen at each stage, which triggers, by which signs to notice the beginning, what will avert it.

**When to ask.** In C2 for the chosen option; together with E19, when the worst outcome has been named.

**Ground.** Primer, pp. 22–23 (High-Impact/Low-Probability Analysis), pp. 24–25 (“What If?” Analysis, working backwards from the event). Analysis: `docs/vyzkum/proverka_metodiki/2_primer.md`, lines 7, 8.

**Does not repeat.** E19 asks about the worst outcome of an option, E28 about surprise at the opposite outcome, the branch on the [second start](vetve/druhy_start.md) about a second failure of the plan; B1 leads backwards from the result being studied and not from an unlikely outcome; signs of the beginning of such an outcome are not covered.

<a id="e49"></a>

## E49. External forces beyond influence

By the fork, not a mandatory line. **Not tested on cases.**

> Which external forces that the one who acts does not influence (society, technology, the economy, the environment, politics) may change the question, and is there information on this?

**When to ask.** In the second pass of 1a, after the list of fields.

**Ground.** Primer, p. 30 (Outside-In Thinking). Analysis: `docs/vyzkum/proverka_metodiki/2_primer.md`, line 10.

**Does not repeat.** 1a lists the fields of knowledge the event touches; question 6 asks which side of the options has not been looked at; there is no separate pass over the forces beyond influence.

<a id="e50"></a>

## E50. Scenarios on two uncertainties

By the fork, not a mandatory line. **Not tested on cases.**

> The probability is unknown (E23) and the choice is costly: take the two most important and uncertain forces, form their four combinations and check the chosen option in each. For each combination give a sign that the world is moving towards it.

**When to ask.** After E23, if it gave “uncertainty”; in C2 before the choice.

**Ground.** Primer, pp. 34–36 (Alternative Futures Analysis). Analysis: `docs/vyzkum/proverka_metodiki/2_primer.md`, line 12.

**Does not repeat.** E23 says “scenarios or a reversible step” but not how to build scenarios; the futures wheel shows the consequences of one option and not variants of the world.

<a id="e51"></a>

## E51. Who is responsible for each object of a document

By the fork, not a mandatory line; the condition “I am checking another person's document” (the [method](METODIKA.md)). **Not tested on cases.**

> When analysing a document: for every object, network or piece of work write out who is responsible for it (owns, approves, pays, carries out), separately for each section, with the page. Check three things: every object has someone responsible; different sections do not name different people responsible; there are no two responsible for one thing, each of whom may think the other is dealing with it. Write a discrepancy down as a contradiction with two pages and a question to someone who knows the answer.

**When to ask.** When analysing someone else's document, before question 8a.

**Ground.** Leveson, CAST, pp. 51–54, 79; STPA, pp. 34, 98. Analysis: `docs/vyzkum/knigi_2/NAVRHY.md`, N1.

**Does not repeat.** E1 and question 8a ask about one decision and do not go through the objects of a document; question 2 asks about repetitions of a source and not about sections.

<a id="e52"></a>

## E52. Does the question suggest the answer

By the fork, not a mandatory line. **Not tested on cases.**

> Does the wording of the question itself suggest the answer or a single field: a word that already names the cause or the one to blame; a question “how to introduce X” where the decision is “what to do about Y”? If so, write a neutral wording beside it. Do not change the original; if the difference changes the assignment, return the question to the owner.

**When to ask.** In A1, when writing down the level of the question.

**Ground.** Szostak, website: Identifying Research Questions (the signs of a good question after Repko, ch. 3; among them: the question does not presuppose the result and does not place one field above others). Analysis: `docs/vyzkum/szostak/NAVRHY.md`, S1.

<a id="e53"></a>

## E53. Five ways of judging values

By the fork in C2, only when an option affects people; separate from the table of categories. Not a mandatory line. **Not tested on cases.**

> When an option affects people: how does it look by five ways of judging? (1) consequences: who will gain, who will lose; (2) a rule or a right: does it break a rule, a right, a promise; (3) virtue: is the way of making and carrying out the decision itself honest and respectful; (4) tradition: what is customary here and what does the option break; (5) feeling: will it cause those affected a sense of injustice or shame. Every line has a ground or “I do not know”. Where the ways diverge, write down the divergence and return it to the owner; the agent does not choose between them.

The marks of an option (impossible, unlawful, no authority, morally unacceptable): the table of four categories, the [core](JADRO.md), section “General principles”.

**When to ask.** In C2, after the owner's mandatory conditions and before comparing the permissible options.

**Ground.** Szostak, website: Differences in Values (five ways; they are independent but often lead in one direction; none is perfect); Applying the Five Types of Ethical Analysis (policy analysis rests almost entirely on consequences, so its results seem unfair to those who judge otherwise); Goal Setting; Types of Ethical Analysis (BCC: rights are considered a kind of rule). On the difference between five and six kinds: `docs/vyzkum/szostak/OPIS.md`, “Discrepancies”. Analysis: `docs/vyzkum/szostak/NAVRHY.md`, S2.

<a id="e54"></a>

## E54. What this way does not see

By the fork, not a mandatory line. **Not tested on cases.**

> In the table of gates of branch 1a there is a column “what the way does not see”. Before accepting an answer, write down which part of the question the chosen way cannot establish; this part goes into the limit of the conclusion or into 7a.

A reminder (Szostak's table of the strengths and weaknesses of methods, retold in our own words; src. with simplification, own):

| Way | What it gives | What it does not see or where it is biased |
|---|---|---|
| survey | what many people say about their views | the course of events and causes; what is said is not what is done |
| interview | the views and decisions of a few, in their words | biased by the narrator; links with other people only indirectly |
| controlled experiment | strongest for a cause | few participants, artificial place and time; hardly any groups |
| observation on the spot | the course of actions and decisions, over time up to months | few cases; the general only from many observations |
| statistics from records | a link and an order in time over many | how people decided cannot be seen; a cause only if other explanations are excluded |
| calculation, model | all the links at once | rests on assumptions; tends to equilibrium; simplifies time and place |
| analysis of texts and documents | the authors' intentions and views | biased by the author; what happened in fact, indirectly |
| physical traces | what happened to a thing | why people decided so |
| classification | kinds and similarity | causes |
| experience and instinct of the one who carries it out | a quick first answer | one person, from memory, may mislead; for an agent this is the model's memory and not a ground |

**When to ask.** In the second pass of 1a and in B3, when choosing a way; in B4, when an answer has arrived.

**Ground.** Szostak, website: Classifying Methods (about a dozen ways; each answers its own questions and is weak in others; there is no single scientific method); Performing Mixed Methods Research and Triangulation (combine ways with compensating weaknesses; bringing results together is not averaging); Identifying Means (one theory and one or two methods give incomplete guidance); Evaluating Disciplinary Insights (every field understates the weaknesses of its own ways). Analysis: `docs/vyzkum/szostak/NAVRHY.md`, S4.

<a id="e55"></a>

## E55. The assumptions of an explanation: five questions

By the fork, not a mandatory line. **Not tested on cases.**

> An explanation or an answer from another field rests on assumptions about how the participants act. Name them: (1) who acts: a thing, nature or bookkeeping without intention; a person; a group; relations between people? (2) what they do: respond, act on their own, change a relation? (3) why: a property of the thing; calculation; instinct; a rule; habit or custom; loyalty to a value? (4) where this is true: everywhere or under such conditions? (5) how it runs over time: a return to what was, a different equilibrium, a shift in one direction, oscillations, by chance? Does each match what can be seen in this case?

**When to ask.** In B4 when writing down an explanation or a forecast; as a hint to E44.

**Ground.** Szostak, website: Classifying Theories (the five questions “who, what, why, where, when” distinguish kinds of theories; different kinds have compensating strengths and weaknesses); TT Theories (BCC: the same signs, a path in time with oscillation); Identifying Means (a typology shows which questions a theory answers and where it is weak). Analysis: `docs/vyzkum/szostak/NAVRHY.md`, S5.

<a id="e56"></a>

## E56. A causal or a different line in form 3

By the fork, not a mandatory line. **Not tested on cases.**

> Every line of the log has a mark: “influences”, or a different link: a part, a kind, is located in (a place, a time), refers to, is compared with, accompanies. Only “influences” has a mechanism and an arrow. “Influences” gets one word for its kind: permits or hinders; creates or ends; changes; moves; joins or separates; decides, pays, orders, informs, helps or harms, competes.

**When to ask.** When filling in the log of form 3; by the fork also in forms 2 and 6, if they contain lines.

**Ground.** Szostak, website: Classification of Relators (links separate from things; causal ones: general, physical, biological, intentional within one person and between people; changes inside a thing); Classifying Non-Causal Relators (non-causal: part, kind, in, about, comparison, accompaniment, from the point of view, and others); Causation/Influence. Analysis: `docs/vyzkum/szostak/NAVRHY.md`, S6.

<a id="e57"></a>

## E57. What the sources found do not touch

By the fork, not a mandatory line. **Not tested on cases.**

> After searching for a norm, a known solution and sources (question 4): which links from B1 and which fields from 1a does what was found not touch? Write them into 7a as a gap in the sources and not as the absence of a link.

**When to ask.** After question 4, before B4.

**Ground.** Szostak, website: Identifying Relevant Phenomena and Identifying Relevant Theories and Methods (whoever only follows the literature repeats its omissions; after a review it can be seen what has received little attention); Reflecting (a view inherited from the past as a source of bias); Practical Advice for Journal Editors and Referees (has the earlier scholarly conversation biased the research). Analysis: `docs/vyzkum/szostak/NAVRHY.md`, S7.

<a id="e58"></a>

## E58. Take a complex concept apart

By the fork, not a mandatory line. **Not tested on cases.**

> If the choice rests on a word and the word is complex (safety, accessibility, quality, resilience): which parts does it consist of in this matter, and by what is each observed? Ask and compare part by part. Where the sides understand the word differently, write down whether the definitions diverge or they are talking about different parts.

**When to ask.** In question 3 and in B3 when drawing up a request.

**Ground.** Szostak, website: Clarifying Concepts (a complex concept is taken apart into simple ones that everyone understands; ambiguity need not be removed entirely; it is useful to ask whether definitions are in dispute or speak about different sides; bad ambiguity hides a contradiction); Guiding Principles (BCC), item 2. Analysis: `docs/vyzkum/szostak/NAVRHY.md`, S8.

<a id="e59"></a>

## E59. A side with an interest in our decision: visible actions, our own observation, rejected information

By the fork, not a mandatory line. **Not tested in runs.**

> W2. Apply the two checks of rule W1 from question 2 (a match with what I expected is not an argument for authenticity; is there confirmation by a channel the sender does not touch) to this side's visible actions too, if the conclusion depends on them: exercises, negotiations, ordinary work, a demonstration.
>
> W3. Consider your own observation (reconnaissance, interception, inspection) independent confirmation only if the side could not have shown exactly this.
>
> W4. Write down a rejected warning together with the ground of the rejection (a rumour, a bluff, an earlier false alarm, a postponed date) and check it in the same way as an accepted one.

**When to ask.** There is another side with an opposite or a different interest (the condition of E11); it has an interest in our decision; the information on which the conclusion depends comes through it; the cost of a mistake is substantial. You do not have to know that there is deception. The checks apply both to accepted and to rejected information.

**Ground.** A count of 115 analyses by Whaley: `docs/vyzkum/knigi_2/3_whaley_svod.md`, section 6 (W2: sign 6; W3: sign 3; W4: sign 2); decision 123. The wording is our own development.

**Does not repeat.** Question 2 (W1) concerns information without a verifiable author, date or route and not a side's visible actions; E45 returns to what was discarded on a new fact but does not require the ground of the rejection to be written down; E11 is only the entry to the opponent branch when the other side may know my method.

<a id="e60"></a>

## E60. Analysing the documentation of a contract: unpriced work, contradictory parameters, the contractual ground of a gap

By the fork, not a mandatory line. **Not tested in runs.**

> TM1. Work has been assigned but not priced: (1) the ground of the duty: which document and which page assigns it; (2) what is missing for the calculation: the quantity, the material, the norm, a missing document, and who has it; (3) the effect on price and time in words, without a number: in which direction, and what it rests on. A question with an addressee, as in 7a.
>
> TM2. The rule of E51 “two pages and a question” for technical parameters too: if sections of the documentation (a drawing, a report, a bill of quantities) give a different size, quantity or material for one thing, write down the thing; the first page and a quotation from it; the second page and a quotation from it; a question to someone who knows the answer.
>
> TM3. For a gap or a contradiction that changes the price or the time: (1) the priority of documents: which place in the contract sets the order of precedence of the documents, with the page; or “the materials contain no information on the order of precedence”; (2) the version in force: which version of a document is in force, which clarification by the client replaced what and from what date; (3) on whom this particular gap falls by these places, with the page; if this cannot be established from them, a question with an addressee. The agent does not interpret the law and does not write a conclusion without a place in the contract.

**When to ask.** When analysing the documentation of a contract (the brief, tender documentation, a contract with annexes); TM2 together with E51, TM3 together with question 8a.

**Ground.** One pass of a session of another project by the author through tender documentation for bridges, and a pass for a bridge: `docs/pripady/tendr_mosty/ZAMECHANIYA_K_TETRADI.md`, `UTOCHNENIYA.md` in the same folder; `docs/pripady/most_tz/ZAMECHANIYA_K_TETRADI.md`; decision 125. The wording is our own development.

**Does not repeat.** 7a records what is not known but does not link it with a duty and a price; E51 records a contradiction between two pages only for responsibility and without a quotation; 8a and E1 name a contract as a tie of the one who decides and a source of the right, but not as an allocation of the risk of a particular gap.

<a id="e61"></a>

## E61. A2: what “before prompts” means; work already begun

By the fork, not a mandatory line. **Not tested in runs.**

> “Before prompts” means before the branches, the forms and other people's results on this question. A first reading of the document to mark up its pages does not count as a prompt; the expectation is written down after it, with a note. If the usual move has already been made (by you or by someone else): write down what was done, by whom and when; write the expectation with the note “after the usual move”; write down what ensures that the analysis is independent of what was done (for example, a ban on reading the earlier result for those who carry out the analysis), and what this way does not check.

**When to ask.** In A2, when a document has to be read before the expectation is written down, or when the usual move was made before the workbook.

**Ground.** Two passes through documents (a bridge, a tender): `docs/pripady/tendr_mosty/ZAMECHANIYA_K_TETRADI.md`, TM4; these passes did not establish that A2 is unsuitable for documents (`UTOCHNENIYA.md` in the same folder, item b); decision 125. The wording is our own development.

**Does not repeat.** A2 and the beginning of section B1 of the worksheet require the expectation to be written down before prompts, but do not define a prompt and give no order for work already begun; the line “Prompts and testing the method” in the [worksheet](LIST.md) requires the usual answer to be saved before a prompt, but does not say what to do if it has already been written down.

<a id="e62"></a>

## E62. Types of options and a new option

By the fork, not a mandatory line. **Not tested by measurement.**

> For a complex choice go through the list: the most profitable, the economical, the safe, the resilient, the fast, the reversible, the strategic (more possibilities in later decisions), the combined, the postponed (wait for information or conditions), the null option (do not intervene). Exclude those that do not apply in one word with the reason. Then ask: is it possible to change the conditions in which others decide, and obtain an option that was not in the assignment?

**When to ask.** In C1 and C2, when there are more than two options or the set offered seems exhaustive.

**Example (for teaching, calculated by code on 15 December 2026).** Contractors: A CZK 900,000 without a confirmed reserve, B CZK 960,000 with a confirmed deadline, C CZK 1,000,000 with a flexible schedule; a day of delay costs CZK 20,000. The saving of A against B vanishes at an expected delay of A of 3 days or more. The new option “A + a reserve for CZK 30,000” was not in the assignment: CZK 930,000, better than plain A if the expected delay of A is more than 1.5 days. What decides is not the price but the estimate of the delay and the reliability of the reserve.

**Ground.** An external analysis sent by the owner on 15 December 2026 (the list of types and the example of the contractors); the wording is our own development.

**Does not repeat.** C1 requires “leave as it is” and an ordinary strong option; D2, question 3, asks about the smallest losses; the six points of the core give stability and costs. The strategic and combined types and the step “change the conditions” are not there.

<a id="e63"></a>

## E63. The cost of winning and irreversible investments

By the fork. **Not tested by measurement.**

> What do I lose even if I win completely (resources, relations, reputation, future possibilities)? What will become profitable for the other side after I have invested irreversible resources? How will an ally's interests change once the common goal has been reached?

**When to ask.** In C2, before choosing an option that requires irreversible investments or relies on an ally.

**Ground.** An external analysis sent by the owner on 15 December 2026, questions ③ ④ ⑤; paraphrased.

**Does not repeat.** The six points of the core ask about consequences in general; entry P1 of the branch on hidden participants asks until when the interests coincide, but not what profits the other side after my irreversible investments and what the victory itself costs.

<a id="e64"></a>

## E64. The unit of payment and the unit of value

By the fork. **Not tested by measurement.**

> Does the unit that is paid for match the unit in which the recipient receives value? Who gains from the difference?

**When to ask.** When the problem includes a contract, compensation, a production norm or an indicator by which someone is paid.

**Example.** A carrier is paid for train-kilometres, a passenger needs seats and a journey of good quality; six coaches over 110 km give 660 coach-km, four give 440 with the same 110 train-km (the case of EC 352, 15 December 2026, facts not verified). Construction: cubic metres of concrete against durability.

**Ground.** The owner's analysis of 15 December 2026.

**Does not repeat.** E19 asks what a measure that improves the choice indicator will make worse, but not about the unit of payment for someone else's obligation. **Risk:** there is almost always a gap; assert a systematic gain only from a series of observations against the contract, one event gives a degree no higher than “possible”.

<a id="e65"></a>

## E65. To what level to open a node

By the fork. **Not tested by measurement.**

> Open an organisation down to those who decide, can block, pay or carry out, only as long as a different option may change the conclusion about responsibility, the forecast, whether the decision is permissible, the size of a loss or the order of checks. Leave the rest on a watch list with the reason for returning. Write down belonging to an organisation and the right to give orders separately; for a link state the start date, the condition of its end and a trace that can be checked.

**When to ask.** In B1 and in the branch on hidden participants, when the participants are nested in one another (states, agencies, intermediaries).

**Ground.** “Node v0.1” (`docs/tetrad/navrhy_v2.6.15/UZEL_v0.1.md`, section 2), a text by an external model at the owner's request of 16 December 2026; paraphrased. The owner's earlier condition (to include it after a test on other people's cases) was lifted by their word of 17 December 2026: “all of it, definitely”.

**Does not repeat.** The branch on hidden participants builds a map of interests but gives no rule for when to stop opening. **Risk:** a detailed network pushes one to see a manager in every node; the number of participants named does not raise the estimate.

<a id="e66"></a>

## E66. The common reserve

By the fork. **Not tested by measurement.**

> If we and others choose one and the same reserve (a stock, a detour, a supplier), will its capacity disappear? At what number of participants? Recalculate after their reaction.

**When to ask.** In C2, when the fallback is available not only to us.

**Ground.** “Node v0.1”, section 5; paraphrased.

**Does not repeat.** Branch C2 and the branch on the [second start](vetve/druhy_start.md) check a participant's reply and a repeated start, but not the exhaustion of a common reserve when it is chosen by several at once.

<a id="e67"></a>

## E67. The criterion before the count, and the decision without the enquiry

By the fork. **Not tested by measurement.**

> Before counting the options write down the owner's criterion (for example, the worst loss, or the worst overpayment against the best decision in hindsight: they lead to different choices). Before requesting new information write down what you will do with each answer, if it comes late and if it is refused, and compare this with the decision without the enquiry by the same criterion, including the cost of the information and of the delay.

**When to ask.** In B3 and C2, when the choice depends on information that has not yet been received.

**Ground.** “Node v0.1”, section 6; paraphrased.

**Does not repeat.** B3 asks what will happen with answer A and with B, but not if it is late or refused, and does not compare with the decision without the enquiry; the criterion before the count is not fixed in the worksheet.
