Adapted from Anthropic legal/signature-request (Apache-2.0). Changes: the steps that create an e-signature envelope and send it are removed; what remains is the entity and signatory checks, signing order and a signing sheet the person uses in their own tool.

# Signing

Read at approve step 3, after the checklist in `checklist.md` passes, and whenever someone asks how the document should be signed.

The plugin never signs, stamps, creates an e-signature envelope, sends a document for signature, or sends anything to the counterparty. It prepares a signing sheet. A person with authority does the rest in their own tool or on paper.

## 1. Our entity

- The legal name in the parties clause and in the signature block is the registered name, exactly. A trade name, a brand or an English translation of a Chinese name is not enough on its own.
- The registration number, where the jurisdiction uses one (in Taiwan, the 統一編號), matches the name.
- The entity that will perform and pay is the one signing. Groups often sign through the wrong sister company; that company then owns the rights and the duties.
- The address and the notice details are current, because notices under the contract go there.

## 2. Their entity

- Their legal name and registration number as on the public register, not as on their website. Check the register when the value is above the lowest band in `authority.toml` or when we pay in advance. Say if you could not check.
- If a parent or affiliate is meant to stand behind them, the contract must say so (a guarantee or a joint obligation). A logo on the letterhead does not.

## 3. Who signs, for both sides

- **Ours** comes from `authority.toml` and the route result: the band's or row's decider, with the people named in `with` agreeing first. Never take a signer from a job title in the document.
- **Theirs**: who will sign, in what capacity. The signature block must name a person and a title. If the value is above the top band, or the signer is not an obvious officer, ask the requester to obtain evidence of authority: for a company, normally its legal representative or a written authorisation (a power of attorney or board approval). What counts as authority depends on their law; use `jurisdictions/` or say `[general knowledge, verify]`.
- Chops, where used: which chop goes on, who keeps it, and what the keeper needs (`authority/chops.toml` and approve step 4). A company seal on a version that was not approved is the failure this step prevents.

## 4. Signing order

Write the order on the sheet. The usual safe defaults:

1. **Internal approvals first.** Everyone in `with` has agreed, on this sha256, before anyone signs. Record each agreement.
2. **Counterparty first, then us**, where we can arrange it. We then sign knowing their signature is on the identical version. If we must sign first, record the sha256 of what we signed and, when their signed copy returns, check it is the same document page for page.
3. **Parallel signing** (both sides at once, in counterparts) is fine when the contract allows signature in counterparts and each side signs the same final version.

Several signers on one side may sign in sequence or in parallel. Use sequence when a later signer needs to see an earlier signature, for example a company seal after the representative signs.

## 5. Method

- Wet ink, chop, or electronic signature. Whether an electronic signature is valid for this document type, and which kind is needed, depends on the governing law and sometimes on the document (some laws require paper or a qualified signature for certain documents). Use `jurisdictions/` or say `[general knowledge, verify]`.
- Dates: leave the execution date for the signer to complete, or use a single effective date in the body. Do not leave the effective date blank if obligations run from it.
- Initials on each page or on changed pages only if the parties' practice or the law requires it.

## 6. The signing sheet

Give the person this, ready to paste into their e-signature tool or attach to the paper file:

| Field | Content |
|---|---|
| Document | Title, version, sha256, number of pages, schedules attached |
| Parties | Exact legal names and registration numbers |
| Internal approvals | Who agreed, on which sha256, when |
| Signing order | Numbered, with sequence or parallel |
| Signers | Name, title, entity, method (ink, chop, e-signature) |
| Chops | Which, custodian, approval line |
| Copies to | Who should receive the executed copy (a list for the person to use; nothing is sent) |
| Where the executed copy goes | The room's `contracts/` location |
| Status | Issues to resolve first, or ready to sign |

## 7. After signing

When the person confirms the document was signed:

- Compute the sha256 of the executed copy and compare it with the approved version. Any difference, other than signatures, chops and dates, is reported before the matter is closed.
- Update the decisions line to `signed`, add the row to `contracts/index.csv` with the file location, and hand off to `obligations`.
- If the signed copy has not come back from the counterparty within a reasonable time, add a follow-up row to the register with an owner. A contract signed only by us may leave us bound while they are not.
