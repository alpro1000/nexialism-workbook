# How to propose a change

The author of the workbook, Oleksandr Prokopov, accepts or rejects every proposal. The Russian text is the original, so an accepted change to a question or rule goes into the Russian workbook first and then into the next English version.

## What to send, and where

| You have | Use |
|---|---|
| a case where the workbook helped, got in the way or said nothing | issue "A case from practice" |
| a new question, branch or form, or a change to an existing one | issue "A change to the method" |
| a mistake in the text, the translation, a link or a calculation | issue "A mistake", or a pull request |

Open an issue before you write a large pull request, so that you do not spend time on something that will not be accepted.

If you do not use GitHub, write to alpro1000@gmail.com.

## What makes a proposal useful

1. What was known at the start, and which decision was at stake.
2. Which step or question of the workbook you used, and in which version.
3. What happened: it helped, got in the way or said nothing.
4. What confirms this: a document, a calculation, an observation, a link.
5. What you propose to write instead.

One case is an observation, not a proof. Please say so if you have only one.

Do not send personal data, confidential documents or texts whose licence does not allow publication.

## How a decision is made

1. The author reads the proposal and asks questions if something is missing.
2. The author accepts it, accepts it in part, or rejects it, and gives the reason in the same place.
3. An accepted change is marked "not checked in runs" until it has been tested.
4. Accepted changes are collected in the next version of the workbook. That version gets a new number and a new DOI on Zenodo. Published versions are not changed.

Corrections of the translation, links and typing mistakes can be merged without waiting for a new version.

## Your name and the licence

By sending a proposal you agree to publish it under [CC BY-SA 4.0](LICENSE.txt), the licence of the workbook. Your name stays in the list of changes of the version. If you do not want it there, say so in the proposal.

If AI prepared the proposal or part of it, name the model. This is not a reason for rejection.

## Before a pull request

```sh
python3 -I tools/check.py --write
```

The command rebuilds the list of files and the checksums and checks links and anchors. Keep the file names: they are the same as in the original. Do not change files in `svidetelstva/` except to correct the translation, because they record tests that have already been held. Do not touch `answers.csv` in the four groups: it is the raw data.
