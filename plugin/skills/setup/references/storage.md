# Where the room lives

Read at setup step 1, before asking anything about folders. The room is the company's legal memory: contracts, who may sign what, and every decision. Where it lives decides whether it survives a laptop dying or a person leaving, and who can read it.

## 1. See what this session can reach

Check your own tools, do not ask the person:

- **Files:** you can read and write a folder on their computer (Claude Code, Cowork, the desktop app with a folder open).
- **Drive:** the Google Drive connector's tools are present.
- **Neither:** you are in a chat with no file access.

## 2. Offer the options that work here, best first

Say each in one line with its trade-off, recommend one, and let the person choose.

| Option | When | Trade-off |
|---|---|---|
| A. A folder inside a synced company drive (Google Drive for desktop, OneDrive, Dropbox) | Files available | Recommended. Everything works, scripts run directly, the company keeps it, colleagues see the same files. Two people editing the same file at once makes conflict copies. |
| B. A plain local folder | Files available, no sync tool | Everything works, but it lives on one computer with no backup and nobody else sees it. Suggest moving it into a synced folder later. |
| C. A Google Drive folder through the connector | Drive only | Works. Scripts run on a downloaded copy; changes are written as new files with the old one kept in `_history/`. |
| D. Files to download | Neither | Works for one-off questions. The person keeps the files and attaches them when asked. Tell them how to get A or C: open a folder in Claude Code, Cowork or the desktop app, or connect Google Drive in their Claude settings. |

Prefer a company-owned location (a Google Shared drive, or a company OneDrive or SharePoint folder) over one person's own drive: a room in a personal drive leaves with that person. Say this once; do not insist.

Do not put the room inside a code repository, and never inside this plugin's own folder.

## 3. Name and shape

Default folder name: `Legal Room` (English) or `法務室` (繁體中文). The person may choose another.

```
法務室/ or Legal Room/
├── room.toml              who we are, who decides, where the room lives
├── authority/             who may sign what, what always needs the boss, chops, when to call a lawyer
├── playbook/              our positions, one file per contract type
├── policies/              short internal rules
├── contracts/             signed copies: contracts/<year>/<counterparty> - <type> - <yyyy-mm-dd>.pdf
│   └── index.csv          one row per contract
├── counterparties.csv     who we deal with
├── obligations/
│   └── register.csv       dates and duties; notice deadlines come from here
├── decisions/             one file per decision, never edited after
├── requests/              one file per request (letters, data requests, questionnaires)
└── _history/              old versions of changed files (Drive option only)
```

## 4. Creating it

- **A and B:** confirm the full path with the person, then copy `assets/room/<language>/` into it as step 1 says.
- **C:** create the room folder with the connector, then each subfolder, then each file from `assets/room/<language>/` as plain text with conversion to Google formats switched off, so the scripts can read them. Create `_history/` too. Record the folder's id and link. If the person names an existing Drive folder, create the room as a new folder inside it.
- **D:** give the files as one download and say which file each later step will ask for.

## 5. Who can see it

The room holds counterparties' confidential terms and the company's own decisions. Tell the person, in two lines:

- Share the folder with named people only: the decider and the approvers in `authority.toml`. Never "anyone with the link".
- Give an outside lawyer access to one matter's files when needed, not to the whole room.

Do not change sharing yourself. Sharing reaches other people, so it is the person's step.

## 6. Record it

Write `room.toml` `[storage]`: `kind` (`local`, `google_drive` or `none`), and `path` for A and B, `folder_id` and `folder_url` for C, `synced_by` for A (for example `Google Drive for desktop`). Every other skill reads this first (`_core/room-access.md`).

## 7. Moving later

Moving from D to A or C, or from B to A: copy the whole folder, change `[storage]`, and check that `contracts/index.csv` and `obligations/register.csv` arrived intact. Keep the old copy until the person says it can go.
