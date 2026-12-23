# Where to keep your legal room

The legal room is one folder that holds your company's legal memory: signed contracts, who may sign what, the positions you take, and every decision. `setup` creates it and asks you where. This page explains the choice before you make it.

## The short answer

Put the room in a folder your company owns that syncs to your computer, such as a Google Shared drive with Google Drive for desktop, and open that folder in Claude Code, Cowork or the Claude desktop app. Everything works, nothing lives on only one laptop, and it stays with the company when someone leaves.

## The four options

| Option | You need | What works | Watch out for |
|---|---|---|---|
| A. Synced company folder (recommended) | Claude Code, Cowork or the desktop app, plus Google Drive for desktop, OneDrive or Dropbox | Everything; scripts run directly | Two people editing the same file at once creates a conflict copy. The plugin stops and asks which copy is current. |
| B. Plain folder on your computer | Claude Code, Cowork or the desktop app | Everything | One computer, no backup, nobody else sees it. Move it into A when you can. |
| C. Google Drive folder through the connector | Claude on the web or phone, with Google Drive connected | Everything; calculations run on a copy | The connector cannot edit a file's content, so each change is saved as a new file and the old one is moved to `_history/`. That doubles as a change log. |
| D. No folder | Any Claude chat | Single questions | You keep the files and attach them when asked. Set up A or C as soon as the room matters. |

## Why a company-owned drive

The room records who agreed to what and why. If it sits in one person's own drive, it leaves with that person, along with every reason behind every signature. A Google Shared drive, or a company OneDrive or SharePoint folder, belongs to the company.

## What goes where

```
Legal Room/
├── room.toml              who we are, who decides, where the room lives
├── authority/             who may sign what, what always needs the boss, chops, when to call a lawyer
├── playbook/              our positions, one file per contract type
├── policies/              short internal rules
├── contracts/             signed copies, named <counterparty> - <type> - <yyyy-mm-dd>.pdf, by year
│   └── index.csv          one row per contract
├── counterparties.csv     who we deal with
├── obligations/register.csv  dates and duties; notice deadlines come from here
├── decisions/             one file per decision, never edited after
├── requests/              one file per request: letters, data requests, questionnaires
└── _history/              old versions of changed files (option C only)
```

Keep the files as plain text (`.toml`, `.csv`, `.md`). Do not convert them to Google Docs or Sheets: the plugin's calculations read the plain files.

## Who should see it

- Share the folder with named people only: the person who answers the plugin's questions and the people who approve contracts. Never "anyone with the link".
- An outside lawyer gets the files for one matter, not the whole room.
- The plugin never changes sharing for you; you do that in Drive.

## Connecting Google Drive or opening a folder

- **Claude on the web or phone:** connect Google Drive in Claude's settings, then run `setup` again and choose option C.
- **Claude Code, Cowork or the desktop app:** open the folder you want (inside your synced drive for option A), then run `setup`.
- **Already set up in one place and want to move:** copy the whole folder, run `setup` and tell it the new place. It updates `room.toml` and checks that the contract list and the register arrived intact.
