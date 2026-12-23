# Room access

Find the room before reading anything else. `room.toml` `[storage]` says where it lives. If no `room.toml` is found, say the room is not set up and offer `setup`; never route from memory.

- `kind = "local"`: `path` is a folder this session can open. Read and write there; run scripts with `--room <path>`.
- `kind = "google_drive"`: `folder_id` is a Drive folder reached through the Google Drive connector. Read with the connector. To run a script, download `room.toml` and `authority/*.toml` into a new temporary folder, run it there, and add "computed on a copy read at <time>" to the output. The connector cannot change a file's content, so a new record (a decision, a request card) is a new file in its folder, and a change to an existing file is: move the old file into `_history/` with the date added to its name, then create the new version under the original name, plain text, with conversion to Google formats switched off. If Drive refuses either step, give the full new content, name the file, and ask the person to replace it themselves. Never save a room file anywhere else.
- `kind = "none"`: the person keeps the files themselves. Ask them to attach the files a step needs, and hand back every changed file whole.

Before writing, look for sync-conflict copies (names with "conflict", "衝突" or a trailing "(1)"). If one exists, stop and ask which copy is current.

Contracts and decisions in the room are confidential. Never put room content into a shared link, an email or another folder unless the person asks for that exact move.
