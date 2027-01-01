# How to review this portfolio

For the currently published reviewer route, [open the 30 December portfolio](https://kpb-evidence.kukuh-pujo-basuki.chatgpt.site/current-portfolio-20261230.html). For the public pinned local quickstart, see [Quickstart](README.md#quickstart). The separate portable reviewer packages are optional and are not implied by a Git clone. Follow the instructions for the exact package you received. [Setup and troubleshooting](INSTALL.md).

## First exercise: Outcome OS A

Run the public [integrated reviewer](README.md#quickstart) and select Outcome OS A. This exercise uses the [earlier pinned Outcome source](https://github.com/kpb-research/outcome-os-a-reviewer/tree/512a6ee43aab4271ceecf1c89d6cf77b0a22dfdc), not the separate standalone edition or the recorded print-shop example. This is a short walkthrough, not a human completion-time measurement.

1. Leave the prefilled **Cobalt · original** (17), **Cobalt · corrected** (23), and Juniper (39) values unchanged. Select **Run correction**. Delivered Sable is excluded; total changes from 56 to 62 against capacity 60, and the old approval no longer applies.
2. Select **Word file** and inspect the actual first editable document. Open **Inspect run & files** to compare its material content and retained owner instruction against the current revision. Choose **Save run** to keep the portable record.
3. Change only **Cobalt · corrected** to 21 and select **Run correction** again: exact fit at 60. Leave Juniper blank to test the withholding behavior. A stated zero is different from missing evidence. The earlier file must not remain authorized for the changed input.
4. Stop and restart the launcher; open either saved run using **Open saved run** in the same edition. Confirm it restores the intended input and file. A correctly refused stale or damaged record is not a failure.

The steps above follow the [pinned upstream walkthrough](https://github.com/kpb-research/portfolio-reviewer/tree/ff25fd773b0af1c08ef6966166bed097d1801345). Actual human, native and general product acceptance remain separate.

## Choose another exercise

Change a fact, observe the consequence, then inspect the output or replay against its stated decision rule:

- [Outcome OS A](https://github.com/kpb-research/outcome-os-a-reviewer): try a delegated count correction and inspect the newly approved editable Word after restart.
- [Applicant cash](https://github.com/kpb-research/applicant-cash-reviewer): vary the withheld fee and other obligations separately, and observe how payout and monthly affordability can disagree.
- [Buying decisions](https://github.com/kpb-research/buyer-constraints-reviewer): change the requirement of one offer, then try a conflicting or withdrawn instruction. The other offer must remain intact.
- [SME cash timing](https://github.com/kpb-research/sme-cash-timing-reviewer): move a receipt across the due date and see why unchanged closing cash is insufficient.
- [Trading process](https://github.com/kpb-research/trading-process-reviewer): judge risk before revealing the simulated payoff.
- [Ledger reconciliation](https://github.com/kpb-research/ledger-reconciliation-reviewer/tree/48c5e621a3a24ea609f6e698d6e02cdc23507c49): remove a withdrawal's classification and check that an unexplained cash movement stays unknown, rather than being treated as trading P&L.
- [Decision Studio](https://github.com/kpb-research/decision-studio-reviewer/tree/a9332d27fea0f34ad369442986d23edd08aa09ab): vary review time or usability; check the point at which a cheaper draft becomes preferable.
- [Continuation receipt](https://github.com/kpb-research/continuation-receipt-reviewer/tree/848b472f79b967087c010a4a3cfe2c1509abbee8): repeat an identical receipt, then change the tree or predecessor; compare NO_CHANGE with refusal.

[The seven-work-sample index](README.md#seven-work-samples) explains the product questions, including the separate reviewer front door. The [pinned integrated reviewer](https://github.com/kpb-research/portfolio-reviewer/tree/ff25fd773b0af1c08ef6966166bed097d1801345) connects the eight runnable journeys with ten verified public source pins; the buyer, applicant and staged trading paths are integrated with their exact public source pins. Earlier portable runs keep their original version requirements. The direct standalone editions remain the shortest route to each product question.

Read each case card's decision rule, expected result and negative control. The [CSV](synthetic-vectors.csv) is a small reasoning check, not a test log.

For a technical or hiring review, the [chronological evidence guide](HISTORY.md) connects the product journey, domain decisions, scoped efficiency measurements and independent acceptance boundaries.

The strongest evidence is the actual first file or result a user receives after the relevant correction or restart. Check its revision and material contents. A successful transport, plausible UI or passing test count cannot replace that check.

An independent finding applies to the build and environment reviewed. The linked source editions are runnable, scoped exercises; complete applications, production deployment and product-wide acceptance are separate evidence levels.
